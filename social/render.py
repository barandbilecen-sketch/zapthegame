#!/usr/bin/env python3
"""Gunluk Zap! Instagram gorseli uretici.
Kullanim: python3 render.py            -> siradaki konu (state.json), social/out/ icine post+story JPEG
          python3 render.py <id>       -> belirli konu
Cikti: out/YYYY-MM-DD-<id>-post.jpg (1080x1350), -story.jpg (1080x1920); caption icin topics.json 'cap'."""
import json,sys,base64,os,datetime
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(D+'/topics.json',encoding='utf-8'))
st=json.load(open(D+'/state.json')) if os.path.exists(D+'/state.json') else {'i':0}
if len(sys.argv)>1: t=[x for x in T if x['id']==sys.argv[1]][0]
else:
    t=T[st['i']%len(T)]; st['i']=(st['i']+1)%len(T); json.dump(st,open(D+'/state.json','w'))
T0=t
fox=base64.b64encode(open(D+'/fox.png','rb').read()).decode()
css=open(D+'/fonts.css').read()
def page(kind):
    global t
    t0=T0
    P=kind=='post'; W,H=1080,(1350 if P else 1920)
    cc=t['cc']
    bl=t['big'].count('<br>')+1; tl=t['title'].count('<br>')+1
    bsz=min(t['bs'],int(900/ (max(len(x) for x in t['big'].replace('<br>','|').split('|'))*0.62))) if True else t['bs']
    bsz=min(bsz,t['bs'])
    if kind=='story': bsz=int(bsz*1.0)
    tt=dict(t0); tt['bs']=bsz; t=tt
    if P:
        head='''<div class="hd"><img src="data:image/png;base64,%s"><b>ZAP<i>!</i></b><span>THE GAME</span></div><div class="pill">%s</div>'''%(fox,t['pill'])
        bigtop,titop,cardtop,foottop,linktop=270,0,0,0,0
        body=f'''<div class="big" style="left:90px;top:240px;font-size:{t['bs']}px;line-height:1.02">{t['big']}</div>
<div class="ti" style="left:94px;top:{240+int(bl*bsz*1.02)+30}px;font-size:70px">{t['title']}</div>
<div class="card" style="left:90px;top:{240+int(bl*bsz*1.02)+30+tl*76+36}px;width:900px;border-color:{cc}"><small style="color:{cc}">{t['cl']}</small><p>{t['ct']}</p></div>
<div class="ft" style="left:90px;top:1145px">{t['foot']}</div>
<div class="lk" style="left:90px;top:1230px">zapthegame.com</div><div class="fr" style="right:90px;top:1243px">ÜCRETSİZ</div>'''
    else:
        head=f'''<div style="position:absolute;left:0;top:250px;width:1080px;text-align:center"><img src="data:image/png;base64,{fox}" style="width:170px;height:170px;filter:drop-shadow(0 0 40px #ffffffaa)"><div style="margin-top:6px;font:800 32px Outfit;letter-spacing:6px;color:#ffe46b">{t['pill']}</div></div>'''
        body=f'''<div class="big" style="left:0;width:1080px;text-align:center;top:{520 if bl*bsz<400 else 480}px;font-size:{bsz}px;line-height:1.02">{t['big']}</div>
<div class="ti" style="left:0;width:1080px;text-align:center;top:{(520 if bl*bsz<400 else 480)+int(bl*bsz*1.02)+40}px;font-size:70px">{t['title']}</div>
<div class="card" style="left:90px;top:{(520 if bl*bsz<400 else 480)+int(bl*bsz*1.02)+40+tl*76+50}px;width:900px;border-color:{cc}"><small style="color:{cc}">{t['cl']}</small><p>{t['ct']}</p></div>
<div class="ft" style="left:0;width:1080px;text-align:center;top:1545px">{t['foot']}</div>
<div style="position:absolute;left:0;top:1612px;width:1080px;display:flex;justify-content:center"><div class="lk" style="position:static">zapthegame.com</div></div>'''
    return f'''<html><head><style>{css}
*{{box-sizing:border-box}}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Outfit;color:#fff;background:linear-gradient({160 if P else 170}deg,#1b0a3c,#2a0f5c 52%,#0b3a5c)}}
.h1{{position:absolute;border-radius:50%}}
.hd{{position:absolute;left:90px;top:90px;display:flex;align-items:center;gap:20px}}.hd img{{width:92px;height:92px;filter:drop-shadow(0 0 22px #fff9)}}
.hd b{{font:900 44px Unbounded;letter-spacing:-2px}}.hd i{{font-style:normal;color:#ff5fa2}}.hd span{{font:700 22px Outfit;letter-spacing:9px;opacity:.85}}
.pill{{position:absolute;right:90px;top:108px;padding:12px 28px;border-radius:999px;background:#ffe46b29;border:1.5px solid #ffe46b99;font:800 24px Outfit;letter-spacing:3px;color:#ffe46b}}
.big{{position:absolute;font-family:Unbounded;font-weight:900;letter-spacing:-.05em;background:linear-gradient(135deg,#ffe46b,#ff5fa2);-webkit-background-clip:text;color:transparent}}
.ti{{position:absolute;font-family:Unbounded;font-weight:900;line-height:1.08;letter-spacing:-3px}}
.card{{position:absolute;padding:32px 40px;border-radius:36px;background:#ffffff1a;border:2px solid;}}
.card small{{display:block;font:800 24px Outfit;letter-spacing:4px}}.card p{{margin:12px 0 0;font:700 {42 if P else 44}px/1.2 Outfit}}
.ft{{position:absolute;font:700 {36 if P else 38}px Outfit;color:#ffffffeb}}
.lk{{position:absolute;padding:18px 48px;border-radius:999px;background:#fff;color:#1b0a3c;font:800 {40 if P else 42}px Outfit;letter-spacing:-.5px}}
.fr{{position:absolute;font:700 28px Outfit;letter-spacing:2px;opacity:.75}}
</style></head><body>
<div class="h1" style="left:-200px;top:-250px;width:1000px;height:1000px;background:radial-gradient(circle,#3a86ff66,transparent 64%)"></div>
<div class="h1" style="left:380px;top:{800 if P else 1100}px;width:1000px;height:1000px;background:radial-gradient(circle,#ff5fa25c,transparent 62%)"></div>
<div class="h1" style="left:600px;top:80px;width:700px;height:700px;background:radial-gradient(circle,#b9a8ff47,transparent 64%)"></div>
<div class="h1" style="left:140px;top:{260 if P else 500}px;width:800px;height:800px;border:2px solid #ffffff1f"></div>
{head}{body}</body></html>'''
os.makedirs(D+'/out',exist_ok=True)
day=datetime.date.today().isoformat()
with sync_playwright() as p:
    b=p.chromium.launch()
    for kind,h in (('post',1350),('story',1920)):
        pg=b.new_page(viewport={'width':1080,'height':h}); pg.set_content(page(kind)); pg.wait_for_timeout(500)
        f=f"{D}/out/{day}-{t['id']}-{kind}.jpg"; pg.screenshot(path=f,type='jpeg',quality=92); print(f)
    b.close()
open(D+'/out/caption.txt','w',encoding='utf-8').write(t['cap'])
print('ID',t['id'])
