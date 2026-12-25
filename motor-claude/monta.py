#!/usr/bin/env python3
"""Junta clipes, frases e trilha com o montador do kit, somando os sons que este motor faz em código: fogo, noite, motor, cincerro, teclas, carimbo e sino.
Quem chama é o filme.py, com FILMES_ROTEIRO e FILMES_SAIDA. uso: monta.py <nome> <saida.mp4>  |  monta.py amostra <pasta>"""
import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "kit"))
import numpy as np
import monta as kit_monta, som
from som import SR, onda_lenta, ruido


def fogo(d, s=5):
    """Lenha: um sopro grave e estalos soltos."""
    x = ruido(d, 60, 420, s, .6) * onda_lenta(d, 2.7, s, .5) * .35; r = np.random.default_rng(s); n = int(d * 7)
    for i, p, v in zip(r.integers(0, max(1, len(x) - 2600), n), r.uniform(.2, .8, n), r.uniform(.05, .8, n) ** 2):
        k = int(r.integers(500, 2500)); g = r.normal(0, 1, k) * np.exp(-np.arange(k) / (k / 7)) * v * .5; x[i:i + k, 0] += g * (1 - p); x[i:i + k, 1] += g * p
    return x.astype(np.float32)


def noite(d, s=6):
    """Grilos: três bichos em ritmos diferentes, um vento quase nada."""
    t = np.arange(int(d * SR)) / SR; x = som.vento(d, s) * .4; r = np.random.default_rng(s)
    for f, passo, p in ((4300, .62, .2), (4720, .81, .75), (3950, 1.13, .5)):
        fase = (t + r.uniform(0, 1)) % passo; e = (fase < .20) * np.sin(np.pi * np.clip(fase / .20, 0, 1)) * (.5 + .5 * np.sin(2 * np.pi * 31 * t)) ** 2; y = np.sin(2 * np.pi * f * t) * e * .30; x[:, 0] += y * (1 - p); x[:, 1] += y * p
    return x.astype(np.float32)


def motor(d, s=7):
    """Caminhão velho que se afasta: a rotação sobe e o som some."""
    t = np.arange(int(d * SR)) / SR; f = 34 + 9 * np.clip(t / 2.2, 0, 1) - 7 * (t > 2.4) + 5 * np.clip((t - 2.4) / 2, 0, 1); fase = 2 * np.pi * np.cumsum(f) / SR; y = sum(np.sin(h * fase + h) / h ** .8 for h in range(1, 14)) * (1 + .3 * np.sin(fase / 2)); y = np.tanh(y * .6)
    e = np.exp(-t / 2.6); return ((y * .5 * e)[:, None] + ruido(d, 80, 900, s, .5) * e[:, None] * .5 + som.vento(d, s) * .25).astype(np.float32)


def cincerro(d, s=8):
    """O sino do pescoço da ovelha, longe."""
    x = np.zeros((int(d * SR), 2), np.float32); r = np.random.default_rng(s); t = np.arange(int(.9 * SR)) / SR; i = .1
    while i < d - 1: g = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * q) for f, a, q in ((642, 1, 7), (1093, .6, 10), (1722, .4, 15), (2510, .25, 22))) * r.uniform(.3, 1); k = int(i * SR); x[k:k + len(g)] += (g[:, None] * [.6, .4])[:len(x) - k]; i += r.choice([.22, .31, .7, 1.1])
    return x


def teclas(d, s=9):
    """Teclado: um toque seco por letra, em ritmo de gente."""
    x = np.zeros((int(d * SR), 2), np.float32); r = np.random.default_rng(s); i = .02
    while i < d - .08: n = int(.05 * SR); t = np.arange(n) / SR; g = (r.normal(0, 1, n) * np.exp(-t * 260) + .7 * np.sin(2 * np.pi * r.uniform(170, 240) * t) * np.exp(-t * 90)) * r.uniform(.45, 1); k = int(i * SR); x[k:k + n] += (g[:, None] * [.45, .55])[:len(x) - k]; i += r.choice([.07, .085, .10, .19])
    return x


def carimbo(d, s=10):
    """Carimbo na mesa, um por segundo, no tempo da mão (0,1 s + 0,5 de cada volta)."""
    x = np.zeros((int(d * SR), 2), np.float32); r = np.random.default_rng(s); t = np.arange(int(.22 * SR)) / SR
    for k in range(int(d) + 1):
        i = int((k + .60) * SR); g = (np.sin(2 * np.pi * (92 - 130 * t) * t) * np.exp(-t * 24) + .25 * r.normal(0, 1, len(t)) * np.exp(-t * 150)) * r.uniform(.85, 1)
        if i < len(x): x[i:i + len(g)] += g[:len(x) - i, None] * .7
    return x


def sino(d, s=11):
    """Campainha de mesa: duas batidas."""
    x = np.zeros((int(d * SR), 2), np.float32); t = np.arange(len(x)) / SR
    for ini in (.05, .55): u = np.clip(t - ini, 0, None); x += (sum(a * np.sin(2 * np.pi * f * u) * np.exp(-u * q) for f, a, q in ((2093, 1, 4), (4210, .5, 7), (6320, .25, 11))) * (t > ini) * .45)[:, None].astype(np.float32)
    return x


som.SONS.update(fogo=fogo, noite=noite, motor=motor, cincerro=cincerro, teclas=teclas, carimbo=carimbo, sino=sino)
import sons_futuro; som.SONS.update(sons_futuro.SONS)

if __name__ == "__main__":
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    if sys.argv[1] == "amostra":
        P = Path(sys.argv[2]); P.mkdir(parents=True, exist_ok=True)
        for n in ("fogo", "noite", "motor", "cincerro", "teclas", "carimbo", "sino"):
            y = som.SONS[n](5.0); assert np.isfinite(y).all() and np.abs(y).max() > .05, n
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(P / f"{n}.wav")], input=(y / np.abs(y).max() * .8).astype(np.float32).tobytes(), check=True); print(P / f"{n}.wav")
    else: kit_monta.monta(sys.argv[1], Path(sys.argv[2]), "claude")
