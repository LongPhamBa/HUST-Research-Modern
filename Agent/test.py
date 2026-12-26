"""Smoke and rejection tests for the shipped inputs. Does not need PowerPoint."""
from build import *
from copy import deepcopy
import tempfile
base=ROOT/'Agent'
cfg=json.loads((base/'examples.json').read_text('utf8'))
with tempfile.TemporaryDirectory() as tmp:
    for c in ('Red','Blue'):
        render(cfg,base,None,c)
        opt=deepcopy(cfg)
        opt['slides']=[deepcopy(cfg['slides'][i-1]) for i in [2,9,5,9,5,16]]
        opt['slides'][3]['title']='Kiểm tra tiêu đề mới'
        opt['slides'][4]['table'][1][1]='Kiểm tra ô mới'
        opt['slides'][4]['table'][-1][-1]='Mẫu cuối'
        out=Path(tmp)/c
        render(opt,base,out,c)
        with zipfile.ZipFile(out/'deck.pptx') as f:
            assert f.testzip() is None
            assert 'Kiểm tra tiêu đề mới' in f.read('ppt/slides/slide4.xml').decode()
            for txt in ['Kiểm tra ô mới','Mẫu cuối']:
                assert txt in f.read('ppt/slides/slide5.xml').decode()
                assert txt in (out/'LaTeX/main.tex').read_text('utf8')
        print(c,'OK')
    for index,key,value in [(3,'source',''),(4,'table',[['x']]),(8,'images',[]),(2,'title','word '*90),(8,'extra','x')]:
        opt=deepcopy(cfg)
        opt['slides'][index][key]=value
        try:render(opt,base,None,'Blue')
        except ValueError as exc:print('Rejected:',exc)
        else:raise AssertionError(key)
