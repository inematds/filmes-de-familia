#!/usr/bin/env python3
"""Lê fio.py, colo.py e ligo.py e grava o que os programas do kit usam.
uso: gera.py  → cenas.json (todas as cenas) e listas/<filme>-{fichas,quadros,magnific}*.json
As listas de imagem saem em rodadas: numa rodada entra só o que depende do que já foi desenhado na anterior.
O trabalho está em kit/listas.py, que o motor também usa."""
import sys
from pathlib import Path
R = Path(__file__).parent; L = R / "listas"; L.mkdir(exist_ok=True); sys.path.insert(0, str(R.parent / "kit"))
import colo, fio, ligo
from listas import escreve, grava
MOTOR = {"fio": ("happy-wan", "1080p"), "colo": ("minimax-video-3_0", "2k"), "ligo": ("minimax-video-3_0", "2k")}      # o som da cena não muda o preço nos dois modelos (medido em 22/12/2026)

cenas = []
for m in (fio, colo, ligo):
    casa = [k for k in m.FICHAS if k.endswith("casa")]                     # cena sem referência usa o lugar do filme
    fala = {f[0]: {"ini": f[1], "texto": f[2], **({"y": f[3]} if len(f) > 3 and f[3] else {}), **({"fundo": f[4]} if len(f) > 4 else {})} for f in m.FRASES}      # 4º valor: altura na tela, quando a frase cobriria alguém; 5º: fundo mais escuro (2.6), quando a cena é clara
    cenas += escreve(L, m.FILME, m.ESTILO, [{"id": k, "pedido": v, "de": m.DERIVA.get(k, [])} for k, v in m.FICHAS.items()],
                     [{"id": i, "seg": s, "refs": r or casa, "quadro": q, "movimento": mov, "frase": fala.get(i)} for i, s, r, q, mov in m.C], MOTOR[m.FILME])
    print(m.FILME, len(m.C), "cenas,", sum(c[1] for c in m.C), "s a gerar;", len(m.FICHAS), "fichas;", len(m.FRASES), "letreiros")
grava(R / "cenas.json", cenas)
