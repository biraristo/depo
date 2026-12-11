import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import sys,json
from playwright.sync_api import sync_playwright
page_path=sys.argv[1]; ids=json.loads(sys.argv[2])
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page()
    pg.on('pageerror',lambda e: errs.append(('pageerror',str(e)[:200])))
    pg.on('console',lambda m: m.type=='error' and errs.append(('console',m.text[:200])))
    pg.goto('file://'+page_path); pg.wait_for_timeout(1500)
    for s in ids:
        pg.evaluate(f'selectScholar("{s}")'); pg.wait_for_timeout(150)
        for t in ['monografi','eserler','nushalar','grafik','kaynakca','tenkit','inceleme']:
            pg.evaluate(f'switchTab("{t}")'); pg.wait_for_timeout(40)
        vb=pg.inner_text('#vol-grid')[:40].replace('\n',' ')
        st=pg.evaluate("[...document.querySelectorAll('#work-status option')].map(o=>o.value).join(',')")
        print(s,'|',vb,'|',st)
    pg.screenshot(path=f'{IS}/son.png')
    b.close()
print('HATA:',errs if errs else 'yok')
