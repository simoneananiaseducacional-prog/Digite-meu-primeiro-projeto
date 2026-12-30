"""Carrossel de 10 telas: mesma foto P&B da Simone, texto no topo (formato inspirado em @karlavieiral, 25/12/2026).
Uso: python3 carrossel_foto_topo.py foto.jpg centro_vertical (a foto fica fora do repositório)."""
import sys, textwrap
sys.path.insert(0,'/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos'); import estilo
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
F=estilo.FONTES; W,H=1080,1350; OURO=estilo.DOURADO; OFF=(242,235,221)
foto=sys.argv[1]; cy=float(sys.argv[2])
T=["O que o estoicismo me ensinou sobre amadurecer emocionalmente.",
"Você entende que compreender as feridas de alguém não significa aceitar que essa pessoa te fira.",
"Nem toda relação termina em briga. Algumas só deixam de fazer sentido quando você reconhece o que precisa.",
"Os dias ruins continuam vindo. A diferença é que você não toma decisões definitivas com base em emoções que vão passar.",
"Você aprende a admirar alguém sem colocar num pedestal. Pessoas interessantes também têm falhas, limites e contradições.",
"Você para de carregar a responsabilidade emocional de quem não se responsabiliza pelas próprias atitudes.",
"Você consegue admitir que errou, sem sentir que isso te diminui.",
"Você passa a valorizar boas conversas, relações recíprocas e a paz de não precisar provar nada a ninguém.",
"Você deixa de levar tudo para o lado pessoal. Muitas vezes, a atitude do outro fala mais da história dele do que de você.",
"E, curiosamente, quanto mais você se conhece, menos precisa ser compreendido por todo mundo."]
src=Image.open(foto).convert('RGB'); DES=430
ph=ImageOps.fit(src,(W,H-DES+60),centering=(0.5,cy))
base=Image.new('RGB',(W,H),(12,12,12)); base.paste(ph,(0,DES-60))
base=ImageEnhance.Contrast(ImageOps.grayscale(base)).enhance(1.12).convert('RGB')
g=Image.new('L',(1,H))
for y in range(H):
    a=255 if y<DES-60 else (int(255*(1-(y-DES+60)/260)) if y<DES+200 else 0)
    if y>1150: a=max(a,int(235*(y-1150)/200))
    g.putpixel((0,y),a)
base=Image.composite(Image.new('RGB',(W,H),(12,12,12)),base,g.resize((W,H)))
sig=ImageFont.truetype(str(F/'Montserrat.ttf'),20)
for k,t in enumerate(T,1):
    im=base.copy(); d=ImageDraw.Draw(im)
    capa=k==1; fin=k==10
    size=72 if capa else 52
    f=ImageFont.truetype(str(F/('PlayfairDisplay-Italic.ttf' if fin else 'PlayfairDisplay.ttf')),size)
    larg=24 if capa else 32
    ls=textwrap.wrap(t,larg)
    while max(d.textlength(l,font=f) for l in ls)>W-140: larg-=1; ls=textwrap.wrap(t,larg)
    lh=int(size*1.32); y=90 if not capa else 110
    if capa:
        d.line([(W//2-60,y-30),(W//2+60,y-30)],fill=OURO,width=3)
    for i,l in enumerate(ls):
        cor=OURO if (fin or (capa and i==len(ls)-1)) else OFF
        d.text((W//2,y),l,font=f,fill=cor,anchor='ma'); y+=lh
    cx=60
    for ch in 'MENTE MULHER ESTOICA': d.text((cx,1285),ch,font=sig,fill=OFF); cx+=d.textlength(ch,font=sig)+4
    n=f'{k:02d} / 10'; d.text((W-60-d.textlength(n,font=sig),1285),n,font=sig,fill=OURO)
    if capa: d.text((W-60,1250),'arraste →',font=ImageFont.truetype(str(F/'PlayfairDisplay-Italic.ttf'),30),fill=OFF,anchor='rs')
    im.save(f'{k:02d}.jpg',quality=93)
print(ls)
