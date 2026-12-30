"""Reel em três faixas (27/12/2026, ideia da Simone): gancho no topo, vídeo de outra pessoa no meio
(com marca d'água e crédito) e a foto da Simone embaixo, com palavras-chave em etiquetas douradas
aparecendo a cada 3 s. A assinatura @mente_mulher_estoica fica sob as palavras.
Uso: python3 reel_video_foto_palavras.py video.mp4 foto.png saida.mp4
As fotos e vídeos pessoais ficam fora do repositório (só caminhos por argumento).
Primeiro uso: música sobre relacionamento tóxico (vídeo @curtacomigomusic); pesquisa em
pesquisas/2026-12-27-relacionamento-toxico-por-que-nao-sai.md
"""
import sys, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
video, foto_p, saida = sys.argv[1:4]
F = Path(__file__).with_name('fontes')
def M(t, w=700):
    f = ImageFont.truetype(str(F / 'Montserrat.ttf'), t); f.set_variation_by_axes([w]); return f
W, H = 1080, 1920; OURO = (222, 196, 150); CREME = (240, 234, 224); FUNDO = (12, 12, 12)
GANCHO = ['Antes de julgar quem não sai', 'de um relacionamento tóxico,']
DESTAQUE = 'ouça e sinta essa música.'
CREDITO = 'vídeo: @curtacomigomusic (TikTok)'
PAL = ['gaslighting', 'dependência emocional', 'autoestima destruída', 'falta de liberdade financeira',
       'sem rede de apoio', 'isolamento', 'esperança de que vai mudar', 'ciclo: briga, perdão, promessa']
X = [40, 110, 55, 95, 35, 120, 60, 85]
tmp = Path(tempfile.mkdtemp())
base = Image.new('RGB', (W, H), FUNDO); d = ImageDraw.Draw(base); y = 270   # abaixo dos botões do Reels
for s in GANCHO:
    d.text((W / 2, y), s, font=M(52), fill=CREME, anchor='ms'); y += 68
f = M(56, 800); w = d.textlength(DESTAQUE, font=f)
d.rectangle((W / 2 - w / 2 - 22, y - 52, W / 2 + w / 2 + 22, y + 18), fill=OURO)
d.text((W / 2, y), DESTAQUE, font=f, fill=(15, 15, 15), anchor='ms')
d.text((W / 2, y + 62), CREDITO, font=M(26, 500), fill=(150, 145, 138), anchor='ms')
VY = y + 90; VH = 608; PY = VY + VH
foto = Image.open(foto_p).convert('RGB'); foto = foto.resize((W, round(foto.height * W / foto.width)))
base.paste(foto.crop((0, 250, W, 250 + H - PY)), (0, PY))
g = Image.new('L', (1, 90)); [g.putpixel((0, i), int(255 * (1 - i / 89))) for i in range(90)]
base.paste(FUNDO, (0, PY, W, PY + 90), g.resize((W, 90))); base.save(tmp / 'base.png')
for i, p in enumerate(PAL):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(im); f = M(34)
    yy = PY + 120 + i * 58; w = dd.textlength(p, font=f)
    dd.rectangle((X[i], yy - 36, X[i] + w + 28, yy + 12), fill=OURO + (235,))
    dd.text((X[i] + 14, yy), p, font=f, fill=(15, 15, 15), anchor='ls'); im.save(tmp / f'w{i}.png')
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(im); f = M(30, 600); t = '@mente_mulher_estoica'
yy = PY + 120 + len(PAL) * 58 + 20; w = dd.textlength(t, font=f)
dd.rounded_rectangle((40, yy - 34, 72 + w, yy + 12), radius=22, fill=(12, 12, 12, 210))
dd.text((56, yy), t, font=f, fill=CREME, anchor='ls'); im.save(tmp / 'ass.png')
dur = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video]).decode().strip()
cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', str(tmp / 'base.png'), '-i', video]
fc = f'[1:v]scale={W}:{VH},setsar=1,fps=30[v];[0:v][v]overlay=0:{VY}:shortest=1[b0]'
for i in range(len(PAL)):
    cmd += ['-loop', '1', '-i', str(tmp / f'w{i}.png')]; t0 = 3 + 3 * i
    fc += f";[{i+2}:v]format=rgba,fade=t=in:st={t0}:d=0.4:alpha=1[t{i}];[b{i}][t{i}]overlay=0:0:enable='gte(t,{t0})':shortest=1[b{i+1}]"
cmd += ['-loop', '1', '-i', str(tmp / 'ass.png')]
fc += f';[b{len(PAL)}][{len(PAL)+2}:v]overlay=0:0:shortest=1,format=yuv420p[o]'
subprocess.run(cmd + ['-filter_complex', fc, '-map', '[o]', '-map', '1:a', '-t', dur, '-c:v', 'libx264', '-crf', '20',
                      '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', saida], check=True)
print('ok', saida)
