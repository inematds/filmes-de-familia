"""Um filme vira listas de trabalho: fichas, desenhos e clipes, na ordem em que podem ser pedidos.
Quem usa: roteiro/gera.py (os três filmes) e motor/filme.py (filme novo)."""
import json
from pathlib import Path

FIM = (" Smooth natural motion, consistent faces and clothes, theatrical 3D animation. One continuous shot, no cuts, no text, no camera shake.")


def rodadas(itens, prontos=()):
    """Separa em rodadas: cada item sai depois das imagens que usa como referência."""
    falta, feito, saida = list(itens), set(prontos), []
    while falta:
        agora = [i for i in falta if all(r in feito for r in i["refs"])]
        if not agora: raise SystemExit("referência que ninguém desenha: " + str([(i["id"], i["refs"]) for i in falta]))
        saida.append(agora); feito |= {i["id"] for i in agora}; falta = [i for i in falta if i not in agora]
    return saida


def grava(arq, obj): Path(arq).write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
def arq(i): return f"quadros/{'ficha/' if '-' in i else ''}{i}.png"
def pedido(i): return {"saida": arq(i["id"]), "prompt": i["prompt"], "refs": [arq(r) for r in i["refs"]]}


def escreve(pasta, nome, estilo, fichas, cenas, clipe):
    """Grava <nome>-fichas-N, <nome>-quadros-N e <nome>-magnific. Devolve as cenas do jeito que o kit lê em cenas.json.
    fichas = [{id, pedido, de}]; cenas = [{id, seg, refs, quadro, movimento, frase?}]; clipe = (modelo, tamanho) no Magnific."""
    F = [{"id": f["id"], "prompt": estilo + "\n\n" + f["pedido"], "refs": f["de"]} for f in fichas]
    Q = [{"id": c["id"], "prompt": estilo + "\n\n" + c["quadro"], "refs": c["refs"]} for c in cenas]
    for tipo, itens, prontos in (("fichas", F, ()), ("quadros", Q, [f["id"] for f in fichas])):
        for n, r in enumerate(rodadas(itens, prontos), 1): grava(Path(pasta) / f"{nome}-{tipo}-{n}.json", [pedido(i) for i in r])
    slug, res = clipe
    grava(Path(pasta) / f"{nome}-magnific.json", [{"id": c["id"], "nome": c["id"], "slug": slug, "res": res, "seg": c["seg"], "som": True} for c in cenas])
    return [{"id": c["id"], "filme": nome, "seg": c["seg"], "movimento": c["movimento"] + FIM, **({"frase": c["frase"]} if c.get("frase") else {})} for c in cenas]
