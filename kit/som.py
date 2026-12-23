#!/usr/bin/env python3
"""Trilha do filme: música + som da cena + sons feitos em código. Sai em -14 LUFS.
Os dois geradores entregam o clipe com som (a risada, o disco do telefone, a chuva), cada um num volume. Aqui o som de cada
clipe é nivelado: "alvo" é o volume médio dele no filme, em dB. Clipe quase mudo, ou com "som": false no corte, usa o
ambiente feito em código, se a cena pedir um ("amb": "mar", "chuva", "tempestade" ou "vento").
uso: som.py amostra <pasta>   → um WAV de cada som em código, para conferir sem gastar nada"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from comum import SAIDA
SR = 48000


def le(arq, de, dur, vel=1.0):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(de), "-t", str(dur * vel), "-i", str(arq), "-vn"] + (["-af", f"atempo={vel}"] if vel != 1 else [])
                       + ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def rampas(x, e, s):
    e, s = min(int(e * SR), len(x)), min(int(s * SR), len(x))
    if e: x[:e] *= np.sin(np.linspace(0, np.pi / 2, e))[:, None]
    if s: x[-s:] *= np.cos(np.linspace(0, np.pi / 2, s))[:, None]
    return x


def poe(x, y, ini, g):
    a = int(ini * SR); b = min(len(x), a + len(y))
    if b > a: x[a:b] += y[:b - a] * g


# ---------- sons em código ----------
def ruido(dur, baixo, alto, semente, cor=0.0):
    """Ruído estéreo só entre duas frequências. cor > 0 dá mais peso ao grave."""
    n = int(dur * SR); r = np.random.default_rng(semente); f = np.fft.rfftfreq(n, 1 / SR); y = []
    g = 1 / (1 + (baixo / np.maximum(f, 1e-3)) ** 4) / (1 + (f / alto) ** 4) / np.maximum(f, 40) ** cor
    for _ in range(2): y.append(np.fft.irfft(np.fft.rfft(r.normal(0, 1, n)) * g, n))
    y = np.stack(y, 1).astype(np.float32); return y / (np.abs(y).max() + 1e-9)


def onda_lenta(dur, periodo, semente, fundo=.35):
    """Volume que sobe e desce devagar, sem repetir igual."""
    t = np.arange(int(dur * SR)) / SR; r = np.random.default_rng(semente).uniform(0, 6.28, 3)
    v = .5 + .5 * np.sin(2 * np.pi * t / periodo + r[0]) * .7 + .15 * np.sin(2 * np.pi * t / (periodo * .43) + r[1]); return (fundo + (1 - fundo) * np.clip(v, 0, 1)).astype(np.float32)[:, None]


def mar(d, s=1): return ruido(d, 90, 900, s, .5) * onda_lenta(d, 5.5, s, .25) * .8 + ruido(d, 1500, 6000, s + 1) * onda_lenta(d, 5.5, s, .05) ** 2 * .25
def vento(d, s=2): return ruido(d, 120, 520, s, .4) * onda_lenta(d, 4.2, s, .3)


def chuva(d, s=3):
    x = ruido(d, 900, 9000, s) * .55; r = np.random.default_rng(s); n = int(d * 90)
    for i, p, v in zip(r.integers(0, max(1, len(x) - 900), n), r.uniform(0, 1, n), r.uniform(.05, .4, n)):     # gotas perto do microfone
        g = np.exp(-np.arange(700) / 90) * np.sin(np.arange(700) * r.uniform(.12, .4)) * v; x[i:i + 700, 0] += g * (1 - p); x[i:i + 700, 1] += g * p
    return x * .8


def tempestade(d, s=4):
    x = chuva(d, s) * .7 + vento(d, s) * .8; n = int(min(d - .8, 3.2) * SR)
    if n > 0: x[int(.8 * SR):int(.8 * SR) + n] += ruido(n / SR, 28, 130, s + 5, .8)[:n] * np.exp(-np.arange(n) / SR / 1.1)[:, None] * np.minimum(1, np.arange(n) / (SR * .05))[:, None] * 1.3   # trovão
    return x


def tom(freq, dur, g=.5):
    t = np.arange(int(dur * SR)) / SR; y = np.sin(2 * np.pi * freq * t) * g + np.sin(4 * np.pi * freq * t) * g * .08; k = int(.012 * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k)
    return np.stack([y, y], 1).astype(np.float32)


def chamando(d, s=0):
    """O telefone chamando do outro lado, no padrão brasileiro: 425 Hz, 1 s tocando e 4 s de silêncio."""
    x = np.zeros((int(d * SR), 2), np.float32)
    for k in range(int(d // 5) + 1): poe(x, tom(425, 1.0), k * 5, 1)
    return x


def vibra(d, s=0):
    """Celular vibrando em cima da mesa: dois toques curtos."""
    x = np.zeros((int(d * SR), 2), np.float32); t = np.arange(int(.55 * SR)) / SR; r = np.random.default_rng(7)
    b = (np.sign(np.sin(2 * np.pi * 155 * t)) * .5 + np.sin(2 * np.pi * 310 * t) * .3 + r.normal(0, .12, len(t))) * np.minimum(1, np.minimum(t / .03, (.55 - t) / .05)); b = np.convolve(b, np.ones(14) / 14, "same")
    for i in (0, .8): poe(x, np.stack([b, b], 1).astype(np.float32), i, .8)
    return x


def disco(d, s=0):
    """Disco do telefone antigo voltando: uma série de estalos regulares, dez por segundo."""
    x = np.zeros((int(d * SR), 2), np.float32); r = np.random.default_rng(5); n = int(.02 * SR); e = np.exp(-np.arange(n) / (SR * .0035))
    for ini, voltas in ((.35, 7), (1.75, 5)):
        for k in range(voltas): c = (r.normal(0, 1, n) * e + np.sin(2 * np.pi * 1900 * np.arange(n) / SR) * e * .7) * .5; poe(x, np.stack([c, c], 1).astype(np.float32), ini + k * .1, .9)
    return x


SONS = {"mar": mar, "vento": vento, "chuva": chuva, "tempestade": tempestade, "chamando": chamando, "vibra": vibra, "disco": disco}


def tem_som(clipe): return bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(clipe)], capture_output=True, text=True).stdout.strip())


def nivela(y, alvo):
    """Leva o volume médio do clipe ao alvo (sem subir mais que 14 dB) e arredonda os picos acima de -10 dB."""
    db = 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)
    if db < -56: return None                                                                  # quase mudo: não vale amplificar chiado
    y = y * 10 ** (np.clip(alvo - db, -30, 14) / 20); t = 10 ** (-10 / 20); a = np.abs(y); return np.where(a > t, np.sign(y) * (t + (1 - t) * .5 * np.tanh((a - t) / ((1 - t) * .5))), y).astype(np.float32)


def trilha(C, musica, dur, saida, motor):
    """Junta tudo. A música tem volume próprio em "ganho" e "curva"; o som da cena, em "alvo"; os sons em código, em "g"."""
    x = np.zeros((int(dur * SR), 2), np.float32)
    for m in C["musicas"]:
        y = le(musica, m["de"], m["dur"])
        if m.get("curva"): p = np.array(m["curva"], float); y *= np.interp(np.arange(len(y)) / SR, p[:, 0], p[:, 1]).astype(np.float32)[:, None]     # [[segundo, volume], ...]
        poe(x, rampas(y, m["entra"], m["sai"]), m["ini"], m["ganho"])
    for n, it in enumerate(C["itens"]):
        c = SAIDA / motor / f"{it['id']}.mp4"; d = it["dur"] + .25; y = None; usa = it.get("som", True); usa = usa if isinstance(usa, bool) else motor in usa      # true, false ou ["magnific"]
        if usa and c.exists() and tem_som(c):
            y = le(c, it.get("de", 0), d, it.get("vel", 1)); y = (nivela(y, it.get("alvo", C["alvo"])) if "alvo" in C else y * C.get("som", 1)) if len(y) else None
        if y is not None: poe(x, rampas(y, .15, .25), it["ini"], 1)
        elif it.get("amb"): poe(x, rampas(SONS[it["amb"]](d, 11 + n), .3, .3), it["ini"], it.get("amb_g", .06))
        for s in it.get("sons", []):
            if motor in s.get("so", motor): poe(x, rampas(SONS[s["som"]](s["dur"]), .01, s.get("sai", .1)), it["ini"] + s.get("ini", 0), s["g"])
    bruto = Path(saida).with_suffix(".bruto.wav"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", str(bruto)], input=x.tobytes(), check=True)
    alvo = "loudnorm=I=-14:TP=-1.6:LRA=16"; r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(bruto), "-af", alvo + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(re.search(r"\{[^{}]+\}\s*$", r.strip())[0]); med = f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(bruto), "-af", alvo + med, "-ar", str(SR), str(saida)], check=True); bruto.unlink()


if __name__ == "__main__":
    if sys.argv[1:2] != ["amostra"] or len(sys.argv) < 3: raise SystemExit(__doc__)
    P = Path(sys.argv[2]); P.mkdir(parents=True, exist_ok=True)
    for n, f in SONS.items():
        y = f(6.0); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(P / f"{n}.wav")], input=(y / max(1, np.abs(y).max()) * .8).astype(np.float32).tobytes(), check=True); print(P / f"{n}.wav", f"{np.abs(y).max():.2f}")
