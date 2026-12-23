"""Trilha do reel do Sêneca no restaurante.
Parte 1 (choque): som dramático sintetizado aqui, sem direitos autorais: impacto no quadro zero,
duas batidas curtas ("Uma mesa", "Quatro celulares") e uma longa e grave em "Nenhuma conversa",
com o som do vídeo 1 baixinho por baixo.
Parte 2 (mão na testa): só o som natural do vídeo 2 (restaurante e a bufada).
Uso: python3 seneca_som.py video_mudo.mp4 v1.mov v2.mov saida.mp4
Tempos iguais aos de seneca_restaurante_video.py (CONGELA = 1.2 s).
"""
import sys, subprocess, tempfile, numpy as np, wave
from pathlib import Path
SR = 44100
mudo, v1, v2, saida = map(Path, sys.argv[1:5])

def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', str(p)]))
def audio(p):
    b = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(SR),
                                 '-f', 's16le', '-'])
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768

D1 = dur(v1); T2 = round(D1 * 30) / 30 + 1.2; T = dur(mudo)
N = int(T * SR); t = np.arange(N) / SR
trilha = np.zeros(N, np.float32)

def env(t0, ataque, queda, ate=None):
    x = t - t0
    e = np.where(x < 0, 0, np.where(x < ataque, x / ataque, np.exp(-(x - ataque) / queda)))
    if ate: e *= np.clip((ate - t) / 0.25, 0, 1)
    return e

def saw(f):
    return 2 * ((t * f) % 1) - 1

def stab(t0, raiz, queda, ganho, ate=None):
    """Acorde de metais graves (raiz, quinta, oitava) com leve desafinação."""
    s = sum(saw(raiz * m * d) for m in (1, 1.5, 2) for d in (0.997, 1.003)) / 6
    return ganho * s * env(t0, 0.012, queda, ate)

def boom(t0, ganho):
    x = np.clip(t - t0, 0, None)
    f = 38 + 70 * np.exp(-x / 0.12)
    fase = 2 * np.pi * np.cumsum(f) / SR
    ruido = np.random.default_rng(1).standard_normal(N) * np.exp(-x / 0.05)
    return ganho * (np.sin(fase) * np.exp(-x / 0.9) + 0.25 * ruido) * (t >= t0)

RE = 73.42; SIb = 58.27
trilha += boom(0.0, 0.9)
trilha += stab(0.0, RE, 0.35, 0.55)
trilha += stab(0.9, RE, 0.30, 0.55)
trilha += stab(1.8, RE, 0.30, 0.55)
trilha += boom(2.9, 0.8)
trilha += stab(2.9, SIb, 2.2, 0.7, ate=T2)
trem = 0.5 + 0.5 * np.sin(2 * np.pi * 9 * t)          # cordas em trêmulo até a troca
trilha += 0.18 * saw(SIb * 2) * trem * np.clip((t - 3.2) / 0.6, 0, 1) * np.clip((T2 - t) / 0.3, 0, 1)

a1, a2 = audio(v1), audio(v2)
fundo = np.zeros(N, np.float32)
n1 = min(len(a1), N); fundo[:n1] += 0.25 * a1[:n1]
i2 = int(T2 * SR); n2 = min(len(a2), N - i2)
entra = np.clip(np.arange(n2) / (0.15 * SR), 0, 1)
fundo[i2:i2 + n2] += 1.0 * a2[:n2] * entra

with tempfile.TemporaryDirectory() as tmp:
    def grava(nome, x):
        p = Path(tmp) / nome
        with wave.open(str(p), 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
        return p
    pt, pf = grava('trilha.wav', trilha * 1.4), grava('fundo.wav', fundo)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(mudo), '-i', str(pt), '-i', str(pf),
                    '-filter_complex',
                    '[1:a]lowpass=f=1800,aecho=0.8:0.6:60|120:0.25|0.15[tr];'
                    f'[tr][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.9,'
                    f'afade=t=out:st={T - 0.4:.2f}:d=0.4[a]',
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-shortest', str(saida)], check=True)
print('ok', saida)
