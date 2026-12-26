"""Check rendered PDFs against a brief. Run after rendering both formats."""
import sys,json,re,unicodedata
from pathlib import Path
import fitz
def normalize(s):
    return ''.join(c for c in unicodedata.normalize('NFKC',s).casefold() if c.isalnum())
def verify(brief,pdf):
    data=json.loads(Path(brief).read_text('utf-8-sig'))['slides']
    doc=fitz.open(pdf)
    errors=[]
    if len(doc)!=len(data):errors.append(f'page count {len(doc)} / {len(data)}')
    for i,(page,obj) in enumerate(zip(doc,data),1):
        text=normalize(page.get_text())+' '+normalize(page.get_text(sort=True))
        if abs(page.rect.width/page.rect.height-16/9)>.004:errors.append(f'{i}: ratio')
        for key,value in obj.items():
            if key in ('notes','layout','math','evidence','images','table') or key.startswith('expression'):continue
            if normalize(value) not in text:errors.append(f'{i}: check {key} for missing or reordered text')
        for row in obj.get('table',[]):
            for cell in row:
                if normalize(cell) not in text:errors.append(f'{i}: check cell {cell}')
        for x,y,u,v,w,*_ in page.get_text('words'):
            if x < -1 or y < -1 or u > page.rect.width+1 or v > page.rect.height+1:errors.append(f'{i}: outside page {w}')
        if len(page.get_image_info())<len(obj.get('images',[])):errors.append(f'{i}: check images')
    print(pdf,len(doc),'pages',len(errors),'items to review')
    for issue in errors:print(issue)
    return len(errors)
if __name__=='__main__':
    if len(sys.argv)<3:sys.exit('python verify.py brief.json file.pdf [second.pdf]')
    sys.exit(int(sum(verify(sys.argv[1],p) for p in sys.argv[2:])>0))
