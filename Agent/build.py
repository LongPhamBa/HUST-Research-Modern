"""Offline renderer. Use only with your own trusted local files."""
import argparse, json, zipfile, shutil, re, posixpath, sys
from pathlib import Path
from lxml import etree as E
from PIL import Image, ImageFont
import beamer
ROOT=Path(__file__).resolve().parents[1]
cat=json.loads((ROOT/'Agent/catalog.json').read_text('utf8'))
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
P='{http://schemas.openxmlformats.org/presentationml/2006/main}'
def xml(x):return E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)
def check(ok,msg):
    if not ok:raise ValueError(msg)
def put(q,t):
    runs=q.findall('.//'+A+'t')
    check(len(runs)>0,'Missing text slot')
    runs[0].text=t
    for r in runs[1:]:r.text=''
def measure(q,t,label):
    ext=q.find('.//'+A+'xfrm/'+A+'ext')
    run=q.find('.//'+A+'rPr')
    if ext is None or run is None:return
    w,h=[int(ext.get(k))/9525 for k in ('cx','cy')]
    size=round(int(run.get('sz','1800'))/75)
    f=ImageFont.truetype(str(ROOT/'LaTeX/fonts'/('Lato-Bold.ttf' if run.get('b')=='1' else 'Lato-Regular.ttf')),size)
    line='';lines=1
    for word in t.split():
        check(f.getlength(word)<=w+1,label+' unbreakable word too wide')
        if f.getlength((line+' '+word).strip())>w:lines+=1;line=word
        else:line=(line+' '+word).strip()
    if lines*size*1.17>h+5: print('REVIEW text fit:',label,lines,'lines',file=sys.stderr)
    if label.endswith('.title'):check(lines==1,label+' must fit one line')
def render(cfg,base,folder,color):
    slides=cfg['slides'];check(isinstance(slides,list) and slides,'Empty brief')
    check(color in ['Red','Blue'],'color must be Red or Blue')
    with zipfile.ZipFile(ROOT/f'PowerPoint/HUST_Modern_{color}.pptx') as z:src={k:z.read(k) for k in z.namelist()}
    out={k:v for k,v in src.items() if not k.startswith(('ppt/slides/','ppt/notesSlides/','ppt/media/image'))}
    pr='ppt/presentation.xml';rr='ppt/_rels/presentation.xml.rels';ct='[Content_Types].xml'
    p,r,c=[E.fromstring(src[k]) for k in [pr,rr,ct]]
    ids=p.find(P+'sldIdLst');ids.clear()
    for x in list(r):
        if x.get('Type').endswith('/slide'):r.remove(x)
    for x in list(c):
        if x.get('PartName','').startswith(('/ppt/slides/','/ppt/notesSlides/')):c.remove(x)
    files={};allpics=[]
    for i,s in enumerate(slides,1):
        m=cat[s['layout']];n=m['id'];prefix=f"{i}.{s['layout']}"
        for key in m['required']:check(key in s and s[key],prefix+' missing '+key)
        check(not set(s).difference(m['required']+['notes','math','evidence']),prefix+' unknown field')
        for k in m['fields']:
            check(isinstance(s[k],str) and s[k].strip() and '\n' not in s[k],prefix+'.'+k+' must be one nonempty paragraph')
            check(not re.search(r'\b(TBD|TODO|FIXME|lorem ipsum)\b',s[k],re.I),prefix+' unfinished text')
        if 'math' in s:
            check(n==11 and len(s['math'])==2 and all(isinstance(q,str) and '\n' not in q for q in s['math']),prefix+' math needs two TeX expressions')
        if 'table' in s:
            a,b=m['table_shape']
            check(len(s['table'])==a and all(len(row)==b and all(isinstance(v,str) and v.strip() for v in row) for row in s['table']),prefix+f' table must be {a}x{b} with nonempty strings')
        check(len(s.get('images',[]))==len(m['image_boxes']),prefix+' image count')
        E.SubElement(ids,P+'sldId',id=str(255+i),attrib={'{'+R+'}id':'page'+str(i)})
        E.SubElement(r,r[0].tag,Id='page'+str(i),Target=f'slides/slide{i}.xml',Type=R+'/slide')
        def load(j):
            return [f'ppt/slides/slide{j}.xml',f'ppt/slides/_rels/slide{j}.xml.rels',f'ppt/notesSlides/notesSlide{j}.xml',f'ppt/notesSlides/_rels/notesSlide{j}.xml.rels']
        slide,rels,notes,nrels=[E.fromstring(src[k]) for k in load(n)]
        shapes=slide.findall('.//'+P+'sp')
        check(len(shapes)==len(m['fields']),prefix+' wrong master version')
        for key,q in zip(m['fields'],shapes):
            put(q,s[key]);measure(q,s[key],prefix+'.'+key)
        for row,values in zip(slide.findall('.//'+A+'tr'),s.get('table',[])):
            for cell,t in zip(row.findall(A+'tc'),values):put(cell,t)
        paths=[]
        for j,(pic,img,box) in enumerate(zip(slide.findall('.//'+P+'pic'),s.get('images',[]),m['image_boxes'])):
            file=(base/img).resolve()
            with Image.open(file) as im:
                check(im.format=='PNG',prefix+' use PNG');w,h=im.size;im.verify()
            fn=f'fig{i}_{j}.png';files[fn]=file;paths.append('assets/'+fn)
            out['ppt/media/'+fn]=file.read_bytes()
            x,y,W,H=box;scale=min(W/w,H/h)
            tr=pic.find('.//'+A+'xfrm')
            for elem,attrs,vals in [(tr[0],['x','y'],[x+(W-w*scale)/2,y+(H-h*scale)/2]),(tr[1],['cx','cy'],[w*scale,h*scale])]:
                for key,v in zip(attrs,vals):elem.set(key,str(round(v*9525)))
            rid=pic.find('.//'+A+'blip').get('{'+R+'}embed')
            next(q for q in rels if q.get('Id')==rid).set('Target','../media/'+fn)
        allpics.append(paths)
        for x in rels:
            if x.get('Type').endswith('/notesSlide'):x.set('Target','/'+load(i)[2])
        for x in nrels:
            if x.get('Type').endswith('/slide'):x.set('Target','/'+load(i)[0])
        note=notes.findall('.//'+P+'sp')[1].find(P+'txBody')
        for a in note.findall(A+'p'):note.remove(a)
        for text in [s.get('notes',''),s.get('source',''),s.get('evidence','')]:
            if text:E.SubElement(E.SubElement(E.SubElement(note,A+'p'),A+'r'),A+'t').text=text
        if note.find(A+'p') is None:E.SubElement(note,A+'p')
        for k,v in zip(load(i),[slide,rels,notes,nrels]):out[k]=xml(v)
        for k,kind in zip(load(i)[::2],['slide','notesSlide']):
            E.SubElement(c,'{'+c.nsmap[None]+'}Override',PartName='/'+k,ContentType='application/vnd.openxmlformats-officedocument.presentationml.'+kind+'+xml')
    for k,v in zip([pr,rr,ct],[p,r,c]):out[k]=xml(v)
    for k,v in out.items():
        if not k.endswith('.rels'):continue
        for t in E.fromstring(v):
            if t.get('TargetMode')=='External':continue
            path=posixpath.normpath(posixpath.join(posixpath.dirname(posixpath.dirname(k)),t.get('Target'))).lstrip('/')
            check(path in out,'Missing part '+path)
    tex=beamer.build(slides,allpics,color)
    if folder is None:return
    folder.mkdir(parents=True,exist_ok=False)
    with zipfile.ZipFile(folder/'deck.pptx','w',8) as z:
        for k,v in out.items():z.writestr(k,v)
    texdir=folder/'LaTeX';assets=texdir/'assets';assets.mkdir(parents=True)
    for f in (ROOT/'LaTeX').glob('*.sty'):shutil.copy(f,texdir)
    shutil.copytree(ROOT/'LaTeX/fonts',texdir/'fonts')
    for name in ['mark.png','logo.png',color+'-welcome.png',color+'-ring.png',color+'-end.png']:shutil.copy(ROOT/'LaTeX/assets'/name,assets)
    for fn,f in files.items():shutil.copy(f,assets/fn)
    (texdir/'main.tex').write_text(tex,encoding='utf8')
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('brief',type=Path);a.add_argument('--out',type=Path);a.add_argument('--color',choices=['Red','Blue'])
    opt=a.parse_args();cfg=json.loads(opt.brief.read_text('utf-8-sig'))
    render(cfg,opt.brief.parent,opt.out,opt.color or cfg['color'])
    print('OK',len(cfg['slides']),'slides',opt.out or '(preflight only)')
