#!/usr/bin/env python3
"""Gunluk Zap! Instagram gorseli (sayfanin telefon-maketli tasarimi).
python3 render.py          -> siradaki konu (state.json)
python3 render.py <id>     -> belirli konu
Cikti: out/<tarih>-<id>-post.jpg (1080x1350), -story.jpg (1080x1920), out/caption.txt"""
import json,sys,os,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import phone
from phone import M,EXTRA,css,fox,add,D
def scr(hint,text,fs=40,col='#ff5fa2',emoji='',b2='Pas',b1='Sonraki ➜',pad=50):
    e=f'<div style="font-size:120px;margin-top:30px">{emoji}</div>' if emoji else ''
    btn=f'<div class="btns"><div class="b2">{b2}</div><div class="b1">{b1}</div></div>' if b1 else ''
    return f'<div class="hint" style="margin-top:30px">{hint}</div>{e}<div class="word" style="font-size:{fs}px;line-height:1.25;margin-top:36px;border-color:{col};padding:{pad}px 20px">{text}</div>{btn}'
add('yeni','Yeni sorular','1000+ yeni soru ve kelime!','#b9a8ff,#ff5fa2','#7a2cff',scr('DOĞRULUK 🤔','Hiç korkudan çığlık attın mı?',40,'#b9a8ff'),pill='GÜNCELLEME')
add('casus','Casus','Herkes mekanı görür, biri hariç!','#2ec5c0,#7c8cff','#2ec5c0','<div class="hint" style="margin-top:30px">SENİN KARTIN</div><div class="word" style="margin-top:36px;padding:44px 10px;border-color:#ffe46b"><div style="font-size:100px">🏨</div>OTEL</div><div class="lab" style="margin-top:30px">Diğerleri de aynı mekanı görür.<br>Biri hariç…</div><div class="btns"><div class="b2" style="width:100%">Kartı sakla</div></div>',pill='YENİ OYUN')
add('vampir','Vampir Köylü','Gece oldu, gözler kapansın!','#ff5470,#ff5fa2','#d1264b',scr('GECE OLDU 🌙','Vampirleri bul ya da köyü ele geçir.',38,'#d1264b','🧛','','',40) if False else '<div class="hint" style="margin-top:30px">GECE OLDU 🌙</div><div style="font-size:150px;margin-top:40px">🧛</div><div class="word" style="font-size:36px;line-height:1.25;margin-top:30px;border-color:#d1264b;padding:36px 14px">Vampirleri bul ya da köyü ele geçir.</div><div class="lab" style="margin-top:24px">Sesli anlatıcı hepsini yönetir.</div>',pill='YENİ OYUN')
add('hic','Ben Hiç…','Yapmış olan elini kaldırsın!','#34d6a0,#ffe46b','#34d6a0',scr('BEN HİÇ 🍹','Ben hiç asansörde kötü koku bırakmadım.',36,'#34d6a0',b2='Geç',b1='Sonraki kart ➜'),pill='YENİ OYUN')
add('kdo','Kim Daha Olası?','Hepsi aynı anda parmakla gösterir!','#ffe46b,#ff5fa2','#ffcf3f',scr('KİM DAHA OLASI?','Kim ocağı açık unutmuştur dersin?',38,'#ffe46b',b2='3-2-1 göster!',b1='Sonraki kart ➜'),pill='YENİ OYUN')
add('kelime','Kelime','Yasaklı kelimeleri söylemeden anlat!','#ffcf3f,#ff5fa2','#ffcf3f','<div class="hint" style="margin-top:30px">SÜRE 0:45</div><div class="word" style="font-size:60px;margin-top:30px;border-color:#ffcf3f;padding:40px 10px">Pizza</div><div class="lab" style="margin-top:24px">Yasak: hamur · peynir · İtalya · dilim</div><div class="btns"><div class="b2">Pas</div><div class="b1">Bildik ✓</div></div>',pill='YENİ OYUN')
add('benkimim','Ben Kimim?','Telefonu alnına tut, tahmin et!','#ff6ec7,#ffe46b','#ff6ec7','<div class="hint" style="margin-top:30px">TELEFONU ALNINA TUT 🤳</div><div class="word" style="font-size:62px;margin-top:60px;border-color:#ff6ec7;padding:70px 10px">Zürafa</div><div class="lab" style="margin-top:30px">Eğ: Geç · Yukarı: Bildin</div>',pill='YENİ OYUN')
add('sahte','Sahtekâr Kelime','Biri farklı kelimeyi aldı, kim?','#ff8a3d,#ff5fa2','#ff8a3d','<div class="hint" style="margin-top:30px">SENİN KELİMEN</div><div class="word" style="font-size:64px;margin-top:40px;border-color:#ff8a3d;padding:60px 10px">Çay</div><div class="lab" style="margin-top:30px">Biri “Kahve”yi aldı.<br>Sahtekâr kim?</div><div class="btns"><div class="b2" style="width:100%">Kartı sakla</div></div>',pill='YENİ OYUN')
add('genel','Parmağını koy','Şans seçsin!','#ffe46b,#ff5fa2','#ff5fa2',M['tek']['screen'],pill='ÜCRETSİZ')
MAP={'yeni-icerik':'yeni','secim':'tek','muhabbet':'sohbet'}
T=json.load(open(D+'/topics.json',encoding='utf-8'))
st=json.load(open(D+'/state.json')) if os.path.exists(D+'/state.json') else {'i':0}
if len(sys.argv)>1: t=[x for x in T if x['id']==sys.argv[1]][0]
else:
    t=T[st['i']%len(T)]; st['i']=(st['i']+1)%len(T); json.dump(st,open(D+'/state.json','w'))
k=MAP.get(t['id'],t['id'])
if k not in M: raise SystemExit('M yok: '+k)
def page(w,h,off):
    d=M[k]
    return f"""<html><head><style>{css}
*{{box-sizing:border-box}}body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;position:relative;font-family:Outfit;color:#fff;background:
radial-gradient(900px 700px at 15% {85 if h<1500 else 70}%,{d['bg']}aa,transparent 70%),radial-gradient(800px 700px at 95% 70%,#ff5fa288,transparent 70%),linear-gradient(180deg,#1b0a3c,#2a0f5c 50%,#3a1478)}}
.wrap{{position:absolute;left:0;top:{off}px;width:1080px;height:1350px}}
.logo{{position:absolute;top:70px;left:0;right:0;text-align:center;font:900 64px Unbounded;background:linear-gradient(180deg,#fff,#b9a8ff);-webkit-background-clip:text;color:transparent}}
.logo em{{font-style:normal;background:linear-gradient(180deg,#ffe46b,#ff5fa2);-webkit-background-clip:text;color:transparent}}
.tg{{position:absolute;top:150px;left:0;right:0;text-align:center;font:600 22px Outfit;letter-spacing:10px;opacity:.85}}
.h{{position:absolute;top:215px;left:0;right:0;padding-bottom:.2em;text-align:center;font:900 {96 if len(d['t'])<13 else 80 if len(d['t'])<17 else 66}px/1.05 Unbounded;letter-spacing:-2px;background:linear-gradient(90deg,{d['g']});-webkit-background-clip:text;color:transparent}}
.sub{{position:absolute;top:330px;left:60px;right:60px;text-align:center;font:700 40px/1.25 Outfit}}
.ring{{position:absolute;border-radius:50%;border:3px solid rgba(255,228,107,.35);left:130px;top:520px;width:820px;height:820px}}
.orb{{position:absolute;border-radius:50%;box-shadow:0 0 40px currentColor}}
.ph{{position:absolute;left:300px;top:470px;width:480px;height:1000px;border-radius:70px;background:#0c0620;border:12px solid #07031a;box-shadow:0 0 0 3px rgba(255,255,255,.18),0 40px 90px rgba(0,0,0,.55);transform:rotate(-5deg);overflow:hidden}}
.sc{{position:absolute;left:0;right:0;top:0;height:850px;padding:60px 30px 30px;display:flex;flex-direction:column;align-items:center;text-align:center;background:radial-gradient(500px 400px at 50% 0%,#3b1c7a,#150a38 70%)}}
.hint{{margin-top:60px;font:700 22px Outfit;letter-spacing:6px;color:#b9a8ff}}
.word{{margin-top:26px;width:100%;padding:36px 10px;border-radius:30px;background:#2a1568;border:3px solid #ffe46b;font:900 64px Unbounded;letter-spacing:-1px}}
.lab{{margin-top:22px;font:700 24px/1.3 Outfit;color:#ffd6e8;letter-spacing:1px}}
.btns{{display:flex;gap:14px;width:100%;margin-top:auto}}
.b1,.b2{{flex:1;padding:22px 0;border-radius:999px;font:900 26px Outfit;text-align:center}}
.b1{{background:linear-gradient(135deg,#ffe46b,#ffb52f);color:#2a1700}}.b2{{background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.3)}}
.roles{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:30px}}
.roles i{{font-style:normal;width:170px;height:170px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:96px;border:6px solid var(--c);background:rgba(255,255,255,.06);box-shadow:0 0 30px var(--c)}}
.cta{{position:absolute;left:64px;top:470px;padding:20px 34px;border-radius:999px;background:linear-gradient(135deg,#ffe46b,#ff5fa2);color:#1b0a3c;font:900 30px Outfit;transform:rotate(-6deg);box-shadow:0 14px 40px rgba(255,95,162,.5)}}
.fox{{position:absolute;left:40px;top:1262px;display:flex;align-items:center;gap:10px;font:700 27px Outfit}}.fox img{{width:48px}}
.spark{{position:absolute;color:#ffe46b;font-size:52px}}
{EXTRA}</style></head><body><div class="wrap">
<div class="logo">ZAP<em>!</em></div><div class="tg">THE GAME</div>
<div class="h">{d['t']}</div><div class="sub">{d['sub']}</div>
<div class="ring"></div>
<div class="orb" style="left:70px;top:620px;width:110px;height:110px;color:#ff5fa2;background:radial-gradient(circle at 35% 30%,#fff,#ff5fa2 60%)"></div>
<div class="orb" style="left:900px;top:520px;width:90px;height:90px;color:#3a86ff;background:radial-gradient(circle at 35% 30%,#fff,#3a86ff 60%)"></div>
<div class="orb" style="left:60px;top:1000px;width:130px;height:130px;color:#2ee59d;background:radial-gradient(circle at 35% 30%,#fff,#2ee59d 60%)"></div>
<div class="spark" style="left:210px;top:460px">✦</div><div class="spark" style="left:930px;top:900px;font-size:40px">✦</div>
<div class="ph"><div class="sc">{d['screen']}</div></div>
<div class="fox"><img src="data:image/png;base64,{fox}">zapthegame.com</div>
<div class="cta">{d.get("pill","OYUN MODU")}</div>
</div></body></html>"""
from playwright.sync_api import sync_playwright
os.makedirs(D+'/out',exist_ok=True)
day=datetime.date.today().isoformat()
with sync_playwright() as p:
    b=p.chromium.launch()
    for kind,h,off in (('post',1350,0),('story',1920,285)):
        pg=b.new_page(viewport={'width':1080,'height':h}); pg.set_content(page(1080,h,off)); pg.wait_for_timeout(600)
        f=f"{D}/out/{day}-{t['id']}-{kind}.jpg"; pg.screenshot(path=f,type='jpeg',quality=92); print(f)
    b.close()
open(D+'/out/caption.txt','w',encoding='utf-8').write(t['cap'])
print('ID',t['id'])
