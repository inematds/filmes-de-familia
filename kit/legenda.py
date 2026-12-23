#!/usr/bin/env python3
"""Legenda do filme em outro idioma, no tempo certo de cada frase, sem montar o filme de novo.
uso: legenda.py <fio|colo|ligo> <idioma> <saida.vtt|saida.srt>
As traduções ficam em roteiro/legendas.json: {"en": {"colo": {"C01": "...", "UC": "..."}}}. O tempo vem de roteiro/corte-<filme>.json.
Em .vtt a legenda aparece no alto da tela, para não cobrir a frase em português."""
import json, sys
from comum import RAIZ, cenas, corte


def hora(t, sep):
    m = round(t * 1000)
    return f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d}{sep}{m % 1000:03d}"


def trechos(filme, idioma):
    """[(começo, fim, texto)] de cada frase traduzida, na ordem do filme."""
    T = json.loads((RAIZ / "roteiro/legendas.json").read_text())[idioma][filme]
    entra = {c["id"]: c["frase"]["ini"] for c in cenas([filme]) if "frase" in c}
    t, saida, falta = 0, [], []
    for i in corte(filme, "magnific")["itens"]:
        if i["id"] in entra or i["id"][0] == "U":
            if i["id"] in T: saida.append((t + entra.get(i["id"], .6), t + i["dur"] - .1, T[i["id"]]))
            else: falta.append(i["id"])
        t += i["dur"]
    if falta: raise SystemExit(f"falta traduzir em roteiro/legendas.json, {idioma}/{filme}: {' '.join(falta)}")
    return saida


if __name__ == "__main__":
    if len(sys.argv) != 4: raise SystemExit(__doc__)
    filme, idioma, saida = sys.argv[1:]; vtt = saida.endswith(".vtt"); sep = "." if vtt else ","
    linhas = ["WEBVTT", ""] if vtt else []
    for n, (a, b, txt) in enumerate(trechos(filme, idioma), 1):
        linhas += [str(n), f"{hora(a, sep)} --> {hora(b, sep)}" + (" line:6%" if vtt else ""), txt, ""]
    open(saida, "w").write("\n".join(linhas)); print(saida, n, "frases")
