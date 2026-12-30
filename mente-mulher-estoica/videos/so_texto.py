import subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont
F="/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos/fontes/"
W,H,FPS=1080,1920,30
frases=["Você se afastou de alguém e agora sente culpa?",
"Talvez você tenha passado tanto tempo tentando agradar,",
"que dizer \"não\" parece maldade.",
"Antes de deixar a culpa decidir, pergunta para você:",
"Houve desrespeito da minha parte?",
"Ou estou sentindo culpa por colocar um limite?",
"Você pode agir com respeito.",
"Mas não controla como o outro vai reagir ao seu \"não\".",
"Sentir culpa não quer dizer que você errou.",
"Gostar de alguém não te obriga a aceitar o que te faz mal."]
fnt=ImageFont.truetype(F+"EBGaramond-Medium.ttf",66)
fat=ImageFont.truetype(F+"Montserrat.ttf",26); fat.set_variation_by_axes([400]) if hasattr(fat,"set_variation_by_axes") else None
fb=ImageFont.truetype(F+"BebasNeue-Regular.ttf",50)
def quebra(t,mx=860):
    ls,cur=[], ""
    for w in t.upper().split():
        tt=(cur+" "+w).strip()
        if fnt.getlength(tt)<=mx: cur=tt
        else: ls.append(cur); cur=w
    ls.append(cur); return ls
dur=[1.8+0.04*len(f) for f in frases]; FIM=2.6
FADE=0.25
total=sum(dur)+FIM
print("total",round(total,2))
def grad_icon(size):
    g=Image.new("RGB",(size,size)); px=g.load()
    cs=[(254,218,117),(250,126,30),(214,41,118),(150,47,191),(79,91,213)]
    for y in range(size):
        for x in range(size):
            t=min(1,max(0,(x*0.4+(size-y)*0.6)/size)); t=1-t
            k=t*(len(cs)-1); i=min(int(k),len(cs)-2); f=k-i
            px[x,y]=tuple(int(cs[i][j]*(1-f)+cs[i+1][j]*f) for j in range(3))
    m=Image.new("L",(size,size)); d=ImageDraw.Draw(m); s=size; lw=int(s*0.085)
    d.rounded_rectangle((lw//2,lw//2,s-lw//2,s-lw//2),radius=int(s*0.28),outline=255,width=lw)
    r=s*0.22; d.ellipse((s/2-r,s/2-r,s/2+r,s/2+r),outline=255,width=lw)
    rr=s*0.06; d.ellipse((s*0.75-rr,s*0.25-rr,s*0.75+rr,s*0.25+rr),fill=255)
    return g,m
ICG,ICM=grad_icon(170)
def base():
    im=Image.new("RGB",(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    a="@MENTE_MULHER_ESTOICA"; d.text(((W-fat.getlength(a))/2,1700),a,font=fat,fill=(90,90,90))
    return im
def quadro_frase(t,op):
    im=base(); lay=Image.new("L",(W,H)); d=ImageDraw.Draw(lay)
    ls=quebra(t); lh=84; y0=840-len(ls)*lh/2
    for k,l in enumerate(ls): d.text(((W-fnt.getlength(l))/2,y0+k*lh),l,font=fnt,fill=int(255*op))
    im.paste((245,240,230),(0,0),lay); return im
def quadro_fim(op,tt):
    im=Image.new("RGB",(W,H),(0,0,0))
    pulse=1+0.04*math.sin(tt*5)
    s=int(170*pulse); g=ICG.resize((s,s)); m=ICM.resize((s,s)).point(lambda v:int(v*op))
    im.paste(g,((W-s)//2,800-s//2),m)
    lay=Image.new("L",(W,H)); d=ImageDraw.Draw(lay); a="@MENTE_MULHER_ESTOICA"
    d.text(((W-fb.getlength(a))/2,920),a,font=fb,fill=int(255*op)); im.paste((255,255,255),(0,0),lay); return im
out=sys.argv[1]
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","17","-movflags","+faststart",out],stdin=subprocess.PIPE)
for i,(t,dd) in enumerate(zip(frases,dur)):
    n=int(round(dd*FPS))
    for f in range(n):
        s=f/FPS
        op=1.0 if (i==0 and s<dd-FADE) else min(1,s/FADE,(dd-s)/FADE)
        p.stdin.write(quadro_frase(t,max(0,op)).tobytes())
n=int(FIM*FPS)
for f in range(n):
    s=f/FPS; p.stdin.write(quadro_fim(min(1,s/0.3),s).tobytes())
p.stdin.close(); p.wait()
