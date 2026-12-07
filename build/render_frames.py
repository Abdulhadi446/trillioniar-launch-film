# usage: python3 build/render_frames.py START END   (frame indices, 30 fps). Output: out/frames/%04d.jpg
import sys,base64,os,time
from playwright.sync_api import sync_playwright
a,b=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('out/frames',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.path.abspath('out/film_built.html'));pg.wait_for_function('window.__ready===1',timeout=30000)
    for f in range(a,b):
        d=pg.evaluate("t=>{render(t);return document.getElementById('c').toDataURL('image/jpeg',.93)}",f/30)
        open(f'out/frames/{f:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    print('rendered',b-a,'frames; page errors:',errs[:3]);br.close()
