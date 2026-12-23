"""POV com vídeo horizontal de terceiro no meio da tela vertical (9:16), frase em cima na faixa preta, crédito embaixo.
A marca d'água de quem gravou é mantida. Áudio original.
Uso: python3 pov_horizontal.py video.mov saida.mp4 "frase" "@credito"
"""
import sys, subprocess
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from PIL import Image, ImageDraw
from pathlib import Path

W, H = 1080, 1920
video, saida, frase, credito = sys.argv[1], Path(sys.argv[2]), sys.argv[3], sys.argv[4]
w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                '-of', 'csv=p=0', video], capture_output=True, text=True).stdout.strip().split(','))
vh = int(W * h / w) // 2 * 2; Y = (H - vh) // 2 - 60
fundo = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(fundo)
f = estilo.sem_serifa(54, 500); linhas = estilo.quebrar_linhas(frase, f, W - 160)
yt = Y - 60 - (len(linhas) - 1) * 70
for l in linhas:
    d.text((W / 2, yt), l, font=f, fill=(245, 245, 245), anchor='ms'); yt += 70
d.text((W / 2, Y + vh + 60), f'vídeo: {credito}', font=estilo.sem_serifa(28, 400), fill=(150, 150, 150), anchor='ms')
d.text((W / 2, Y + vh + 104), '@mente_mulher_estoica', font=estilo.sem_serifa(28, 400), fill=estilo.DOURADO, anchor='ms')
tmp = saida.with_suffix('.fundo.png'); fundo.save(tmp)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-loop', '1', '-i', str(tmp), '-i', video,
                '-filter_complex', f'[1:v]scale={W}:{vh},fps=30[v];[0:v][v]overlay=0:{Y}:shortest=1,format=yuv420p[o]',
                '-map', '[o]', '-map', '1:a?', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k',
                '-movflags', '+faststart', str(saida)], check=True)
tmp.unlink(); print('ok', saida)
