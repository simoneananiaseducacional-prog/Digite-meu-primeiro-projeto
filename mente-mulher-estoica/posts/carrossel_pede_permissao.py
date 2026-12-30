"""Carrossel "Por que ela ainda pede permissão?" no padrão da marca validada (14/12/2026), par do reel do cabelo.
Uso: python3 carrossel_pede_permissao.py pasta_saida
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


N=9
out=sys.argv[1].rstrip('/')+'/'
import os; os.makedirs(out,exist_ok=True)
CINZA_T=(110,100,90)
def fonte(d,x,y,txt,cor): d.text((x,y),txt,font=MB(21),fill=cor)
def espelho(d,cx,cy,w,h,cor,lw=3):
    d.rounded_rectangle((cx-w//2,cy-h//2,cx+w//2,cy+h//2),radius=w//2,outline=cor,width=lw)
    d.rounded_rectangle((cx-w//2+18,cy-h//2+18,cx+w//2-18,cy+h//2-18),radius=w//2-18,outline=cor,width=1)
    d.line((cx-w//4,cy-h//3,cx-w//8,cy-h//3-30),fill=cor,width=2)
    d.line((cx,cy+h//2,cx,cy+h//2+40),fill=cor,width=lw); d.line((cx-70,cy+h//2+40,cx+70,cy+h//2+40),fill=cor,width=lw)

# 1 capa
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'SÉRIE  ·  VIVER A PRÓPRIA VIDA',OURO)
espelho(d,800,560,300,600,OURO)
d.text((M,560),'Ela tem',font=SB(112),fill=OFF)
d.text((M,672),'mais de',font=SB(112),fill=OFF)
d.text((M,800),'50',font=MX(96),fill=OFF); d.text((M+d.textlength('50',font=MX(96))+24,784),'anos',font=SB(112),fill=OFF)
d.text((M,915),'e ainda pede',font=SBI(104),fill=OURO)
d.text((M,1020),'permissão.',font=SBI(104),fill=OURO)
d.line((M,1170,M+120,1170),fill=OURO,width=3)
d.text((M,1192),'Por quê?',font=MS(32),fill=OFF)
d.text((W-M,1192),'arraste  ›',font=MB(26),fill=OURO,anchor='ra')
im.save(out+'01.jpg',quality=95)

# 2 amor condicional (número grande)
im=papel(); d=ImageDraw.Draw(im)
d.text((M-6,90),'01',font=MX(330),fill=(232,218,206))
etiqueta(d,'01  ·  ORIGEM',VINHO)
d.text((M,430),'Amor',font=SBI(170),fill=VINHO)
d.text((M,590),'condicional.',font=SBI(150),fill=VINHO)
y=bloco(d,M,800,'Quando o carinho só vem se a criança agrada,',MX(50),TINTA,W-2*M,1.2)
d.line((M,y+40,M,y+230),fill=OURO,width=4)
y2=bloco(d,M+40,y+40,'a autoestima passa a depender da aprovação dos outros.',SMI(56),TINTA,W-2*M-40,1.12)
fonte(d,M+40,y2+16,'HAINES & SCHUTTE, 2022  ·  META-ANÁLISE',VINHO)
rodape(d,2,True); im.save(out+'02.jpg',quality=95)

# 3 contraste cuidado x controle
im=escuro(); pap=papel().crop((0,0,W//2,H)); im.paste(pap,(0,0)); d=ImageDraw.Draw(im)
etiqueta(d,'02  ·  CONTROLE',VINHO)
cx1,cx2=W//4,3*W//4
d.text((cx1,380),'CUIDADO',font=BEB(124),fill=VINHO,anchor='mm')
d.text((cx2,380),'CULPA',font=BEB(124),fill=OFF,anchor='mm')
estrela(d,cx1,470,9,VINHO); estrela(d,cx2,470,9,OURO)
L=['orienta sem ameaçar','acolhe o erro','respeita o não']
R=['usa a culpa','retira o carinho','cobra obediência']
for i,(a,b) in enumerate(zip(L,R)):
    y=560+i*130
    estrela(d,70,y+22,8,OURO); bloco(d,94,y,a,SB(42),TINTA,W//2-130)
    estrela(d,W//2+56,y+22,8,OURO); bloco(d,W//2+80,y,b,SB(42),OFF,W//2-130)
d.ellipse((W//2-44,700,W//2+44,788),fill=PRETO,outline=OURO,width=2); estrela(d,W//2,744,24,OURO)
d.rectangle((0,990,W,H),fill=PRETO); d.line((M,990,W-M,990),fill=OURO,width=1)
d.text((W//2,1050),'Controle pela culpa está associado a',font=SBI(50),fill=OURO,anchor='mm')
d.text((W//2,1108),'ciúme e controle no namoro, anos depois.',font=SBI(50),fill=OURO,anchor='mm')
d.text((W//2,1170),'CHOE ET AL., 2020  ·  ESTUDO LONGITUDINAL',font=MB(20),fill=CINZA,anchor='mm')
rodape(d,3,False); im.save(out+'03.jpg',quality=95)

# 4 temperamento (tipográfico escuro)
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'03  ·  TEMPERAMENTO',OURO)
d.line((M+20,360,M+20,1040),fill=OURO,width=3)
y=bloco(d,M+70,360,'Parte vem do temperamento.',SB(116),OURO,W-2*M-70,1.02)
d.text((M+70,y+50),'ESTUDOS COM GÊMEOS',font=MX(30),fill=OFF)
y=bloco(d,M+70,y+100,'Cerca de um terço da forma como nos vinculamos está ligada ao que herdamos. O resto vem da história de cada um.',SM(50),OFF,W-2*M-70,1.15)
d.text((M+70,y+24),'DUGAN ET AL., 2025  ·  1.377 GÊMEOS',font=MB(22),fill=CINZA)
rodape(d,4,False); im.save(out+'04.jpg',quality=95)

# 5 aprende olhando (passo a passo)
im=papel(); d=ImageDraw.Draw(im)
etiqueta(d,'04  ·  APRENDIZADO',VINHO)
d.text((M,190),'A CRIANÇA',font=BEB(140),fill=TINTA)
d.text((M,330),'APRENDE OLHANDO.',font=BEB(140),fill=TINTA)
d.text((M,490),'E tende a repetir o que viu:',font=SBI(64),fill=VINHO)
y=640
for i,t in enumerate(['Quem pede permissão?','Quem decide?','Quem se cala?'],1):
    d.rounded_rectangle((M+30,y,W-M,y+108),54,outline=(120,105,95),width=2)
    d.ellipse((M,y+4,M+100,y+104),fill=VINHO); d.text((M+50,y+54),str(i),font=MB(44),fill=OFF,anchor='mm')
    d.text((M+130,y+54),t,font=SB(52),fill=TINTA,anchor='lm'); y+=138
fonte(d,M,y+30,'BANDURA  ·  TEORIA DA APRENDIZAGEM SOCIAL, 1977',VINHO)
rodape(d,5,True); im.save(out+'05.jpg',quality=95)

# 6 o ciclo (avó, mãe, filha)
im=papel(); d=ImageDraw.Draw(im)
d.text((M-6,90),'05',font=MX(330),fill=(232,218,206))
etiqueta(d,'05  ·  GERAÇÕES',VINHO)
d.text((M,430),'O ciclo',font=SBI(170),fill=VINHO)
d.text((M,590),'passa adiante.',font=SBI(130),fill=VINHO)
xs=[W//2-300,W//2,W//2+300]; yc=880
for i,(x,t) in enumerate(zip(xs,['AVÓ','MÃE','FILHA'])):
    d.ellipse((x-80,yc-80,x+80,yc+80),outline=VINHO if i<2 else OURO,width=3)
    d.text((x,yc),t,font=BEB(54),fill=TINTA,anchor='mm')
    if i<2:
        d.line((x+95,yc,x+205,yc),fill=OURO,width=3); d.polygon([(x+205,yc-10),(x+222,yc),(x+205,yc+10)],fill=OURO)
y=bloco(d,M,1010,'O padrão de controle tende a se repetir entre gerações.',SMI(50),TINTA,W-2*M,1.12)
fonte(d,M,y+12,'OTTERPOHL ET AL., 2019',VINHO)
rodape(d,6,True); im.save(out+'06.jpg',quality=95)

# 7 escravidão emocional (citação escura)
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'06  ·  CULPA',OURO)
d.text((W//2,320),'“',font=SB(260),fill=OURO,anchor='mm')
y=bloco(d,M,430,'Marshall Rosenberg chamou de',SM(60),CINZA,W-2*M)
y=bloco(d,M,y+10,'escravidão emocional:',SBI(104),OURO,W-2*M,1.05)
y=bloco(d,M,y+30,'sentir-se responsável pelo que o outro sente.',SB(80),OFF,W-2*M,1.08)
d.line((M,y+50,M+110,y+50),fill=OURO,width=3)
y=bloco(d,M,y+80,'Por isso desagradar parece tão perigoso.',SM(48),CINZA,W-2*M)
d.text((M,y+16),'COMUNICAÇÃO NÃO VIOLENTA',font=MB(22),fill=CINZA)
rodape(d,7,False); im.save(out+'07.jpg',quality=95)

# 8 a boa notícia
im=papel(); d=ImageDraw.Draw(im)
etiqueta(d,'07  ·  ESPERANÇA',VINHO)
espac(d,(M,200),'A BOA NOTÍCIA',MB(28),VINHO,6)
d.text((M,270),'A infância',font=SB(140),fill=TINTA)
d.text((M,410),'explica.',font=SB(140),fill=TINTA)
d.text((M,570),'Mas não decide.',font=SBI(130),fill=VINHO)
d.line((M,760,M,1000),fill=OURO,width=4)
y=bloco(d,M+40,760,'Experiências da vida adulta podem mudar o jeito de se vincular, de forma duradoura.',SMI(54),TINTA,W-2*M-40,1.12)
fonte(d,M+40,y+16,'FRALEY ET AL., 2021  ·  ESTUDO LONGITUDINAL',VINHO)
rodape(d,8,True); im.save(out+'08.jpg',quality=95)

# 9 fecho
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'08  ·  ESCOLHA',OURO)
espelho(d,W-M-90,330,150,300,OURO,2)
y=bloco(d,M,300,'Parte vem do temperamento.',SM(60),CINZA,W-2*M-220)
y=bloco(d,M,y+10,'Parte vem da história.',SM(60),CINZA,W-2*M-220)
y=bloco(d,M,y+60,'Nenhuma das duas',SB(104),OFF,W-2*M,1.05)
d.text((M,y),'decide sozinha.',font=SBI(116),fill=OURO); y+=180
d.line((M,y,M+110,y),fill=OURO,width=3)
y=bloco(d,M,y+40,'Qual desses você reconheceu na sua história?',SM(46),OFF,W-2*M)
d.rounded_rectangle((M,y+40,M+820,y+130),45,outline=OURO,width=2)
d.text((M+410,y+85),'Manda para quem precisa entender',font=MB(31),fill=OFF,anchor='mm')
rodape(d,9,False); im.save(out+'09.jpg',quality=95)

ims=[Image.open(out+f'0{i}.jpg').resize((360,450)) for i in range(1,10)]
sh=Image.new('RGB',(360*5+60,450*2+30),(50,50,50))
for i,m in enumerate(ims): sh.paste(m,(10+(i%5)*370,10+(i//5)*460))
sh.save(out+'folha.jpg',quality=88)
print('ok',out)
