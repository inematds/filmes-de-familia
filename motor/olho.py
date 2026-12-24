"""O olho: a IA compara cada desenho com a ficha e o pedido, e cada clipe com o desenho e o movimento. Um processo novo por imagem."""
import json, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, numpy as np
import contrato, ia
from comum import marca

AQUI = Path(__file__).resolve().parent; JUNTOS = 4


def momentos(clipe, destino, n=6):
    """Seis instantes do clipe numa imagem só, da esquerda para a direita e de cima para baixo."""
    c = cv2.VideoCapture(str(clipe)); t = int(c.get(7)); Q = []
    for k in range(n):
        c.set(1, min(t - 1, round(k * (t - 1) / (n - 1)))); ok, im = c.read(); Q.append(cv2.resize(im if ok else np.zeros((360, 640, 3), np.uint8), (640, 360), interpolation=cv2.INTER_AREA))
    cv2.imwrite(str(destino), np.vstack([np.hstack(Q[k:k + 3]) for k in range(0, n, 3)]), [1, 90]); return destino


def partes(f, tipo, i, T):
    """(imagens, texto) do que vai para a IA: a imagem a conferir, as referências e o pedido."""
    F = f.F; arq = lambda x: f.P / "quadros" / ("ficha" if "-" in x else "") / f"{x}.png"; nome = {x["id"]: x["ve"] for x in F["fichas"] + F["cenas"]}
    if tipo == "clipes":
        c = next(c for c in F["cenas"] if c["id"] == i)
        return [momentos(f.P / f.E["gerador"] / f"{i}.mp4", T / f"{i}.jpg"), arq(i)], f"A primeira imagem são seis instantes do clipe da cena {i}, na ordem. A segunda é o desenho de onde ele partiu.\n\nO que se deve ver: {c['ve']}\n\nMovimento pedido: {contrato.texto(F, c['movimento'])}\n\nNo clipe, reprove também: gente ou objeto que surge do nada, some ou se transforma; rosto que vira outro; movimento que conta outra coisa."
    depois = ""
    if tipo == "fichas": x = next(x for x in F["fichas"] if x["id"] == i); R, pede = x.get("de", []), contrato.texto(F, x["pedido"])
    else: x = next(x for x in F["cenas"] if x["id"] == i); R, pede = contrato.refs(F, x), contrato.texto(F, x["quadro"]); depois = f"\n\nO que só vai acontecer depois, no clipe, e por isso NÃO precisa estar no desenho: {contrato.texto(F, x['movimento'])}"
    return [arq(i), *map(arq, R)], f"A primeira imagem é {i}.\n" + "".join(f"Imagem {n}: referência {r}. {nome[r]}\n" for n, r in enumerate(R, 2)) + f"\nPedido do desenho: {pede}{depois}\n\nA cena inteira, para você entender a história: {x['ve']}"


def ve(f, tipo, i):
    with tempfile.TemporaryDirectory() as T:
        fotos, txt = partes(f, tipo, i, Path(T)); confere = lambda o: [] if isinstance(o.get("aprova"), bool) and (o["aprova"] or o.get("problema")) else ["faltou aprova (true ou false) ou o problema"]
        return i, ia.json_da_ia((AQUI / "olho.md").read_text(encoding="utf-8") + "\n---\n\n" + txt, f.P, f"olho-{tipo}-{i}", confere, avisa=lambda *_: None, imagens=fotos, teto=400)


def olha(f, tipo, ids=None):
    """[(id, {problema, conserto})] do que foi reprovado. O que já passou, com este mesmo arquivo, não é olhado de novo."""
    s = {i: marca(arq) for i, arq, _ in (f.clipes_de(f.E["gerador"]) if tipo == "clipes" else f.desenhos(tipo)) if arq.exists()}
    quer = [i for i in ids or s if i in s and (ids or f.E["visto"].get(f"{tipo}/{i}") != s[i])]; ruins = []
    f.olhou += len(quer) or len([i for i in ids or s if i in s])
    if quer: print(f"a IA confere {len(quer)} {tipo}: {' '.join(quer)}", flush=True)
    with ThreadPoolExecutor(JUNTOS) as ex:
        for i, o in ex.map(lambda i: ve(f, tipo, i), quer):
            print(f"   {i} {'ok' if o['aprova'] else 'REPROVADO: ' + o['problema']}", flush=True)
            if o["aprova"]: f.E["visto"][f"{tipo}/{i}"] = s[i]
            else: ruins.append((i, {"problema": o["problema"], "conserto": o.get("conserto") or ""}))
    f.grava(); return ruins


def mostra(f, ids):
    """Para o comando `olha`: confere o que foi pedido, ou tudo da última etapa desenhada."""
    f.olhou = 0; f.prepara(f.E["gerador"] or "agnes"); fichas, cenas = [x["id"] for x in f.F["fichas"]], [x["id"] for x in f.F["cenas"]]
    fora = [i for i in ids if i not in fichas + cenas]
    if fora: raise SystemExit(f"não conheço {' '.join(fora)}")
    clipes = f.E["gerador"] and f.E["etapa"] in ("clipes", "filme"); tipo = "clipes" if clipes else "quadros" if f.E["etapa"] in ("quadros", "ensaio") else "fichas"
    R = olha(f, "fichas", [i for i in ids if i in fichas]) if any(i in fichas for i in ids) else []
    if not ids or any(i in cenas for i in ids): R += olha(f, tipo if tipo != "fichas" or not ids else "quadros", [i for i in ids if i in cenas] or None)
    for i, r in R: print(f"\n{i}: {r['problema']}\n  python3 motor/filme.py refaz {f.nome} {i} \"{r['conserto']}\"")
    falta = [i for i in ids if not f.imagem(i)]
    if f.olhou and falta: print(f"sem desenho ainda, não olhei: {' '.join(falta)}")
    if not f.olhou: print(f"não há desenho nem clipe para olhar{' em ' + ' '.join(ids) if ids else ''} ainda. O próximo passo é python3 motor/filme.py segue {f.nome}")
    elif not R: print("tudo aprovado. O olho da IA ajuda, mas não substitui o seu.")
    return R
