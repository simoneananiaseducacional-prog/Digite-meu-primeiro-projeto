"""Carrossel de 10 telas: mesma foto P&B da Simone, texto no topo (formato inspirado em @karlavieiral, 25/12/2026).
Uso: python3 carrossel_foto_topo.py foto.jpg centro_vertical (a foto fica fora do repositório)."""
import sys, textwrap
sys.path.insert(0,'/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos'); import estilo
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
F=estilo.FONTES; W,H=1080,1350; OURO=estilo.DOURADO; OFF=(242,235,221)
foto=sys.argv[1]; cy=float(sys.argv[2])
T=["O que ninguém te conta sobre amadurecer emocionalmente.",
"Você começa a perceber que compreender as feridas de alguém não significa aceitar ser ferido por essa pessoa.",
"Nem toda relação precisa terminar em conflito. Algumas simplesmente deixam de fazer sentido quando você reconhece suas necessidades.",
"Você continua tendo dias ruins. A diferença é que deixa de tomar decisões definitivas com base em emoções passageiras.",
"Você aprende a admirar alguém sem idealizá-lo. Pessoas interessantes também têm falhas, limitações e contradições.",
"Deixa de assumir a responsabilidade emocional por pessoas que não se responsabilizam pelas próprias atitudes.",
"Você desenvolve a capacidade de reconhecer que estava errado, sem sentir que isso diminui a sua inteligência.",
"Você começa a valorizar boas conversas, relações recíprocas e a tranquilidade de não precisar provar nada a ninguém.",
"Você deixa de interpretar tudo como pessoal. Muitas vezes, o comportamento do outro diz muito mais sobre a história dele do que sobre você.",
"E, curiosamente, quanto mais você se conhece, menos necessidade sente de ser compreendido por todo mundo."]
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
