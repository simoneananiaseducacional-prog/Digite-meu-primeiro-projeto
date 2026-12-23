"""Reel "Tem gente que eu queria por perto todo dia" sobre o vídeo limpo de estrada da Simone
(vídeo inteiro, até 29 s). Texto no alto, escurecido para leitura.
O vídeo base já tem um texto antigo no meio; uma faixa desfocada e escura cobre essa área
e recebe o texto novo. Uso: python3 gente_por_perto.py entrada.mov saida.mp4 [t1,t2]"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path
import estilo, midia

W, H, FPS = 1080, 1920, 30
FON = Path(__file__).parent / 'fontes'
SER = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Medium.ttf'), s)
ITA = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Italic.ttf'), s)
B, G = (245, 241, 233), estilo.DOURADO

entrada, saida = sys.argv[1], Path(sys.argv[2])
cap = cv2.VideoCapture(entrada)
fps_in = cap.get(cv2.CAP_PROP_FPS) or 30
T = min(cap.get(cv2.CAP_PROP_FRAME_COUNT) / fps_in, 29.0)   # o vídeo todo, até 29 s
T2, T3, T4 = 0.22 * T, 0.44 * T, 0.70 * T
quadros = []
while len(quadros) < int(T * fps_in) + 2:
    ok, fr = cap.read()
    if not ok:
        break
    h, w = fr.shape[:2]
    esc = max(W / w, H / h)
    fr = cv2.resize(fr, (round(w * esc), round(h * esc)), interpolation=cv2.INTER_LANCZOS4)
    y0, x0 = (fr.shape[0] - H) // 2, (fr.shape[1] - W) // 2
    quadros.append(fr[y0:y0 + H, x0:x0 + W])



# escurece o alto da tela para o texto (vídeos sem faixa preta)
_y = np.arange(H)
# alto escuro para a frase; rodapé escuro para o "me segue" (acima da área da legenda do Instagram)
TOPO = (1 - 0.82 * np.clip(1 - (_y - 720) / 300, 0, 1) - 0.6 * np.clip((_y - 1200) / 250, 0, 1))[:, None, None].clip(0.1, 1).astype(np.float32)


def ap(t, t0, d=0.6): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0


def txt(d, y, s, f, cor, a):
    if a <= 0:
        return
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=cor + (int(255 * a),),
           stroke_width=2, stroke_fill=(0, 0, 0, int(160 * a)))


def quadro(k):
    t = k / FPS
    fr = quadros[min(int(t * fps_in), len(quadros) - 1)]
    rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB).astype(np.float32)
    rgb = rgb * TOPO
    img = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).convert('RGBA')
    camada = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    txt(d, 240, 'Tem gente que eu queria', SER(70), B, 1.0)
    txt(d, 325, 'por perto todo dia.', SER(70), B, 1.0)
    txt(d, 430, 'Não pra resolver nada.', SER(60), B, ap(t, T2))
    txt(d, 510, 'Só pra ficar em paz junto.', ITA(68), G, ap(t, T3))
    a4 = ap(t, T4)
    txt(d, 1420, 'Me segue para ter mais paz nas suas relações.', ITA(40), (215, 205, 190), a4)
    if a4 > 0:
        estilo.texto_espacado(d, (W / 2, 1500), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(22, 600),
                              G + (int(230 * a4),), 6)
    img = Image.alpha_composite(img, camada)
    return np.asarray(img.convert('RGB'), np.float32) * (1 - ap(t, T - 0.4, 0.4))


if len(sys.argv) > 3:
    for s in sys.argv[3].split(','):
        Image.fromarray(np.clip(quadro(int(float(s) * FPS)), 0, 255).astype(np.uint8)).save(saida.with_name(f'{saida.stem}_{s}.png'))
    print('ok')
    sys.exit()

g = midia.gravador(str(saida), estatico=False)
for k in range(int(T * FPS)):
    g.stdin.write(np.clip(quadro(k), 0, 255).astype(np.uint8).tobytes())
g.stdin.close(); g.wait()
print('ok')
