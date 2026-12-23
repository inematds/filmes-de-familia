#!/usr/bin/env python3
"""Lê fio.py, colo.py e ligo.py e grava o que os programas do kit usam.
uso: gera.py  → cenas.json (todas as cenas) e listas/<filme>-{fichas,quadros,magnific}*.json
As listas de imagem saem em rodadas: numa rodada entra só o que depende do que já foi desenhado na anterior."""
import json
from pathlib import Path
import colo, fio, ligo
R = Path(__file__).parent; L = R / "listas"; L.mkdir(exist_ok=True)
FIM = (" Smooth natural motion, consistent faces and clothes, theatrical 3D animation. One continuous shot, no cuts, no text, no camera shake.")
SOM = " Sound: only natural ambience of the scene, no music, no speech."
MOTOR = {"fio": ("happy-wan", "1080p"), "colo": ("minimax-video-3_0", "2k"), "ligo": ("minimax-video-3_0", "2k")}


def rodadas(itens, prontos=()):
    """Separa em rodadas: cada item sai depois das imagens que usa como referência."""
    falta, feito, saida = list(itens), set(prontos), []
    while falta:
        agora = [i for i in falta if all(r in feito for r in i["refs"])]
        if not agora: raise SystemExit("referência que ninguém desenha: " + str([(i["id"], i["refs"]) for i in falta]))
        saida.append(agora); feito |= {i["id"] for i in agora}; falta = [i for i in falta if i not in agora]
    return saida


def grava(nome, obj): (L / nome).write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
def arq(i): return f"quadros/{'ficha/' if '-' in i else ''}{i}.png"
def pedido(i): return {"saida": arq(i["id"]), "prompt": i["prompt"], "refs": [arq(r) for r in i["refs"]]}


cenas = []
for m in (fio, colo, ligo):
    fichas = [{"id": k, "prompt": m.ESTILO + "\n\n" + v, "refs": m.DERIVA.get(k, [])} for k, v in m.FICHAS.items()]
    quadros = [{"id": i, "prompt": m.ESTILO + "\n\n" + q, "refs": r or [k for k in m.FICHAS if k.endswith("casa")]} for i, s, r, q, mov in m.C]
    for tipo, itens, prontos in (("fichas", fichas, ()), ("quadros", quadros, m.FICHAS)):
        for n, r in enumerate(rodadas(itens, prontos), 1): grava(f"{m.FILME}-{tipo}-{n}.json", [pedido(i) for i in r])
    slug, res = MOTOR[m.FILME]                                            # o som da cena não muda o preço nos dois modelos (medido em 22/12/2026)
    grava(f"{m.FILME}-magnific.json", [{"id": i, "nome": i, "slug": slug, "res": res, "seg": s, "som": True} for i, s, *_ in m.C])
    fala = {f[0]: {"ini": f[1], "texto": f[2], **({"y": f[3]} if len(f) > 3 and f[3] else {}), **({"fundo": f[4]} if len(f) > 4 else {})} for f in m.FRASES}      # 4º valor: altura na tela, quando a frase cobriria alguém; 5º: fundo mais escuro (2.6), quando a cena é clara
    cenas += [{"id": i, "filme": m.FILME, "seg": s, "movimento": mov + FIM, **({"frase": fala[i]} if i in fala else {})} for i, s, r, q, mov in m.C]
    print(m.FILME, len(m.C), "cenas,", sum(c[1] for c in m.C), "s a gerar;", len(m.FICHAS), "fichas;", len(m.FRASES), "letreiros")
(R / "cenas.json").write_text(json.dumps(cenas, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
