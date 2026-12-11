"""Nova abertura e capa para o reel Beth & Rip (Yellowstone).
O original começava preto (fade de 0,75 s) e sem gancho. Aqui os primeiros 3,5 s viram:
foto do abraço já visível no quadro zero, com zoom lento, e gancho em "você".
O resto do vídeo segue igual (mesmo áudio), só ampliado para 1080x1920.
Uso: python3 beth_rip_abertura.py original.mp4 saida.mp4 capa.png
"""
import sys, subprocess, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS, CORTE = 1080, 1920, 30, 3.5
FT = Path(__file__).with_name('fontes')
def ebg(nome, t): return ImageFont.truetype(str(FT / f'EBGaramond-{nome}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
orig, saida, capa = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
DOURADO = estilo.DOURADO

# foto do abraço, tirada do próprio vídeo (região da foto, sem a marca do Instagram)
b = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', '16', '-i', str(orig), '-frames:v', '1',
                             '-f', 'image2pipe', '-vcodec', 'png', '-'])
import io
quadro16 = Image.open(io.BytesIO(b)).convert('RGB')
foto = quadro16.crop((44, 120, 676, 700))
FW = 1000; FH = int(foto.height * FW / foto.width)
foto = foto.resize((FW, FH), Image.LANCZOS)
FY = 300

def quadro(t):
    im = Image.new('RGB', (W, H), (10, 10, 10))
    k = 1.0 + 0.06 * (t / CORTE)
    w, h = FW / k, FH / k
    f = foto.crop(((FW - w) / 2, (FH - h) / 2, (FW + w) / 2, (FH + h) / 2)).resize((FW, FH), Image.BICUBIC)
    im.paste(f, ((W - FW) // 2, FY))
    d = ImageDraw.Draw(im)
    d.text((W / 2, 200), 'Beth & Rip  ·  Yellowstone', font=ebg('Italic', 46), fill=(200, 195, 185), anchor='mm')
    y = FY + FH + 150
    d.text((W / 2, y), 'Você já amou alguém', font=ebg('Regular', 84), fill=(245, 240, 230), anchor='mm')
    d.text((W / 2, y + 105), 'que também carregava', font=ebg('Regular', 84), fill=(245, 240, 230), anchor='mm')
    d.text((W / 2, y + 215), 'feridas?', font=ebg('Italic', 98), fill=DOURADO, anchor='mm')
    estilo.texto_espacado(d, (W / 2, 1790), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(26, 500), (170, 165, 158), 6)
    fade = cl((CORTE - t) / 0.4)                       # emenda no preto do original
    return np.asarray(im, np.float32) * fade

quadro(1.5).astype(np.uint8)
Image.fromarray(quadro(1.5).astype(np.uint8)).save(capa)

ab = saida.with_name('abertura_tmp.mp4')
ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                       '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', str(ab)],
                      stdin=subprocess.PIPE)
for i in range(int(CORTE * FPS)):
    ff.stdin.write(np.clip(quadro(i / FPS), 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(ab), '-i', str(orig), '-filter_complex',
                f'[1:v]trim=start={CORTE},setpts=PTS-STARTPTS,fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1[r];'
                f'[0:v]setsar=1[a];[a][r]concat=n=2:v=1:a=0,format=yuv420p[v]',
                '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-c:a', 'aac', '-b:a', '192k',
                str(saida)], check=True)
ab.unlink()
print('ok', saida)
