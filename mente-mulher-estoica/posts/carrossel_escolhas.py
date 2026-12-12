"""Carrossel As escolhas de uma mulher estoica (12/12/2026), padrao da marca validada.
Uso: python3 carrossel_escolhas.py foto.jpg pasta_saida
"""
import random
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter
F='/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos/fontes/'
import sys
FOTO=sys.argv[1]  # foto pessoal: so por argumento, nunca no repositorio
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
    d.line((x0,y+14,x0+(x1-x0)*k/7,y+14),fill=OURO,width=3)
    d.text((W-M,y),f'{k:02d} / 07',font=MS(22),fill=cor,anchor='ra')

out=sys.argv[2].rstrip('/')+'/'
import os; os.makedirs(out,exist_ok=True)

# 1 capa
im=foto(W,H,(0.5,0.0))
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y),int(255*min(1,max(0,(y-H*0.38)/(H*0.36)))**1.2))
im=Image.composite(Image.new('RGB',(W,H),PRETO),im,g.resize((W,H)))
top=Image.new('L',(1,H))
for y in range(H): top.putpixel((0,y),int(235*max(0,1-y/330)))
im=Image.composite(Image.new('RGB',(W,H),PRETO),im,top.resize((W,H)))
d=ImageDraw.Draw(im)
etiqueta(d,'ESTOICISMO NA PRÁTICA',OURO)
d.text((M,H-560),'As escolhas',font=SB(118),fill=OFF)
d.text((M,H-445),'de uma',font=SB(118),fill=OFF)
d.text((M,H-325),'mulher estoica',font=SBI(138),fill=OURO)
d.line((M,H-150,M+120,H-150),fill=OURO,width=3)
d.text((M,H-125),'Antes de reagir, ela escolhe.',font=MS(30),fill=OFF)
d.text((W-M,H-125),'arraste  ›',font=MB(26),fill=OURO,anchor='ra')
im.save(out+'01.jpg',quality=95)

# 2 numero grande (Firmeza)
im=papel(); d=ImageDraw.Draw(im)
d.text((M-14,60),'01',font=SB(400),fill=(226,208,200))
etiqueta(d,'01  ·  EMOÇÃO',VINHO,y=96)
d.text((M,440),'Ela sente.',font=SBI(170),fill=VINHO)
y=bloco(d,M,650,'Mas não deixa a emoção decidir por ela.',MX(64),TINTA,W-2*M,1.2)
d.line((M,y+60,M,y+300),fill=OURO,width=4)
y2=bloco(d,M+40,y+60,'O primeiro impulso não é escolha. Segui-lo, sim.',SMI(62),TINTA,W-2*M-40,1.12)
d.text((M+40,y2+16),'SÊNECA  ·  SOBRE A IRA, 2.3',font=MB(22),fill=VINHO)
rodape(d,2,True); im.save(out+'02.jpg',quality=95)

# 3 contraste (Imagem x Coerencia)
im=escuro(); d=ImageDraw.Draw(im)
pap=papel().crop((0,0,W//2,H)); im.paste(pap,(0,0)); d=ImageDraw.Draw(im)
etiqueta(d,'02  ·  LIMITE',VINHO)
cx1,cx2=W//4,3*W//4
d.text((cx1,380),'PACIÊNCIA',font=BEB(118),fill=VINHO,anchor='mm')
d.text((cx2,380),'DESRESPEITO',font=BEB(118),fill=OFF,anchor='mm')
estrela(d,cx1,470,9,VINHO); estrela(d,cx2,470,9,OURO)
L=['escolhe a hora de falar','protege a própria calma','mantém o limite']
R=['cala para evitar conflito','engole o que machuca','aceita tudo e se perde']
for i,(a,b) in enumerate(zip(L,R)):
    y=560+i*130
    estrela(d,70,y+22,8,OURO); bloco(d,94,y,a,SB(42),TINTA,W//2-130)
    estrela(d,W//2+56,y+22,8,OURO); bloco(d,W//2+80,y,b,SB(42),OFF,W//2-130)
d.ellipse((W//2-44,700,W//2+44,788),fill=PRETO,outline=OURO,width=2); estrela(d,W//2,744,24,OURO)
d.rectangle((0,1000,W,H),fill=PRETO); d.line((M,1000,W-M,1000),fill=OURO,width=1)
d.text((W//2,1078),'Paciência não é tolerar desrespeito.',font=SBI(66),fill=OURO,anchor='mm')
rodape(d,3,False); im.save(out+'03.jpg',quality=95)

# 4 dialogo (Simone/Seneca) com foto embaixo
im=papel(); d=ImageDraw.Draw(im)
etiqueta(d,'03  ·  HUMILDADE',VINHO)
espac(d,(M,200),'ELA',MB(26),VINHO,6)
y=bloco(d,M,245,'Prefere rever uma certeza a continuar no erro.',SB(76),TINTA,W-2*M,1.1)
espac(d,(M,y+40),'MARCO AURÉLIO',MB(26),OURO,6)
y=bloco(d,M,y+85,'“Se alguém me mostrar que estou errado, mudarei com alegria.”',SMI(56),TINTA,W-2*M,1.1)
d.text((M,y+8),'MEDITAÇÕES, 6.21',font=MB(20),fill=(110,100,90))
ft=y+70; p=foto(W,H-ft-130,(0.5,0.32)); im.paste(p,(0,ft)); d=ImageDraw.Draw(im)
d.rectangle((0,H-130,W,H),fill=PRETO); rodape(d,4,False); im.save(out+'04.jpg',quality=95)

# 5 tipografico escuro
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'04  ·  VALORES',OURO)
d.line((M+20,380,M+20,1020),fill=OURO,width=3)
y=bloco(d,M+70,380,'Ela não troca seus valores para ser aceita.',SB(116),OURO,W-2*M-70,1.02)
d.text((M+70,y+50),'QUEM VIVE PARA AGRADAR',font=MX(30),fill=OFF)
y=bloco(d,M+70,y+100,'perde o próprio caminho.',SM(54),OFF,W-2*M-70)
d.text((M+70,y+20),'EPICTETO  ·  MANUAL, 23',font=MB(22),fill=CINZA)
rodape(d,5,False); im.save(out+'05.jpg',quality=95)

# 6 passo a passo (Antes de mostrar)
im=papel(); d=ImageDraw.Draw(im)
etiqueta(d,'05  ·  RESPONSABILIDADE',VINHO)
d.text((M,190),'ELA NÃO',font=BEB(150),fill=TINTA)
d.text((M,330),'CONTROLA TUDO.',font=BEB(150),fill=TINTA)
d.text((M,490),'Mas responde pelo que faz.',font=SBI(66),fill=VINHO)
y=640
for i,t in enumerate(['O que aconteceu?','O que depende de mim?','Qual é a minha parte?'],1):
    d.rounded_rectangle((M+30,y,W-M,y+108),54,outline=(120,105,95),width=2)
    d.ellipse((M,y+4,M+100,y+104),fill=VINHO); d.text((M+50,y+54),str(i),font=SB(60),fill=OFF,anchor='mm')
    d.text((M+130,y+54),t,font=SB(50),fill=TINTA,anchor='lm'); y+=138
d.text((M,y+16),'Pergunte antes de agir.',font=SMI(44),fill=TINTA)
d.text((M,y+76),'EPICTETO  ·  MANUAL, 1',font=MB(20),fill=VINHO)
rodape(d,6,True); im.save(out+'06.jpg',quality=95)

# 7 fecho
im=escuro(); d=ImageDraw.Draw(im)
etiqueta(d,'06  ·  ESCOLHA',OURO)
d.text((W//2,300),'“',font=SB(260),fill=OURO,anchor='mm')
y=bloco(d,M,420,'Toda escolha tem consequência.',SM(64),CINZA,W-2*M)
y=bloco(d,M,y+30,'E a primeira é escolher',SB(96),OFF,W-2*M,1.05)
d.text((M,y),'quem você quer ser.',font=SBI(112),fill=OURO); y+=170
d.line((M,y,M+110,y),fill=OURO,width=3)
d.rounded_rectangle((M,y+50,M+760,y+140),45,outline=OURO,width=2)
d.text((M+380,y+95),'Salve para quando precisar lembrar',font=MB(31),fill=OFF,anchor='mm')
rodape(d,7,False); im.save(out+'07.jpg',quality=95)

ims=[Image.open(out+f'0{i}.jpg').resize((432,540)) for i in range(1,8)]
sh=Image.new('RGB',(432*4+50,540*2+30),(50,50,50))
for i,m in enumerate(ims): sh.paste(m,(10+(i%4)*442,10+(i//4)*550))
sh.save(out+'folha.jpg',quality=88)
