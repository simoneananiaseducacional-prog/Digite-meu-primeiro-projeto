"""Carrossel de divulgação "Você já conhece a minha página?" (4 cards, escuro) + arte de story/status com espaço para o link (14/12/2026).
Uso: python3 carrossel_conheca_pagina.py pasta_saida
"""
import random
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter
F='/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos/fontes/'
import sys
W,H=1080,1350; M=92
PRETO=(13,13,13); OFF=(242,235,221); OURO=(182,138,76); VINHO=(91,23,36); CINZA=(185,176,163); TINTA=(30,28,26)
def fv(n,s,v):
    f=ImageFont.truetype(F+n,s); f.set_variation_by_name(v); return f
SB=lambda s:fv('CormorantGaramond.ttf',s,'Bold'); SBI=lambda s:fv('CormorantGaramond-Italic.ttf',s,'Bold Italic')
SM=lambda s:fv('CormorantGaramond.ttf',s,'SemiBold'); SMI=lambda s:fv('CormorantGaramond-Italic.ttf',s,'SemiBold Italic')
MB=lambda s:fv('Montserrat.ttf',s,'Bold'); MS=lambda s:fv('Montserrat.ttf',s,'SemiBold'); MX=lambda s:fv('Montserrat.ttf',s,'ExtraBold')
BEB=lambda s:ImageFont.truetype(F+'BebasNeue-Regular.ttf',s)
random.seed(7)
def textura(im,forca=10):
    n=Image.effect_noise((W,H),forca).convert('RGB')
    im=Image.blend(im,ImageOps.colorize(n.convert('L'),(0,0,0),(255,255,255)),0.035)
    v=Image.new('L',(W,H),0); dv=ImageDraw.Draw(v); dv.ellipse((-300,-300,W+300,H+300),fill=255)
    v=v.filter(ImageFilter.GaussianBlur(220))
    return Image.composite(im,Image.blend(im,Image.new('RGB',(W,H),(0,0,0)),0.25),v)
def papel(): return textura(Image.new('RGB',(W,H),OFF))
def escuro(): return textura(Image.new('RGB',(W,H),PRETO),20)
def foto(w,h,foco=(0.5,0.3),brilho=1.0):
    p=ImageOps.grayscale(Image.open(FOTO)); p=ImageOps.fit(p,(w,h),centering=foco,method=Image.LANCZOS)
    p=ImageEnhance.Contrast(p).enhance(1.18); p=ImageEnhance.Brightness(p).enhance(brilho)
    return p.convert('RGB')
def wrap(d,txt,font,maxw):
    out=[];line=''
    for w in txt.split():
        t=(line+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: line=t
        else: out.append(line); line=w
    out.append(line); return out
def bloco(d,x,y,txt,font,cor,maxw,lh=1.12):
    for l in wrap(d,txt,font,maxw): d.text((x,y),l,font=font,fill=cor); y+=int(font.size*lh)
    return y
def estrela(d,x,y,r,cor):
    d.polygon([(x,y-r),(x+r*0.22,y-r*0.22),(x+r,y),(x+r*0.22,y+r*0.22),(x,y+r),(x-r*0.22,y+r*0.22),(x-r,y),(x-r*0.22,y-r*0.22)],fill=cor)
def etiqueta(d,txt,cor,x=M,y=96):
    estrela(d,x+9,y+11,10,cor); d.text((x+34,y),txt,font=MB(21),fill=cor)
def espac(d,xy,txt,font,cor,esp=6,anchor='l'):
    x,y=xy; tot=sum(d.textlength(c,font=font)+esp for c in txt)-esp
    if anchor=='r': x-=tot
    for c in txt: d.text((x,y),c,font=font,fill=cor); x+=d.textlength(c,font=font)+esp
def rodape(d,k,claro):
    cor=(110,100,90) if claro else CINZA; y=H-92
    espac(d,(M,y),'MENTE MULHER ESTOICA',SM(24),cor,5)
    x0=M+int(sum(d.textlength(c,font=SM(24))+5 for c in 'MENTE MULHER ESTOICA'))+30; x1=W-M-110
    d.line((x0,y+14,x1,y+14),fill=cor,width=1)
    d.line((x0,y+14,x0+(x1-x0)*k/N,y+14),fill=OURO,width=3)
    d.text((W-M,y),f'{k:02d} / {N:02d}',font=MS(22),fill=cor,anchor='ra')


N=4
out=sys.argv[1].rstrip('/')+'/'
import os; os.makedirs(out,exist_ok=True)
def insta(d,cx,cy,s,cor,lw=6):
    d.rounded_rectangle((cx-s,cy-s,cx+s,cy+s),radius=int(s*0.55),outline=cor,width=lw)
    r=int(s*0.45); d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=cor,width=lw)
    d.ellipse((cx+s*0.52-7,cy-s*0.52-7,cx+s*0.52+7,cy-s*0.52+7),fill=cor)
def centro(d,y,txt,font,cor): d.text((W//2,y),txt,font=font,fill=cor,anchor='ma')
def nome(d,y,tam=40):
    t='MENTE MULHER ESTOICA'; f=MX(tam); esp=10
    tot=sum(d.textlength(c,font=f)+esp for c in t)-esp; espac(d,(W//2-tot/2,y),t,f,OFF,esp)

# 1 capa
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'CONVITE',OURO)
estrela(d,W//2,330,34,OURO)
centro(d,430,'Você já conhece',SB(110),OFF)
centro(d,550,'a minha página?',SBI(110),OURO)
d.line((W//2-80,740,W//2+80,740),fill=OURO,width=3)
nome(d,800)
centro(d,880,'Filosofia, ciência e vida real.',SMI(58),CINZA)
d.text((W-M,1150),'arraste  ›',font=MB(26),fill=OURO,anchor='ra')
rodape(d,1,False); im.save(out+'01.jpg',quality=95)

# 2 o que encontra
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'01  ·  CONTEÚDO',OURO)
d.text((M,200),'O que você',font=SB(104),fill=OFF)
d.text((M,310),'encontra por lá?',font=SBI(104),fill=OURO)
y=520
for t in ['Estoicismo e filosofia','Neurociência','Psicanálise e hipnose','Comunicação Não Violenta','Desenvolvimento humano']:
    d.rounded_rectangle((M,y,W-M,y+100),50,outline=(95,88,80),width=2)
    estrela(d,M+56,y+50,13,OURO)
    d.text((M+100,y+50),t,font=SB(50),fill=OFF,anchor='lm'); y+=122
rodape(d,2,False); im.save(out+'02.jpg',quality=95)

# 3 frase
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'02  ·  PROPÓSITO',OURO)
d.line((M+20,330,M+20,830),fill=OURO,width=3)
d.text((M+70,330),'Fortalecer-se',font=SB(118),fill=OFF)
d.text((M+70,450),'sem endurecer.',font=SBI(118),fill=OURO)
d.text((M+70,610),'Sentir',font=SB(118),fill=OFF)
d.text((M+70,730),'sem se perder.',font=SBI(118),fill=OURO)
bloco(d,M+70,940,'Reflexões sobre escolhas, comportamento, relações, valores e maturidade emocional.',SM(52),CINZA,W-2*M-70,1.18)
rodape(d,3,False); im.save(out+'03.jpg',quality=95)

# 4 convite final
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'03  ·  VENHA',OURO)
centro(d,250,'Conhecimento',SB(112),OFF)
centro(d,370,'para a vida real.',SBI(112),OURO)
centro(d,560,'Um espaço de aprendizagem',SM(54),CINZA)
centro(d,625,'para homens e mulheres.',SM(54),CINZA)
insta(d,W//2,820,70,OFF)
centro(d,925,'@mente_mulher_estoica',MB(46),OFF)
d.rounded_rectangle((M+60,1040,W-M-60,1140),50,fill=OURO)
centro(d,1066,'Venha conhecer meu trabalho!',MB(38),PRETO)
rodape(d,4,False); im.save(out+'04.jpg',quality=95)

# story / status 1080x1920
W,H=1080,1920
im=escuro(); d=ImageDraw.Draw(im)
estrela(d,W//2,300,32,OURO)
centro(d,390,'Você já conhece',SB(108),OFF)
centro(d,505,'a minha página?',SBI(108),OURO)
d.line((W//2-80,700,W//2+80,700),fill=OURO,width=3)
nome(d,760)
centro(d,840,'Filosofia, ciência e vida real.',SMI(58),CINZA)
y=1000
for t in ['Estoicismo','Neurociência','Comunicação Não Violenta','Desenvolvimento humano']:
    estrela(d,W//2-d.textlength(t,font=SB(52))/2-34,y+28,10,OURO); centro(d,y,t,SB(52),OFF); y+=80
d.rounded_rectangle((M+40,1410,W-M-40,1560),30,outline=OURO,width=2)
centro(d,1455,'cole o link aqui',MS(34),(110,100,90))
centro(d,1660,'@mente_mulher_estoica',MB(44),OFF)
centro(d,1730,'Fortalecer-se sem endurecer.',SMI(46),OURO)
im.save(out+'story.jpg',quality=95)
