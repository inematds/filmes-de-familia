#!/usr/bin/env python3
"""Acha o trecho da música em que a subida de volume cai no começo do auge do filme.
uso: musica.py <musica.mp3> <segundos do filme> <segundo do auge> [segundo da última cena]
Olha só o volume, de meio em meio segundo: baixo antes, alto no auge, recuo no último gesto. Não gasta nada.
Em No Colo, o trecho escolhido de ouvido começa em 39,2 s da música; este programa acha 39,0."""
import subprocess, sys
import numpy as np

PASSO = .5                                       # segundos


def volume(arq):
    """O volume da música a cada meio segundo, alisado em 2 s, na escala do ouvido (dobra a cada 10 dB)."""
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(arq), "-vn", "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True).stdout
    y = np.frombuffer(b, np.float32); h = int(8000 * PASSO); n = len(y) // h
    if n < 20: raise SystemExit(f"não consegui ler a música {arq}")
    db = 20 * np.log10(np.sqrt((y[:n * h] ** 2).reshape(n, -1).mean(1)) + 1e-4); db = np.convolve(np.pad(db, 2, "edge"), np.ones(5) / 5, "valid"); return 10 ** ((db - db.max()) * .03)


def encaixa(arq, dur, auge, fim=None):
    """{"de", "ini", "dur"} do melhor trecho, e "sobe": quantos dB a música ganha no auge. Música menor que o filme entra depois."""
    v = volume(arq); total = len(v) * PASSO
    if total <= dur: return {"de": 0, "ini": round(dur - total, 1), "dur": round(total, 1), "sobe": None}
    n, a, f = int(dur / PASSO), int(auge / PASSO), int(min(fim or dur, dur - 1) / PASSO); melhor = None
    for d in range(len(v) - n + 1):
        w = v[d:d + n]; antes, topo, resto, inicio = w[max(0, a - 16):max(a, 1)].mean(), w[a:max(a + 8, f)].mean(), w[f:].mean(), w[:16].mean()
        nota = 3 * (topo - antes) + .6 * (topo - resto) + (topo - inicio) + .3 * topo
        if melhor is None or nota > melhor[0]: melhor = (nota, d * PASSO, np.log10(topo / antes) / .03)
    return {"de": round(float(melhor[1]), 1), "ini": 0, "dur": round(float(dur), 1), "sobe": round(float(melhor[2]), 1)}


if __name__ == "__main__":
    if len(sys.argv) < 4: raise SystemExit(__doc__)
    r = encaixa(sys.argv[1], *map(float, sys.argv[2:5])); print(f"começa em {r['de']} s da música" + (f", entra aos {r['ini']} s do filme" if r["ini"] else "") + (f"; no auge ela sobe {r['sobe']} dB" if r["sobe"] is not None else "; ela é menor que o filme"))
