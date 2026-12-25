#!/usr/bin/env python3
"""Compõe a trilha do filme em código: violão (corda pulsada), gaita (palhetas) e cordas, com sala. Nenhum som gravado.
uso: musica.py <musica.json> <saida.wav>
musica.json = {"compasso": segundos, "partes": [{"acorde": "Am", "melodia": "E4:1.5 A4:.5 -:2", "violao": 0..1, "canta": "violao"|"gaita"|"ambos", "cordas": 0..1, "gaita": 0..1, "pulso": "milonga"|"calmo"|"nota"|""}, ...]}
Cada parte é um compasso de 4 tempos. Na melodia, NOTA:TEMPOS; "-" é silêncio."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.signal import butter, fftconvolve, lfilter, sosfilt

SR = 48000; NOTA = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ACORDE = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10), "sus": (0, 5, 7), "maj7": (0, 4, 7, 11)}
R = np.random.default_rng(7)


def midi(n):
    p = 1 + (len(n) > 1 and n[1] in "#b"); return 12 * (int(n[p:]) + 1) + NOTA[n[0]] + {"#": 1, "b": -1}.get(n[1:p], 0)


def hz(m): return 440 * 2 ** ((m - 69) / 12)


def acorde(s):
    """Am, F, G/B, Esus → (baixo, [notas da mão direita])"""
    s, _, b = s.partition("/"); p = 1 + (len(s) > 1 and s[1] in "#b"); raiz = midi(s[:p] + "2"); T = ACORDE[s[p:]]; notas = sorted(52 + (raiz + i - 52) % 12 + 12 * o for i in T for o in (0, 1)); return (midi(b + "2") if b else raiz) + (12 if (midi(b + "2") if b else raiz) < 40 else 0), notas[:5]


CORDA = {}
def violao(m, dur, forca=.7):
    """Corda de náilon: um sopro de ruído dando voltas num atraso que perde brilho (Karplus-Strong), afinado por fração de amostra."""
    k = (m, round(dur, 2), round(forca, 1))
    if k not in CORDA:
        n = int((dur + 1.6) * SR); f = hz(m); N = SR / f - .5; Ni = int(N); fr = N - Ni; e = np.zeros(n); r = R.uniform(-1, 1, Ni); r = lfilter([.30 + .25 * forca], [1, -(.70 - .25 * forca)], r); pos = max(1, int(Ni * .19)); r = r - np.roll(r, pos); e[:Ni] = r / (np.abs(r).max() + 1e-9)
        g = .9985 - .0022 * max(0, (m - 50) / 30); a = np.zeros(Ni + 3); a[0] = 1; a[Ni] = -g * .5 * (1 - fr); a[Ni + 1] = -g * .5; a[Ni + 2] = -g * .5 * fr; y = lfilter([1], a, e)
        corpo = sum(q * sosfilt(butter(2, [fc * .88, fc * 1.12], "band", fs=SR, output="sos"), y) for fc, q in ((104, .9), (208, .7), (410, .35))); y = sosfilt(butter(2, 5200, fs=SR, output="sos"), y) + corpo
        t = np.arange(n) / SR; CORDA[k] = y * np.where(t < dur, 1, np.exp(-(t - dur) * 5)) * np.minimum(1, t / .0015)
    return CORDA[k] * forca


def palheta(m, dur, forca=.5, ataque=.12, solta=.35, brilho=9):
    """Gaita: duas palhetas quase iguais batendo de leve uma na outra."""
    n = int((dur + solta) * SR); t = np.arange(n) / SR; f = hz(m); y = np.zeros(n); vib = .0022 * np.sin(2 * np.pi * 5.1 * t) * np.clip((t - .35) / .6, 0, 1)
    for desv, q in ((-.0016, .5), (.0019, .5)):
        fase = 2 * np.pi * np.cumsum(f * (1 + desv + vib)) / SR
        for h in range(1, 15):
            if f * h < 9000: y += q * np.sin(h * fase + h * desv * 900) / h ** 1.15 * np.exp(-h / brilho) * (1.25 if h % 2 else .8)
    return y * np.clip(t / ataque, 0, 1) ** .8 * np.where(t < dur, 1, np.clip(1 - (t - dur) / solta, 0, 1) ** 1.5) * forca * (1 + .05 * np.sin(2 * np.pi * .7 * t))


def cordas(m, dur, forca=.4):
    """Naipe de arcos: seis vozes desafinadas de leve, ataque lento."""
    n = int((dur + 1.6) * SR); t = np.arange(n) / SR; Y = np.zeros((n, 2))
    for v in range(6):
        f = hz(m) * (1 + (v - 2.5) * .0011); fase = 2 * np.pi * (np.cumsum(f * (1 + .0016 * np.sin(2 * np.pi * (4.6 + .23 * v) * t + v))) / SR + v * .17); y = sum(np.sin(h * fase) / h * np.exp(-h * hz(m) / 2600) for h in range(1, 12) if f * h < 8000); p = v / 5; Y += y[:, None] * np.array([1 - p, p])
    e = np.clip(t / 1.1, 0, 1) ** 1.4 * np.where(t < dur, 1, np.clip(1 - (t - dur) / 1.6, 0, 1) ** 1.6); return Y * e[:, None] * forca * .22


def sala(seg=2.6):
    n = int(seg * SR); t = np.arange(n) / SR; y = R.normal(0, 1, (n, 2)) * np.exp(-t * 2.5)[:, None]; y[:int(.018 * SR)] = 0; return sosfilt(butter(2, [180, 4800], "band", fs=SR, output="sos"), y, axis=0) / np.sqrt(n) * 1.9


def compoe(M):
    bar = M["compasso"]; b = bar / 4; X = np.zeros((int((bar * len(M["partes"]) + 5) * SR), 2)); S = np.zeros_like(X)

    def poe(y, t, g=1.0, pan=.5, sala_=.35):
        a = max(0, int((t + R.normal(0, .006)) * SR)); y = y if y.ndim == 2 else np.stack([y * np.cos(pan * np.pi / 2), y * np.sin(pan * np.pi / 2)], 1) * 1.3; y = y[:len(X) - a]; X[a:a + len(y)] += y * g * (1 - sala_ * .4); S[a:a + len(y)] += y * g * sala_
    for n, p in enumerate(M["partes"]):
        t0 = n * bar; bx, notas = acorde(p["acorde"]); v = p.get("violao", 0); hum = lambda: R.uniform(.86, 1.05)
        if v and p.get("pulso", "milonga") == "milonga":                       # baixo 3-3-2 e dedilhado por cima
            for q, d, m in ((0, 1.5, bx), (1.5, 1.5, bx + 7), (3, 1, bx + 12)): poe(violao(m, d * b * 1.3, .72), t0 + q * b, v * .62 * hum(), .45)
            for k, i in enumerate((1, 2, 3, 2, 4, 3, 2)): poe(violao(notas[min(i, len(notas) - 1)], b * 1.1, .5), t0 + (k + 1) * .5 * b, v * .33 * hum(), .58)
        elif v and p.get("pulso") == "calmo":                                   # acorde aberto, nota por nota
            poe(violao(bx, bar, .6), t0, v * .6, .45)
            for k, i in enumerate((1, 2, 3, 4)): poe(violao(notas[min(i, len(notas) - 1)], b * 3, .5), t0 + (k * .5 + .5) * b, v * .36 * hum(), .58)
        elif v and p.get("pulso") == "nota": poe(violao(bx, bar, .6), t0, v * .6, .45)
        if c := p.get("cordas", 0):
            for m in (bx, bx + 12, *notas[1:4]): poe(cordas(m, bar, .5), t0 - .25, c * (.75 if m <= bx + 12 else .55), sala_=.55)
        if g := p.get("gaita", 0):
            for m in notas[1:4]: poe(palheta(m, bar * .97, .16, .5, .5, 5), t0, g * .55, .35, .45)
        t = t0
        for x in p.get("melodia", "").split():
            nota, _, q = x.partition(":"); q = float(q or 1) * b
            if nota != "-":
                m, f = midi(nota), p.get("forca", .7)
                if p.get("canta", "violao") in ("violao", "ambos"): poe(violao(m, q * 1.25, .85), t, f * .95, .5, .4)
                if p.get("canta") in ("gaita", "ambos"): poe(palheta(m, q * .96, .34), t, f * .60, .42, .45)
            t += q
    h = sala(); X += np.stack([fftconvolve(S[:, c], h[:, c])[:len(X)] for c in (0, 1)], 1)
    X = sosfilt(butter(2, 45, "high", fs=SR, output="sos"), X, axis=0); return (np.tanh(X / np.abs(X).max() * 1.15) * .82).astype(np.float32)


if __name__ == "__main__":
    import subprocess
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    y = compoe(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))); Path(sys.argv[2]).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", sys.argv[2]], input=y.tobytes(), check=True); print(sys.argv[2], f"{len(y) / SR:.1f} s")
