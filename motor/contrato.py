"""O contrato do filme, filme.json: confere, vira listas do kit e vira a história para gente ler.
Nada aqui chama IA. O que está errado volta em frases simples, para a própria IA consertar."""
import json, math, re, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent; sys.path.insert(0, str(AQUI.parent / "kit"))
import listas, telas

MUSICAS = json.loads((AQUI / "musicas.json").read_text(encoding="utf-8"))
SONS = {"vento": {}, "mar": {"amb_g": .09, "alvo": -32}, "chuva": {"amb_g": .1, "alvo": -29}, "tempestade": {"amb_g": .3, "alvo": -20}}      # volumes medidos nos três filmes
ENTRA = {"corte": {}, "funde": {"funde": .8}, "preto": {"entra_preto": .8}}
MARCA = re.compile(r"\{([A-Z0-9_]+)(?:\|([^{}]*))?\}")          # {ROSA80} vira a descrição; {ROSA80|the same woman} só manda a ficha junto
SEGURA = .6                                                      # se o clipe acaba antes, a montagem segura o último quadro por até este tempo
CARTAO = 6.0                                                     # segundos do cartão final


# ---------- do contrato para o kit ----------
def texto(F, t):
    nomes = {**F["pessoas"], "OBJETO": F["cor"]["objeto"]}
    return MARCA.sub(lambda m: m[2].strip() if m[2] else nomes[m[1]], t)


def citadas(F, t):
    """As fichas das pessoas citadas, na ordem em que aparecem no pedido."""
    dono = {f["pessoa"]: f["id"] for f in F["fichas"] if f.get("pessoa")}
    return [dono[m[1]] for m in MARCA.finditer(t) if m[1] in dono]


def refs(F, c):
    """Espelho sempre primeiro, pessoas no meio, lugar por último: o pedido fala em "first" e "last reference picture".
    No máximo 4 imagens: numa cena-espelho cheia o lugar sai, porque já está no desenho que ela repete."""
    if c.get("refs"): return c["refs"]
    R = list(dict.fromkeys(x for x in (c.get("espelho"), *citadas(F, c["quadro"]), c.get("lugar")) if x))
    return [r for r in R if r != c.get("lugar")] if len(R) > 4 and c.get("espelho") else R


def itens(F):
    """O corte: tempo, entrada e som de cada cena. "ajuste" vence o automático; null tira o campo."""
    I = []
    for c in F["cenas"]:
        i = {"id": c["id"], "dur": c["tela"], "de": .2, **ENTRA[c["entra"]], **({"amb": c["som"], **SONS[c["som"]]} if c.get("som") else {}), **c.get("ajuste", {})}
        I.append({k: v for k, v in i.items() if v is not None})
    return I + [{"id": "UC", "dur": F["cartao"].get("tela", CARTAO), "funde": .8}]


def dura(F): return round(sum(i["dur"] for i in itens(F)), 2)
def comeca(F, cena): I = itens(F); return round(sum(i["dur"] for i in I[:[i["id"] for i in I].index(cena)]), 2)


def precisa(F):
    """Quantos segundos de clipe cada cena usa: o que fica na tela, mais a sobra que a fusão da cena seguinte pega."""
    I = itens(F); return {c["id"]: round(i.get("de", 0) + i["dur"] * i.get("vel", 1) + prox.get("funde", 0), 2) for c, i, prox in zip(F["cenas"], I, I[1:])}


def segundos(F):
    """Quanto pedir ao gerador, em segundos inteiros. No mínimo 5."""
    P = precisa(F); return {c["id"]: c.get("seg") or max(5, math.ceil(P[c["id"]])) for c in F["cenas"]}


def cenas(F):
    S = segundos(F)
    return [{"id": c["id"], "seg": S[c["id"]], "refs": refs(F, c), "quadro": texto(F, c["quadro"]), "movimento": texto(F, c["movimento"]), "frase": c.get("frase")} for c in F["cenas"]]


def corte(F, motor, trechos):
    return {"filme": F["nome"], "musica": F["musica"]["arquivo"], "motor": motor, "alvo": -35, "musicas": trechos, "itens": itens(F)}


def tamanho(linhas):
    """A maior letra em que o cartão cabe: 104 para uma linha, 84 para duas, até 60."""
    return next((t for t in range(104 if len(linhas) == 1 else 84, 59, -4) if all(telas.cabe(s, t, 700) for s in linhas)), None)


def credito(arquivo): return next((m for m in MUSICAS if m["arquivo"] == arquivo), None)


def cartao(F):
    k = F["cartao"]; m = credito(F["musica"].get("arquivo"))
    return {"UC": {"cor": F["cor"]["rgb"], "linhas": k["linhas"], "tam": k.get("tam") or tamanho(k["linhas"]), "titulo": F["titulo"].upper(), "musica": f"{m['titulo']}, {m['autor']} ({m['licenca']})" if m else "", "forma": k["forma"]}}


def prepara(F, pasta, motor="agnes", trechos=(), clipe=("minimax-video-3_0", "2k")):
    """Grava tudo o que os programas do kit leem: cenas.json, listas/, corte e cartão."""
    P = Path(pasta); L = P / "listas"; L.mkdir(parents=True, exist_ok=True)
    for velha in L.glob("*.json"): velha.unlink()                # menos rodadas que antes deixariam lista antiga
    fichas = [{"id": f["id"], "pedido": texto(F, f["pedido"]), "de": f.get("de", [])} for f in F["fichas"]]
    listas.grava(P / "cenas.json", listas.escreve(L, F["nome"], F["estilo"], fichas, cenas(F), clipe))
    listas.grava(P / f"corte-{F['nome']}.json", corte(F, motor, list(trechos))); listas.grava(P / "cartao.json", cartao(F))


# ---------- conferência ----------
def valida(F, alvo=None):
    """Lista do que está errado, em português. Vazia = pode usar. alvo = segundos pedidos para o filme."""
    E = []; e = E.append
    falta = [k for k in ("titulo", "resumo", "cor", "estilo", "pessoas", "fichas", "cenas", "virada", "auge", "cartao", "musica") if not F.get(k)]
    if falta: return [f"falta no JSON: {', '.join(falta)}"]
    try: _valida(F, alvo, e)
    except (KeyError, TypeError, AttributeError, ValueError, IndexError) as x: e(f"campo ausente ou de tipo errado: {type(x).__name__} {x}")
    return E


def _valida(F, alvo, e):
    cor, P, fichas, C = F["cor"], F["pessoas"], F["fichas"], F["cenas"]; ids = [f["id"] for f in fichas]; cs = [c["id"] for c in C]
    for k in ("nome", "objeto", "objeto_pt"):
        if not cor.get(k): e(f"cor: falta {k}")
    if len(cor["rgb"]) != 3 or not all(0 <= v <= 1 for v in cor["rgb"]) or max(cor["rgb"]) - min(cor["rgb"]) < .45: e("cor.rgb: três números de 0 a 1, de uma cor viva")
    if "only strongly saturated colour" not in F["estilo"]: e('estilo: mantenha a frase "in which the only strongly saturated colour is …"')
    # fichas
    if len(set(ids)) != len(ids): e("fichas: id repetido")
    for f in fichas:
        if not re.fullmatch(r"c-[a-z0-9]+(-[a-z0-9]+)*", f["id"]): e(f"ficha {f['id']}: o id começa com c- e só tem letra minúscula sem acento, número e hífen")
        if f.get("pessoa") and f["pessoa"] not in P: e(f"ficha {f['id']}: a pessoa {f['pessoa']} não está em pessoas")
        for r in f.get("de", []):
            if r not in ids or r == f["id"]: e(f"ficha {f['id']}: \"de\" cita {r}, que não é outra ficha")
        if not f.get("ve"): e(f"ficha {f['id']}: falta ve, em português")
        _marcas(F, f["pedido"], f"ficha {f['id']}", e)
    for k in P:
        n = sum(f.get("pessoa") == k for f in fichas)
        if n != 1: e(f"{k}: cada pessoa tem exatamente uma ficha (achei {n})")
        if MARCA.search(P[k]) or not re.fullmatch(r"[A-Z0-9_]+", k): e(f"pessoas.{k}: nome em maiúsculas sem acento, descrição sem chaves")
    if not any(not f.get("pessoa") for f in fichas): e("fichas: falta a ficha do lugar (sem pessoa)")
    # cenas
    if cs != [f"C{n:02d}" for n in range(1, len(C) + 1)]: e("cenas: os ids são C01, C02, C03… em ordem, sem pular")
    if alvo and not alvo / 6.2 <= len(C) + 1 <= alvo / 3.9 + 1: e(f"{len(C)} cenas para {alvo} s: use de {alvo / 5.6:.0f} a {alvo / 4.6:.0f}")
    for n, c in enumerate(C):
        i = c["id"]; q = c.get("frase")
        for k in ("ve", "quadro", "movimento"):
            if not str(c.get(k) or "").strip(): e(f"{i}: falta {k}")
        if MARCA.search(c["ve"]) or "{" in c["ve"]: e(f"{i}: ve é para gente ler, sem chaves")
        if not 2.8 <= c["tela"] <= 7: e(f"{i}: tela tem {c['tela']} s; use de 3 a 6,5")
        if c.get("som") and c["som"] not in SONS: e(f"{i}: som é vento, mar, chuva, tempestade ou null")
        if c["entra"] not in ENTRA: e(f"{i}: entra é corte, funde ou preto")
        if c.get("lugar") and c["lugar"] not in ids + cs[:n]: e(f"{i}: lugar é uma ficha de lugar ou uma cena anterior; {c['lugar']} não é")
        if c.get("espelho") and c["espelho"] not in cs[:n]: e(f"{i}: espelho é uma cena anterior; {c['espelho']} não é")
        _marcas(F, c["quadro"], f"{i}, quadro", e); _marcas(F, c["movimento"], f"{i}, movimento", e)
        if len(refs(F, c)) > 4: e(f"{i}: usa {len(refs(F, c))} referências ({', '.join(refs(F, c))}); o máximo é 4: cite menos pessoas")
        for t in ("quadro", "movimento"):
            if len(re.findall(r"[ãõçáéíóúâêô]", c[t], re.I)) > 3: e(f"{i}: {t} é em inglês")
        if q: _frase(i, q, c["tela"], e)
    if cs and C[0]["entra"] != "preto": e("C01 entra do preto")
    if not C[0].get("frase"): e("C01 precisa da frase do gancho")
    if sum(bool(c.get("espelho")) for c in C) < 2: e("faltam cenas-espelho: pelo menos duas repetem o enquadramento de outra (campo espelho)")
    if F["virada"] not in cs or F["auge"] not in cs or cs.index(F["virada"]) > cs.index(F["auge"]): e("virada e auge são cenas que existem, a virada antes do auge (ou a mesma)")
    elif C[cs.index(F["auge"])].get("frase"): e(f"{F['auge']}: o auge é só imagem, sem frase")
    nf = sum(bool(c.get("frase")) for c in C)
    if alvo and not alvo / 20 <= nf <= alvo / 8.5: e(f"{nf} frases na tela: use de {alvo / 15:.0f} a {alvo / 10:.0f}")
    if alvo and not alvo * .9 <= dura(F) <= alvo * 1.1: e(f"o filme soma {dura(F):.0f} s com o cartão de {CARTAO:.0f} s; o pedido é {alvo} (de {alvo * .9:.0f} a {alvo * 1.1:.0f})")
    try: listas.rodadas([{"id": f["id"], "refs": f.get("de", [])} for f in fichas]); listas.rodadas([{"id": c["id"], "refs": refs(F, c)} for c in C], ids)
    except SystemExit as x: e(str(x))
    # cartão e música
    k = F["cartao"]
    if not 1 <= len(k["linhas"]) <= 2 or not tamanho(k["linhas"]): e("cartao.linhas: uma ou duas linhas, cada uma com até 38 letras")
    if k["forma"] not in ("fio", "mar", "linha"): e("cartao.forma é fio, mar ou linha")
    if not telas.cabe(F["titulo"].upper(), 66): e("titulo comprido demais para o cartão")
    if F["musica"].get("arquivo") and not credito(F["musica"]["arquivo"]) and not F["musica"].get("credito"): e(f"musica.arquivo: {F['musica']['arquivo']} não está na lista de músicas")


def _marcas(F, t, onde, e):
    for m in MARCA.finditer(t):
        if m[1] != "OBJETO" and m[1] not in F["pessoas"]: e(f"{onde}: {{{m[1]}}} não está em pessoas")
    if "{" in MARCA.sub("", t) or "}" in MARCA.sub("", t): e(f"{onde}: chave aberta ou aninhada; use {{NOME}} ou {{NOME|outras palavras em inglês}}")


def leitura_s(s): return round(.5 + len(s) / 14, 1)          # segundos para ler com calma: meio, mais um para cada 14 letras


def acerta(F, alvo=None):
    """Conta de máquina, que não vale uma volta da IA: quebra frase comprida em duas linhas, dá tempo de ler e ajusta a duração do filme."""
    for c in F.get("cenas") or []:
        q = c.get("frase")
        if not (isinstance(q, dict) and isinstance(q.get("texto"), str) and isinstance(q.get("ini"), (int, float)) and isinstance(c.get("tela"), (int, float))): continue
        s = " ".join(q["texto"].split())
        if "|" not in s and not telas.cabe(s):
            cortes = [k for k, ch in enumerate(s) if ch == " " and telas.cabe(s[:k]) and telas.cabe(s[k + 1:])]
            if cortes: k = min(cortes, key=lambda k: abs(k - len(s) / 2) - (30 if s[k - 1] in ".?!" else 8 if s[k - 1] in ",:;" else 0)); s = s[:k] + "|" + s[k + 1:]
        q["texto"] = s; falta = leitura_s(s) - (c["tela"] - q["ini"])
        if falta > 0: d = min(falta, max(0, q["ini"] - .4)); q["ini"] = round(q["ini"] - d, 1); c["tela"] = round(min(6.8, c["tela"] + falta - d), 1) if falta > d else c["tela"]
    try: soma = sum(c["tela"] for c in F["cenas"]); quer = (alvo or 0) - CARTAO
    except (KeyError, TypeError): return F
    if alvo and not alvo * .92 <= soma + CARTAO <= alvo * 1.08 and .8 <= soma / quer <= 1.25:
        z = quer / soma
        for c in F["cenas"]: q = c.get("frase"); c["tela"] = round(min(6.8, max(3, c["tela"] * z, leitura_s(q["texto"]) + q["ini"] if isinstance(q, dict) else 0)), 1)
    return F


def _frase(i, q, tela, e):
    s = q["texto"]; L = [x.strip() for x in s.split("|")]; n = len(s); precisa = leitura_s(s)
    if len(L) > 2 or not all(telas.cabe(x) for x in L): e(f"{i}: a frase não cabe na tela; até 42 letras por linha, com | para quebrar em duas")
    if tela - q["ini"] < precisa - .05: e(f"{i}: a frase tem {n} letras e fica {tela - q['ini']:.1f} s na tela; para ler, precisa de {precisa} s: encurte a frase, faça entrar antes (ini) ou aumente tela")
    if "—" in s or "–" in s: e(f"{i}: frase sem travessão")


# ---------- para gente ler ----------
def leitura(F, nota=None, ideias=(), desta=None):
    """HISTORIA.md: as frases na ordem, cada cena em português, quem aparece e as outras ideias do mesmo assunto."""
    C = F["cenas"]; linhas = [x["frase"]["texto"].replace("|", " ") for x in C if x.get("frase")]; m = credito(F["musica"].get("arquivo")); seg = lambda v: f"{v:g}".replace(".", ",")
    T = [f"# {F['titulo']}", "", f"**Assunto:** {F['assunto']}", "", f"**A história:** {F['resumo']}", "",
         f"**A cor:** {F['cor']['nome']}, {F['cor']['objeto_pt']}. **Duração:** {dura(F):.0f} segundos, {len(C)} cenas. Ninguém fala.", "",
         "## As frases da tela, na ordem", "", *[f"{n}. {s}" for n, s in enumerate(linhas, 1)], "", f"No cartão final: **{' '.join(F['cartao']['linhas'])}**", "",
         "## Cena por cena", "", "| Cena | Segundos | O que se vê | Frase na tela |", "|---|---|---|---|",
         *[f"| {c['id']} | {seg(c['tela'])} | {c['ve'].strip().replace('|', '/')} | {(c.get('frase') or {}).get('texto', '').replace('|', ' ')} |" for c in C], "",
         "## Quem e o que aparece", "", *[f"- {f['ve']}" for f in F["fichas"]], "",
         "## Música", "", (f"{m['titulo']}, de {m['autor']} ({m['licenca']}). " if m else "") + F["musica"].get("clima", "")]
    if nota: T += ["", "## O que o leitor da IA achou", "", nota]
    if ideias: T += ["", "## As ideias que nasceram deste assunto", "", "Prefere outra? Diga o título e a história é escrita de novo.", "", *[f"- **{i['titulo']}{' (foi desta que nasceu a história acima)' if i['titulo'] == desta else ''}.** {i['historia']}" for i in ideias]]
    return "\n".join(T) + "\n"
