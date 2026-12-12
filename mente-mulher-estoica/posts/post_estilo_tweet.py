"""Post estilo tweet (aprendizado 060). Uso: python3 post_estilo_tweet.py foto.jpg pasta_saida"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
F='/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos/fontes/Montserrat.ttf'
def M(s,v): f=ImageFont.truetype(F,s); f.set_variation_by_name(v); return f
import sys
FOTO=sys.argv[1]  # foto pessoal: so por argumento
W,H=1080,1920; X=64
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
gancho=['Estoicismo não é frieza.','É escolher, todos os dias:']
lista=['Pausa antes de reagir.','Limites sem culpa.','Coerência.','Humildade para rever.','Gratidão.','Responsabilidade pelo que faz.']
fg=M(54,'Bold'); fl=M(58,'Bold'); lh_g=72; lh_l=80
total=170+40+len(gancho)*lh_g+60+len(lista)*lh_l
y=(H-total)//2
av=ImageOps.fit(Image.open(FOTO),(170,170),centering=(0.55,0.28))
mask=Image.new('L',(170,170),0); ImageDraw.Draw(mask).ellipse((0,0,169,169),fill=255)
im.paste(av,(X,y),mask)
d.text((X+200,y+85),'mente_mulher_estoica',font=M(46,'Bold'),fill=(15,20,25),anchor='lm')
w=d.textlength('mente_mulher_estoica',font=M(46,'Bold'))
d.text((X+215+w,y+85),'agora',font=M(42,'Regular'),fill=(140,148,156),anchor='lm')
y+=170+40
for t in gancho: d.text((X,y),t,font=fg,fill=(15,20,25)); y+=lh_g
y+=60
for t in lista: d.text((X,y),t,font=fl,fill=(15,20,25)); y+=lh_l
out=sys.argv[2].rstrip('/')+'/'
im.save(out+'estoicismo_nao_e_frieza_9x16.png')
