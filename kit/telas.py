#!/usr/bin/env python3
"""Letreiros e cartões finais, feitos em código: a IA nunca escreve na imagem. Mesma entrada, mesmo quadro.
uso: telas.py amostra <pasta>   → os cartões e todos os letreiros, para conferir sem gastar nada (FILMES_IDIOMA=en ou es: a versão traduzida)"""
import json, os, sys
from functools import lru_cache
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from comum import ROTEIRO

L, A, QPS = 1920, 1080, 24
suave = lambda x: float(np.clip(x, 0, 1)) ** 2 * (3 - 2 * float(np.clip(x, 0, 1)))
rampa = lambda t, a, b: suave((t - a) / max(b - a, 1e-6))
BRANCO, CINZA = (1, 1, 1), (.70, .74, .80)
CARTAO = {
 "UF": dict(cor=(.90, .10, .12), linhas=["Quem ama deixa um fio."], tam=104, titulo="O FIO VERMELHO", musica="Within Our Nature, Scott Buckley (CC-BY 4.0)", forma="fio", cred=28, sub=46),
 "UC": dict(cor=(.98, .80, .08), linhas=["Quem te carregou a vida inteira", "também precisa de colo."], tam=84, titulo="NO COLO", musica="With These Hands, Scott Buckley (CC-BY 4.0)", forma="mar"),
 "UL": dict(cor=(.10, .36, .92), linhas=["Tem alguém segurando a linha por você.", "Liga hoje."], tam=80, titulo="DEPOIS EU LIGO", musica="Chasing Daylight, Scott Buckley (CC-BY 4.0)", forma="linha"),
}
if (ROTEIRO / "cartao.json").exists(): CARTAO.update(json.loads((ROTEIRO / "cartao.json").read_text(encoding="utf-8")))      # o cartão dos filmes do motor


def traducao():
    """Os textos do idioma em FILMES_IDIOMA (monta.py --idioma en), ou None em português. Frases em legendas.json; título e rótulos do cartão em idiomas.json."""
    if (i := os.environ.get("FILMES_IDIOMA", "pt")) == "pt": return None
    T = [json.loads(f.read_text(encoding="utf-8")) if (f := ROTEIRO / n).exists() else {} for n in ("legendas.json", "idiomas.json")]
    if not all(i in t for t in T): raise SystemExit(f"não há tradução para {i}: ela fica em {ROTEIRO}/legendas.json e idiomas.json")
    return {"frases": {c: s for f in T[0][i].values() for c, s in f.items()}, **T[1][i]}


def frase_traduzida(i, q):
    """A frase da cena no idioma pedido, no mesmo lugar e no mesmo tempo da original."""
    if not (T := traducao()): return q
    if i not in T["frases"]: raise SystemExit(f"falta traduzir a frase {i} em roteiro/legendas.json")
    return {**q, "texto": quebra(T["frases"][i])}


def cartao(nome):
    c = {"assina": os.environ.get("FILMES_ASSINATURA", "um filme do inema.club"), "rotulo": "Música", **CARTAO[nome]}
    if not (T := traducao()): return c
    if nome not in T["frases"] or nome not in T["titulos"]: raise SystemExit(f"falta traduzir o cartão {nome} em roteiro/legendas.json ou idiomas.json")
    s = T["frases"][nome]; L = quebra(s, 60, 700, len(c["linhas"]) > 1).split("|"); tam = next((t for t in range(c["tam"], 59, -4) if all(cabe(x, t, 700) for x in L)), None)
    if not tam: raise SystemExit(f"a frase do cartão {nome} não cabe na tela: {s}")
    return {**c, "linhas": L, "tam": tam, "titulo": T["titulos"][nome], "rotulo": T["rotulo"], "assina": os.environ.get("FILMES_ASSINATURA", T["assina"])}


@lru_cache(maxsize=16)
def letra(tam, peso):
    f = ImageFont.truetype(str(Path(__file__).parent / "fontes/Sora.ttf"), tam); f.set_variation_by_axes([peso]); return f


def cabe(s, tam=78, peso=600): return letra(tam, peso).getlength(s) <= L * .92


def quebra(s, tam=78, peso=600, sempre=False):
    """Frase comprida vira duas linhas, com "|" no corte: perto do meio, de preferência depois de um ponto ou vírgula."""
    if "|" in s or (cabe(s, tam, peso) and not sempre): return s
    cortes = [k for k, ch in enumerate(s) if ch == " " and cabe(s[:k], tam, peso) and cabe(s[k + 1:], tam, peso)]
    if not cortes: return s
    k = min(cortes, key=lambda k: abs(k - len(s) / 2) - (30 if s[k - 1] in ".?!" else 8 if s[k - 1] in ",:;" else 0)); return s[:k] + "|" + s[k + 1:]


@lru_cache(maxsize=64)
def mascara(s, tam, y, peso):
    if not cabe(s, tam, peso): raise SystemExit(f"letreiro não cabe na tela: {s}")
    m = Image.new("L", (L, A), 0); d = ImageDraw.Draw(m)
    d.text((L // 2, y), s, font=letra(tam, peso), fill=255, anchor="mm")
    a = np.asarray(m, np.float32) / 255; return a[..., None], cv2.GaussianBlur(a, (0, 0), 22)[..., None]


def poe(img, s, tam, y, cor, alfa, peso=600, sombra=.9, forca=1.5):
    if alfa <= 0 or not s: return img
    a, b = mascara(s, tam, y, peso); img = img * (1 - np.clip(b * forca, 0, 1) * sombra * alfa)
    return img * (1 - a * alfa) + a * alfa * np.array(cor, np.float32)


def sobre(img, frase, t, d):
    """Letreiro por cima da cena. frase = {"ini": segundo em que entra, "texto": ...}; sai com a cena. "fundo" escurece mais atrás da letra."""
    if not frase: return img
    ini, fim, linhas = frase["ini"], frase.get("fim", d), frase["texto"].split("|")          # "|" quebra em duas linhas; a segunda entra depois
    for i, s in enumerate(linhas): img = poe(img, s.strip(), 78, frase.get("y", 930) - 100 * (len(linhas) - 1 - i), BRANCO, rampa(t, ini + .7 * i, ini + .5 + .7 * i) * (1 - rampa(t, fim - .4, fim)), forca=frase.get("fundo", 1.5))
    return img


def tracado(forma):
    """A linha que se desenha no cartão: o fio de lã, as ondas do mar ou o fio do telefone entre dois postes."""
    x = np.linspace(0, L, 480); u = x / L
    if forma == "fio": y = 640 + 26 * np.sin(u * 9 + .6) * np.sin(np.pi * u)
    elif forma == "mar": y = 655 - 24 * np.abs(np.sin(u * np.pi * 7)) ** .8 * np.sin(np.pi * u) ** .35
    else: y = 612 + 64 * (1 - (2 * ((u * 3) % 1) - 1) ** 2) * .95
    return np.stack([x, y], 1)


def tela(nome, t, d, n=0, **k):
    c = cartao(nome); img = np.full((A, L, 3), (.030, .034, .046), np.float32)
    P = tracado(c["forma"]); q = max(2, int(len(P) * rampa(t, .1, 2.0))); m = np.zeros((A, L), np.uint8)
    cv2.polylines(m, [P[:q].round().astype(np.int32)], False, 255, 6, cv2.LINE_AA)
    a = (m.astype(np.float32) / 255)[..., None]; img = img * (1 - a) + a * np.array(c["cor"], np.float32)
    ys = [470] if len(c["linhas"]) == 1 else [400, 512]
    for i, s in enumerate(c["linhas"]): img = poe(img, s, c["tam"], ys[i], BRANCO, rampa(t, .6 + i * .9, 1.3 + i * .9), 700, 0)
    img = poe(img, c["titulo"], 66, 780, BRANCO, rampa(t, 1.8, 2.4), 600, 0)
    img = poe(img, f"{c['rotulo']}: {c['musica']}" if c["musica"] else "", c.get("cred", 40), 1000, CINZA, rampa(t, 2.2, 2.8), 500, 0)
    return np.clip(poe(img, c["assina"], c.get("sub", 52), 862, CINZA, rampa(t, 2.2, 2.8), 400, 0) * (1 - rampa(t, d - .8, d)), 0, 1)


if __name__ == "__main__":
    if sys.argv[1:2] != ["amostra"] or len(sys.argv) < 3: raise SystemExit(__doc__)
    P = Path(sys.argv[2]); P.mkdir(parents=True, exist_ok=True); grava = lambda n, x: (cv2.imwrite(str(P / n), (x[..., ::-1] * 255).astype(np.uint8)), print(P / n))
    for n in CARTAO: grava(f"{n}.png", tela(n, 3.6, 6))
    from comum import cenas
    for c in cenas():                                                                          # todo letreiro do roteiro: para aqui se algum não couber
        if "frase" in c: grava(f"{c['id']}.png", np.clip(sobre(np.full((A, L, 3), .55, np.float32), {**frase_traduzida(c["id"], c["frase"]), "ini": 0}, 2.5, 9), 0, 1))
