"""Carrossel Ep. 2 "E se o seu maior arrependimento..." (série Viver a própria vida, 15/12/2026), padrão da marca validada.
Uso: python3 carrossel_arrependimento.py pasta_saida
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


N=7
out=sys.argv[1].rstrip('/')+'/'
import os; os.makedirs(out,exist_ok=True)
def fonte(d,x,y,txt,cor): d.text((x,y),txt,font=MB(21),fill=cor)
def ampulheta(d,cx,cy,w,h,cor,lw=3):
    d.line((cx-w//2,cy-h//2,cx+w//2,cy-h//2),fill=cor,width=lw); d.line((cx-w//2,cy+h//2,cx+w//2,cy+h//2),fill=cor,width=lw)
    d.line((cx-w//2+14,cy-h//2,cx,cy),fill=cor,width=lw); d.line((cx+w//2-14,cy-h//2,cx,cy),fill=cor,width=lw)
    d.line((cx-w//2+14,cy+h//2,cx,cy),fill=cor,width=lw); d.line((cx+w//2-14,cy+h//2,cx,cy),fill=cor,width=lw)
    d.polygon([(cx-w//2+50,cy+h//2-4),(cx+w//2-50,cy+h//2-4),(cx,cy+h//2-60)],fill=cor)
    d.line((cx,cy,cx,cy+h//2-60),fill=cor,width=2)

# 1 capa
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'SÉRIE  ·  VIVER A PRÓPRIA VIDA  ·  EP. 2',OURO)
ampulheta(d,W-M-90,330,150,260,OURO)
y=bloco(d,M,470,'E se o seu maior arrependimento',SB(96),OFF,W-2*M,1.04)
y=bloco(d,M,y+10,'não for um erro,',SB(96),OFF,W-2*M,1.04)
y=bloco(d,M,y+30,'mas a vida que você não se permitiu viver?',SBI(92),OURO,W-2*M,1.04)
d.line((M,1170,M+120,1170),fill=OURO,width=3)
d.text((M,1192),'Arrependimento e autoconhecimento',font=MS(28),fill=OFF)
d.text((W-M,1192),'arraste  ›',font=MB(26),fill=OURO,anchor='ra')
im.save(out+'01.jpg',quality=95)

# 2 história
im=papel(); d=ImageDraw.Draw(im)
d.text((W-M+10,H-560),'60',font=MX(330),fill=(232,218,206),anchor='ra')
etiqueta(d,'01  ·  UMA HISTÓRIA',VINHO)
y=300
for i,t in enumerate(['Adiou a faculdade para não contrariar o pai.','Depois, veio o casamento.','Depois, os filhos.']):
    estrela(d,M+10,y+26,10,OURO)
    y=bloco(d,M+44,y,t,SB(60),TINTA,W-2*M-44,1.1)+34
d.line((M+10,y+10,M+10,y+60),fill=OURO,width=2); y+=90
y=bloco(d,M,y,'Aos 60, ainda diz:',SM(56),TINTA,W-2*M)
d.text((M,y+20),'“Um dia eu faço.”',font=SBI(130),fill=VINHO)
rodape(d,2,True); im.save(out+'02.jpg',quality=95)

# 3 pesquisa
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'02  ·  O QUE A PESQUISA MOSTRA',OURO)
y=bloco(d,M,260,'Psicólogos pediram a centenas de pessoas que contassem seus arrependimentos.',SM(54),CINZA,W-2*M,1.15)
d.line((M+20,y+50,M+20,y+560),fill=OURO,width=3)
y=bloco(d,M+70,y+50,'Os que mais duravam não eram sobre deveres esquecidos.',SB(72),OFF,W-2*M-70,1.06)
y=bloco(d,M+70,y+30,'Eram sobre quem elas queriam ser e não se permitiram.',SBI(80),OURO,W-2*M-70,1.04)
d.text((M+70,y+30),'DAVIDAI & GILOVICH, 2018  ·  EMOTION  ·  SEIS ESTUDOS',font=MB(21),fill=CINZA)
rodape(d,3,False); im.save(out+'03.jpg',quality=95)

# 4 confissão
im=papel(); d=ImageDraw.Draw(im)
etiqueta(d,'03  ·  A DESCULPA',VINHO)
d.text((M,300),'A gente chama de',font=SM(64),fill=TINTA)
d.text((M,400),'falta de',font=SB(150),fill=TINTA); d.text((M,560),'tempo.',font=SB(150),fill=TINTA)
wt=d.textlength('falta de',font=SB(150)); d.line((M-10,500,M+wt+10,470),fill=VINHO,width=8)
wt2=d.textlength('tempo.',font=SB(150)); d.line((M-10,660,M+wt2+10,630),fill=VINHO,width=8)
d.line((M,800,M,1080),fill=OURO,width=4)
bloco(d,M+40,800,'Muitas vezes, é medo de decepcionar quem a gente ama.',SBI(76),VINHO,W-2*M-40,1.06)
rodape(d,4,True); im.save(out+'04.jpg',quality=95)

# 5 contraste
im=escuro(); pap=papel().crop((0,0,W//2,H)); im.paste(pap,(0,0)); d=ImageDraw.Draw(im)
etiqueta(d,'04  ·  DUAS ESCOLHAS',VINHO)
cx1,cx2=W//4,3*W//4
d.text((cx1,330),'PARA AGRADAR',font=BEB(88),fill=VINHO,anchor='mm')
d.text((cx2,330),'POR SI',font=BEB(88),fill=OFF,anchor='mm')
for cx,c1,lab,a,b,cor in [(cx1,VINHO,'HOJE','evita o conflito',None,TINTA),(cx2,OURO,'HOJE','aguenta o desconforto',None,OFF)]:
    pass
L=[('HOJE','evita o conflito'),('DEPOIS','carrega o “e se”')]
R=[('HOJE','aguenta o desconforto'),('DEPOIS','dorme em paz')]
for i,((la,a),(lb,b)) in enumerate(zip(L,R)):
    y=480+i*280
    d.text((cx1,y),la,font=MB(24),fill=VINHO,anchor='mm'); bloco_c=wrap(d,a,SB(56),W//2-150)
    for k,l in enumerate(bloco_c): d.text((cx1,y+50+k*62),l,font=SB(56),fill=TINTA,anchor='ma')
    d.text((cx2,y),lb,font=MB(24),fill=OURO,anchor='mm')
    for k,l in enumerate(wrap(d,b,SB(56),W//2-150)): d.text((cx2,y+50+k*62),l,font=SB(56),fill=OFF,anchor='ma')
d.ellipse((W//2-44,660,W//2+44,748),fill=PRETO,outline=OURO,width=2); estrela(d,W//2,704,24,OURO)
d.rectangle((0,1060,W,H),fill=PRETO); d.line((M,1060,W-M,1060),fill=OURO,width=1)
d.text((W//2,1130),'O desconforto passa. O “e se” fica.',font=SBI(56),fill=OURO,anchor='mm')
rodape(d,5,False); im.save(out+'05.jpg',quality=95)

# 6 passo a passo
im=papel(); d=ImageDraw.Draw(im)
etiqueta(d,'05  ·  COMECE ESTA SEMANA',VINHO)
d.text((M,190),'QUATRO PASSOS',font=BEB(130),fill=TINTA)
y=380
for i,t in enumerate(['Nomeie um sonho adiado.','Pergunte: o que me impede é fato ou medo da opinião?','Dê um passo pequeno esta semana.','Comunique, sem pedir permissão.'],1):
    ls=wrap(d,t,SB(48),W-2*M-170); hh=max(108,40+len(ls)*56)
    d.rounded_rectangle((M+30,y,W-M,y+hh),54,outline=(120,105,95),width=2)
    d.ellipse((M,y+hh//2-50,M+100,y+hh//2+50),fill=VINHO); d.text((M+50,y+hh//2),str(i),font=MB(44),fill=OFF,anchor='mm')
    yy=y+hh//2-len(ls)*56//2
    for l in ls: d.text((M+130,yy),l,font=SB(48),fill=TINTA); yy+=56
    y+=hh+30
d.text((M,y+20),'Salve para reler quando bater a dúvida.',font=SMI(46),fill=VINHO)
rodape(d,6,True); im.save(out+'06.jpg',quality=95)

# 7 fecho
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'06  ·  ESCOLHA',OURO)
d.text((W//2,300),'“',font=SB(260),fill=OURO,anchor='mm')
y=bloco(d,M,410,'Você não controla o que pensam das suas escolhas.',SB(80),OFF,W-2*M,1.06)
y=bloco(d,M,y+20,'Mas decide quais escolhas faz.',SBI(80),OURO,W-2*M,1.04)
d.text((M,y+24),'EPICTETO, MANUAL, 1',font=MB(21),fill=CINZA)
d.line((M,y+100,M+110,y+100),fill=OURO,width=3)
y=bloco(d,M,y+140,'Qual sonho você ainda adia?',SM(56),OFF,W-2*M)
d.rounded_rectangle((M,y+40,M+760,y+130),45,outline=OURO,width=2)
d.text((M+380,y+85),'Me conta nos comentários',font=MB(31),fill=OFF,anchor='mm')
rodape(d,7,False); im.save(out+'07.jpg',quality=95)

ims=[Image.open(out+f'0{i}.jpg').resize((360,450)) for i in range(1,8)]
sh=Image.new('RGB',(360*4+50,450*2+30),(50,50,50))
for i,m in enumerate(ims): sh.paste(m,(10+(i%4)*370,10+(i//4)*460))
sh.save(out+'folha.jpg',quality=88)
print('ok',out)
