#!/usr/bin/env python3
"""Acha o trecho da música em que a subida de volume cai no começo do auge do filme.
uso: musica.py <musica.mp3> <segundos do filme> <segundo do auge> [segundo da última cena]
Olha só o volume, de meio em meio segundo: baixo no começo, sobe no auge, recua no último gesto. Não gasta nada."""
import subprocess, sys
import numpy as np

PASSO = .5


def volume(arq):
    """Volume da música em dB, um número a cada meio segundo, alisado em 2 s."""
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(arq), "-vn", "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True).stdout
    y = np.frombuffer(b, np.float32); h = int(8000 * PASSO); n = len(y) // h
    if n < 20: raise SystemExit(f"não consegui ler a música {arq}")
    v = 20 * np.log10(np.sqrt((y[:n * h] ** 2).reshape(n, -1).mean(1)) + 1e-4); return np.convolve(np.pad(v, 2, "edge"), np.ones(5) / 5, "valid")


def desenho(dur, auge, fim):
    """A curva que o filme pede: começa baixa, cresce devagar, salta no auge e recua na última cena."""
    t = np.arange(int(dur / PASSO)) * PASSO; return np.where(t < auge, .55 * t / max(auge, 1), np.where(t < fim, 1.0, .35))


def encaixa(arq, dur, auge, fim=None):
    """{"de", "ini", "dur"} do melhor trecho, e "sobe": quantos dB a música ganha no auge. Música menor que o filme entra depois."""
    v = volume(arq); total = len(v) * PASSO
    if total <= dur: return {"de": 0, "ini": round(dur - total, 1), "dur": round(total, 1), "sobe": None}
    alvo = desenho(dur, auge, min(fim or dur, dur - 1)); n = len(alvo); a = int(auge / PASSO); melhor = None
    for d in range(len(v) - n + 1):
        w = v[d:d + n]; sobe = w[a:a + 12].mean() - w[max(0, a - 16):a].mean()
        nota = np.corrcoef(w, alvo)[0, 1] + .05 * min(sobe, 6)
        if melhor is None or nota > melhor[0]: melhor = (nota, d * PASSO, sobe)
    return {"de": round(float(melhor[1]), 1), "ini": 0, "dur": round(float(dur), 1), "sobe": round(float(melhor[2]), 1)}


if __name__ == "__main__":
    if len(sys.argv) < 4: raise SystemExit(__doc__)
    r = encaixa(sys.argv[1], *map(float, sys.argv[2:5])); print(f"começa em {r['de']} s da música" + (f", entra aos {r['ini']} s do filme" if r["ini"] else "") + (f"; no auge ela sobe {r['sobe']} dB" if r["sobe"] is not None else "; ela é menor que o filme"))
