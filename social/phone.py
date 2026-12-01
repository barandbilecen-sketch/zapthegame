import os
D=os.path.dirname(os.path.abspath(__file__))
import base64
fox=base64.b64encode(open(os.path.join(D,'fox.png'),'rb').read()).decode()
css=open(os.path.join(D,'fonts.css')).read()
def chip(t,c='#ff5fa2'): return f'<span class="ch" style="background:{c}22;border-color:{c}88;color:#fff">{t}</span>'

def orbs(spec,hl=None):
    out='<div class="field">'
    for i,(x,y,c) in enumerate(spec):
        win=(hl==i)
        out+=f'<u style="left:{x}%;top:{y}%;background:radial-gradient(circle at 35% 30%,#fff,{c} 62%);box-shadow:0 0 {50 if win else 26}px {c};{"outline:6px solid #ffe46b;outline-offset:10px" if win else ""}"></u>'
    return out+'</div>'
C=['#ff5fa2','#3a86ff','#2ee59d','#b9a8ff','#ff9d4f']
M={}
def add(k,t,sub,g,bg,screen,pill='OYUN MODU'): M[k]=dict(t=t,sub=sub,g=g,bg=bg,screen=screen,pill=pill)
add('tek','Seçim','Parmağını koy, şans birini seçsin!','#ffe46b,#ff5fa2','#ff5fa2',
 '<div class="hint" style="margin-top:30px">PARMAKLARINI KOY</div>'+orbs([(10,12,C[0]),(58,6,C[1]),(30,38,'#ffffff'),(66,48,C[2]),(8,62,C[3])],2)+'<div class="lab" style="margin-top:auto">Şans seçti ✨</div>')
add('takim','Takım','Parmaklar renkli takımlara bölünür!','#3a86ff,#ff5fa2','#3a86ff',
 '<div class="hint" style="margin-top:30px">TAKIMLAR HAZIR 🎨</div>'+orbs([(8,10,'#3a86ff'),(58,6,'#ff5fa2'),(30,36,'#3a86ff'),(64,46,'#ff5fa2'),(8,60,'#ff5fa2')])+'<div class="btns"><div class="b2" style="border-color:#3a86ff">Mavi 2</div><div class="b2" style="border-color:#ff5fa2">Pembe 3</div></div>')
add('bomba','Bomba','Gizli bomba birinde patlar. Kimde?','#ff9d4f,#ff5fa2','#ff9d4f',
 '<div class="hint" style="margin-top:30px">TIK TIK TIK…</div><div style="font-size:170px;margin-top:70px">💣</div><div class="word" style="font-size:44px;border-color:#ff5fa2;margin-top:40px">Kimde patlayacak?</div><div class="btns"><div class="b1" style="width:100%">Parmağını koy</div></div>')
add('zar','Zar','Herkes için zar atılır, en yüksek kazanır!','#ffe46b,#2ee59d','#2ee59d',
 '<div class="hint" style="margin-top:30px">ZAR ATILDI 🎲</div><div class="dice"><div>6</div><div>3</div><div>5</div><div>2</div></div><div class="lab" style="margin-top:30px">En yüksek: 6 👑</div>')
add('dc','Doğruluk / Cesaret','Seçilene rastgele soru ya da görev çıkar!','#b9a8ff,#ff5fa2','#7a2cff',
 '<div class="hint" style="margin-top:30px">SIRA SENDE</div><div style="font-size:130px;margin-top:30px">🎭</div><div class="word" style="font-size:40px;margin-top:30px">Doğruluk mu, Cesaret mi?</div><div class="btns"><div class="b2">Doğruluk</div><div class="b1">Cesaret</div></div>')
add('ceza','Ceza','Seçilene komik bir ceza kartı çıkar!','#ff5fa2,#ff9d4f','#ff5fa2',
 '<div class="hint" style="margin-top:30px">CEZA KARTI 😈</div><div class="word" style="font-size:40px;line-height:1.2;margin-top:40px;border-color:#ff5fa2;padding:50px 20px">Kedi gibi miyavlayarak odayı bir tur dolaş!</div><div class="btns"><div class="b2">Pas</div><div class="b1">Yaptım ✓</div></div>')
add('hedef','Hedef Süre','Hedefe en yakın bırakan kazanır!','#2ee59d,#3a86ff','#2ee59d',
 '<div class="hint" style="margin-top:30px">HEDEF</div><div class="word" style="font-size:90px;margin-top:20px">7,00 sn</div>'+orbs([(14,8,C[0]),(60,8,C[1]),(36,34,C[2])])+'<div class="lab" style="margin-top:auto">Parmağını basılı tut 🎯</div>')
add('sise','Şişe Çevirme','Şişe döner, yavaşlar, birini gösterir!','#ffe46b,#2ee59d','#ffd400',
 '<div class="hint" style="margin-top:30px">ŞİŞE DÖNÜYOR</div><div class="ringw"><b style="left:8%;top:10%;background:'+C[0]+'"></b><b style="right:8%;top:10%;background:'+C[1]+'"></b><b style="left:8%;bottom:10%;background:'+C[2]+'"></b><b style="right:8%;bottom:10%;background:'+C[4]+'"></b><span>🍾</span></div>')
add('cark','Çark','Seçenekleri yaz, çarkı çevir, kader seçsin!','#ff9d4f,#ff5fa2','#ff5fa2',
 '<div class="hint" style="margin-top:30px">KARAR ÇARKI</div><div class="wheel"><span>Pizza</span><span>Burger</span><span>Kebap</span><span>Sushi</span></div><div class="word" style="font-size:44px;margin-top:30px;padding:22px 10px">🍕 Pizza</div>')
add('yazitura','Yazı Tura','Havaya at, şans karar versin!','#ffe46b,#ff9d4f','#ffd400',
 '<div class="hint" style="margin-top:30px">HAVADA…</div><div class="coin">🪙</div><div class="word" style="font-size:60px;margin-top:40px">YAZI</div><div class="btns"><div class="b1" style="width:100%">Tekrar at</div></div>')
add('sayi','Sayı Seçici','Aralığı seç, şans bir sayı çeksin!','#3a86ff,#2ee59d','#3a86ff',
 '<div class="hint" style="margin-top:30px">1 İLE 10 ARASI</div><div class="word" style="font-size:150px;margin-top:40px;padding:50px 10px">7</div><div class="btns"><div class="b1" style="width:100%">Çek 🎰</div></div>')
add('sohbet','Muhabbet','Yakınlaştıran sohbet soruları!','#ff5fa2,#b9a8ff','#ff5fa2',
 '<div class="hint" style="margin-top:30px">MUHABBET 💬</div><div class="word" style="font-size:40px;line-height:1.25;margin-top:40px;border-color:#ff5fa2;padding:50px 20px">Seni en çok ne güldürür?</div><div class="btns"><div class="b1" style="width:100%">Sonraki soru ➜</div></div>')
add('sevgilisor','Sevgiline Sor','Birbirinizi daha iyi tanımak için sorular!','#ff5fa2,#ffe46b','#ff5fa2',
 '<div class="hint" style="margin-top:30px">SEVGİLİNE SOR 💞</div><div class="word" style="font-size:38px;line-height:1.25;margin-top:40px;border-color:#ff5fa2;padding:50px 20px">Birlikte yaptığımız en güzel anı hangisi?</div><div class="btns"><div class="b2">Pas</div><div class="b1">Sonraki ➜</div></div>')
add('online','Online Oda','Uzaktaysanız da oynayın, 8 kişiye kadar!','#2ee59d,#3a86ff','#3a86ff',
 '<div class="hint" style="margin-top:30px">ODA KODU</div><div class="word" style="font-size:62px;margin-top:20px;letter-spacing:6px">K7P2Q</div><div class="roles" style="gap:14px;margin-top:30px"><i style="--c:#ff5fa2;width:120px;height:120px;font-size:64px">🙂</i><i style="--c:#3a86ff;width:120px;height:120px;font-size:64px">😎</i><i style="--c:#2ee59d;width:120px;height:120px;font-size:64px">🤓</i><i style="--c:#ffe46b;width:120px;height:120px;font-size:64px">😄</i></div><div class="btns"><div class="b1" style="width:100%">Odaya katıl</div></div>',pill='ONLINE')
add('tema','44 Tema','Oyunu kendi tarzına göre boya!','#b9a8ff,#ff5fa2','#7a2cff',
 '<div class="hint" style="margin-top:30px">RENKLER 🎨</div><div class="themes"><i style="background:linear-gradient(135deg,#0b1f3a,#00e5ff)"></i><i style="background:linear-gradient(135deg,#ff7a18,#af002d)"></i><i style="background:linear-gradient(135deg,#0b3a5c,#2ee59d)"></i><i style="background:linear-gradient(135deg,#1b0a3c,#b9a8ff)"></i><i style="background:linear-gradient(135deg,#ff5fa2,#ffe46b)"></i><i style="background:linear-gradient(135deg,#0f2d1f,#5ecf7a)"></i></div><div class="lab" style="margin-top:30px">Neon Gece · Gün Batımı · Okyanus…</div>',pill='GÖRÜNÜM')
EXTRA="""
.field{position:relative;width:100%;height:420px;margin-top:20px}.field u{position:absolute;width:150px;height:150px;border-radius:50%}
.dice{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:40px}.dice div{width:170px;height:170px;border-radius:34px;background:#fff;color:#1b0a3c;font:900 100px/170px Unbounded}
.ringw{position:relative;width:380px;height:380px;border-radius:50%;border:4px solid rgba(255,255,255,.2);margin-top:40px}.ringw b{position:absolute;width:90px;height:90px;border-radius:50%;box-shadow:0 0 30px currentColor}.ringw span{position:absolute;left:0;right:0;top:110px;font-size:150px;transform:rotate(-50deg)}
.wheel{width:380px;height:380px;border-radius:50%;margin-top:30px;background:conic-gradient(#ff5fa2 0 25%,#ffe46b 0 50%,#2ee59d 0 75%,#3a86ff 0);position:relative;border:8px solid #fff}.wheel span{position:absolute;font:800 26px Outfit;color:#1b0a3c}.wheel span:nth-child(1){right:40px;top:90px}.wheel span:nth-child(2){left:90px;top:70px}.wheel span:nth-child(3){left:40px;bottom:90px}.wheel span:nth-child(4){right:50px;bottom:70px}
.coin{font-size:230px;margin-top:40px;transform:rotate(-12deg)}
.themes{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:30px;width:100%}.themes i{height:170px;border-radius:30px;border:3px solid rgba(255,255,255,.35)}
"""
