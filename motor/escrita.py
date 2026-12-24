"""A história, do assunto ao filme.json. As receitas: ideias.md (achar), fiel.md (é sobre isto?), historia.md (escrever), plateia.md (escolher), critica.md (criticar)."""
import json, re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import contrato, ia

AQUI = Path(__file__).resolve().parent
TENTA, VOLTAS, PASSA, FIEL = 3, 3, 8.5, 7                # três ideias viram história; a melhor tem até 3 versões; com 8,5 e nada travando, para antes; abaixo de 7, fugiu do assunto


def exemplo():
    """Um pedaço de No Colo, só para mostrar o formato: duas pessoas, o lugar e um par de cenas-espelho."""
    F = json.loads((AQUI / "exemplo.json").read_text(encoding="utf-8")); pega = lambda L, ids: [{k: v for k, v in x.items() if k != "ajuste"} for x in L if x["id"] in ids]
    return json.dumps({**{k: F[k] for k in ("titulo", "cor", "estilo")}, "pessoas": {k: F["pessoas"][k] for k in ("CAIO3", "DORA85")}, "fichas": pega(F["fichas"], ("c-caio3", "c-dora85", "c-escada")),
                       "cenas": pega(F["cenas"], ("C04", "C14")), "cartao": {"linhas": ["…", "…"], "forma": "mar"}}, ensure_ascii=False, indent=1)


def pedido(assunto, segundos, ideia=None):
    musicas = "\n".join(f"- `{m['arquivo']}`: {m['clima']}" for m in contrato.MUSICAS)
    return ((AQUI / "historia.md").read_text(encoding="utf-8") + f"\n## 7. As músicas\n\n{musicas}\n\n## 8. Um pedaço de outro filme, só para ver o formato\n\nNão reaproveite pessoa, lugar, gesto nem objeto dele.\n\n```json\n{exemplo()}\n```\n"
            + f"\n## O assunto\n\n{assunto}\n\nO filme inteiro tem {segundos} segundos: as cenas somam {segundos - 6:.0f} e o cartão final, 6. São de {segundos / 5.6:.0f} a {segundos / 4.6:.0f} cenas e de {segundos / 15:.0f} a {segundos / 10:.0f} frases.\n"
            + (f"\n## A ideia escolhida\n\n{conta(ideia)}\n" if ideia else ""))


def conta(i):
    """Uma ideia em texto corrido, para a plateia e para quem escreve."""
    return "\n".join([f"**{i['titulo']}.** {i['historia']}", f"O gesto: {i['gesto']}", f"No corpo: {i['corpo']}", f"Para guardar na cabeça: {'; '.join(i['pecas'])}.", f"A última frase: \"{i['ultima']}\"", f"A ferida: {i['ferida']}"])


def arruma(F, assunto, segundos=None):
    """O que o motor sabe melhor que a IA: o assunto como foi dito, as contas de tempo e os campos de ajuste, que só nascem depois de ver."""
    F["assunto"] = assunto; contrato.acerta(F, segundos)
    for c in F.get("cenas") or []:
        for k in ("ajuste", "refs", "seg"): c.pop(k, None)
    return F


def tela(F, pedidos=True):
    """O filme como o leitor recebe: primeiro só o que se vê e as frases; depois, os pedidos de desenho."""
    L = ["## O que se vê", ""] + [f"[{c['id']}, {c['tela']:g} s] {c['ve']}" + (f"\n    NA TELA: \"{c['frase']['texto'].replace('|', ' ')}\"" if c.get("frase") else "") for c in F["cenas"]]
    L += [f"[cartão final, 6 s] Fundo escuro. NA TELA: \"{' '.join(F['cartao']['linhas'])}\" Embaixo, o título: {F['titulo']}."]
    if pedidos: L += ["", "## Os pedidos de desenho, em inglês", ""] + [f"[{c['id']}] {contrato.texto(F, c['quadro'])}\n    MOVIMENTO: {contrato.texto(F, c['movimento'])}" for c in F["cenas"]]
    return "\n".join(L) + "\n"


INGLES = re.compile(r"\b(the|and|with|his|her|their|from|into|toward|away|still|step|shot|framing|hands?|door|first reference)\b", re.I)          # sinal de que veio pedaço do pedido de desenho


def critica(F, pasta, nome="critica"):
    def confere(o):
        if not (isinstance(o.get("nota"), (int, float)) and isinstance(o.get("trava"), list) and all(isinstance(x, dict) and x.get("problema") for x in o["trava"])): return ["faltou nota (número) ou trava (lista de objetos com cena, problema e conserto)"]
        return [f"{x.get('cena')}: escreva em português de casa, sem trecho em inglês ({m[0]})" for x in o["trava"] if (m := INGLES.search(f"{x['problema']} {x.get('conserto') or ''}"))]
    return ia.json_da_ia((AQUI / "critica.md").read_text(encoding="utf-8") + "\n" + tela(F), pasta, nome, confere, avisa=lambda *_: None)


def leitor(C): return {"nota": C["nota"], "contou": C.get("recontou", ""), "parecer": parecer(C), "sugere": list(dict.fromkeys(lugar(x) for x in C["trava"]))}
def lugar(x): c = str(x.get("cena") or "todas").strip(); return {"cartao": "cartão final", "cartão": "cartão final", "todas": "filme todo"}.get(c.lower(), c)


def cena(x): c = lugar(x); return f"Cena {c}" if re.fullmatch(r"C\d\d", c) else c[0].upper() + c[1:]


def parecer(C):
    """A crítica em texto, para a IA que reescreve e para gente ler."""
    return "\n".join([f"Contou assim o que entendeu: {C.get('recontou', '')}", *[f"- Ficou sem saber: {x}" for x in C.get("perguntas") or []], *[f"- Não mexer: {x}" for x in ([C["melhor"]] if isinstance(C.get("melhor"), str) else C.get("melhor") or [])], *[f"- {cena(x)}: {x['problema']} Sugestão: {x.get('conserto', '')}" for x in C["trava"]]])


def plateia(assunto, opcoes, pasta, nome, votos=3, pares=False):
    """Quem escolhe não é quem escreveu: cada voto é um processo novo, que sabe o assunto pedido e vê as opções em outra ordem.
    Com `pares`, compara de duas em duas, `votos` vezes cada par: decide melhor entre histórias inteiras. Devolve {"ordem": índices,
    do melhor ao pior, "pontos", "porque", "cuidado"}. No empate, vale a que veio primeiro na lista."""
    n = len(opcoes)
    if pares: filas = [[a, b] if k % 2 == 0 else [b, a] for a in range(n) for b in range(a + 1, n) for k in range(votos)]          # cada par, nas duas ordens
    else: filas = [[(i + k * max(1, n // votos)) % n for i in range(n)] for k in range(votos)]          # cada voto começa por outra: ninguém ganha por vir primeiro
    def voto(k):
        fila = filas[k]; L = "ABCDEFGHIJ"[:len(fila)]; o = ia.json_da_ia((AQUI / "plateia.md").read_text(encoding="utf-8") + f"\n{assunto}\n\n# As opções\n\n" + "\n\n".join(f"## Opção {L[p]}\n\n{opcoes[i]}" for p, i in enumerate(fila)), pasta, f"plateia-{nome}-{k + 1}",
                          lambda o: [] if sorted(str(x).strip().upper()[:1] for x in o.get("ordem") or []) == list(L) else [f"ordem tem de trazer todas as letras, uma vez cada: {' '.join(L)}"], avisa=lambda *_: None)
        return [fila[L.index(str(x).strip().upper()[0])] for x in o["ordem"]], o
    with ThreadPoolExecutor(6) as ex: R = list(ex.map(voto, range(len(filas))))
    pontos = [sum(len(r) - 1 - r.index(i) for r, _ in R if i in r) for i in range(n)]; ordem = sorted(range(n), key=lambda i: (-pontos[i], i)); dela = next((o for r, o in R if r[0] == ordem[0]), {})          # a razão de quem votou na vencedora
    return {"ordem": ordem, "pontos": pontos, "porque": dela.get("porque"), "cuidado": dela.get("cuidado")}


def fiel(assunto, opcoes, pasta, nome, votos=2):
    """Quanto cada opção é sobre o assunto pedido, de 0 a 10: a média de dois leitores que não escreveram nada, cada um vendo as opções numa ordem.
    Devolve [{"nota", "sobre"}]. A plateia escolhe pela emoção; sem isto, a história mais bonita ganhava mesmo falando de outra coisa."""
    n = len(opcoes); L = "ABCDEFGHIJ"[:n]
    def voto(k):
        fila = list(range(n))[::-1 if k % 2 else 1]
        def certo(o):
            try: return [] if sorted(x["letra"].strip().upper()[:1] for x in o["notas"]) == list(L) and all(0 <= float(x["nota"]) <= 10 for x in o["notas"]) else [f"notas tem de trazer cada letra uma vez ({' '.join(L)}), com nota de 0 a 10"]
            except (KeyError, TypeError, ValueError, AttributeError): return ["notas é uma lista de objetos com letra, sobre e nota"]
        o = ia.json_da_ia((AQUI / "fiel.md").read_text(encoding="utf-8") + f"\n{assunto}\n\n# As opções\n\n" + "\n\n".join(f"## Opção {L[p]}\n\n{opcoes[i]}" for p, i in enumerate(fila)), pasta, f"fiel-{nome}-{k + 1}", certo, avisa=lambda *_: None)
        return {fila[L.index(x["letra"].strip().upper()[0])]: x for x in o["notas"]}
    with ThreadPoolExecutor(votos) as ex: R = list(ex.map(voto, range(votos)))
    return [{"nota": round(sum(float(r[i]["nota"]) for r in R) / votos, 1), "sobre": str(R[0][i].get("sobre") or "").strip()} for i in range(n)]


def no_assunto(notas, minimo):
    """Os índices que podem ser escolhidos: os que são sobre o assunto ou, se faltarem, os mais próximos dele."""
    dentro = [i for i, x in enumerate(notas) if x["nota"] >= FIEL]
    return dentro if len(dentro) >= minimo else sorted(sorted(range(len(notas)), key=lambda i: -notas[i]["nota"])[:minimo])


FILMES = ["O Fio Vermelho: vermelho, o fio de lã; a neta trança o cabelo com a avó que esqueceu o nome dela", "No Colo: amarelo, a mantinha; o filho carrega no colo a mãe que o carregava, escada acima, até o mar",
          "Depois Eu Ligo: azul, o telefone; o pai espera a ligação da filha, que deixa para depois"]


def existentes(pasta):
    """O que já foi feito, para um filme não sair igual ao outro: os três do repositório e os seus 12 mais novos."""
    L, eu = [], Path(pasta).resolve()
    for f in sorted(eu.parent.glob("*/filme.json"), key=lambda f: f.stat().st_mtime):
        try: L += [json.loads(f.read_text(encoding="utf-8"))] if f.parent != eu else []
        except ValueError: pass          # um filme com o arquivo quebrado não impede o próximo
    return "\n".join(f"- {x}" for x in FILMES + [f"{x['titulo']}: {x['cor']['nome']}, {x['cor']['objeto_pt']}; {x['resumo']}" for x in L[-12:] if x.get("titulo") and x.get("cor")])


def historia(assunto, segundos, pasta, avisa=print):
    """Oito ideias; a plateia escolhe três, entre as que são sobre o assunto; as três viram história; a plateia escolhe uma, também só entre
    as que ficaram no assunto; um leitor frio critica e ela é reescrita, enquanto a versão nova ganhar da antiga. Devolve (filme, crítica, título da ideia). Tudo fica em versoes/: se a IA parar no meio, rodar de novo continua dali."""
    V = Path(pasta) / "versoes"; V.mkdir(parents=True, exist_ok=True); certo = lambda F: contrato.valida(arruma(F, assunto, segundos), segundos)
    def guardado(nome, faz):
        arq = V / f"{nome}.json"
        if not arq.exists(): o = faz(); arq.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")
        return json.loads(arq.read_text(encoding="utf-8"))
    def ideias():
        campos = ("sobre", "titulo", "ferida", "historia", "gesto", "corpo", "pecas", "ultima")
        return ia.json_da_ia((AQUI / "ideias.md").read_text(encoding="utf-8") + f"\n{assunto}\n\n## Os filmes que já existem\n\n{existentes(pasta)}\n", pasta, "ideias", lambda o: [] if len(o.get("ideias") or []) >= 4 and all(i.get(k) for i in o["ideias"] for k in campos) else ["ideias: uma lista de oito, cada uma com " + ", ".join(campos)])["ideias"]
    def escolhe(nome, textos, minimo, *a, **k):          # a plateia só vota no que é sobre o assunto pedido
        notas = guardado(f"{nome}-fiel", lambda: fiel(assunto, textos, pasta, nome)); pode = no_assunto(notas, minimo)
        D = guardado(f"{nome}-ordem", lambda: plateia(assunto, [textos[i] for i in pode], pasta, nome, *a, **k) if len(pode) > 1 else {"ordem": [0], "porque": None}); return [pode[i] for i in D["ordem"]], D["porque"], notas
    I = guardado("ideias", ideias); O = escolhe("ideias", [conta(i) for i in I], TENTA)[0][:TENTA]
    avisa(f"  {len(I)} ideias; a plateia ficou com {', '.join(I[i]['titulo'] for i in O)}. Escrevendo as {len(O)}")
    with ThreadPoolExecutor(TENTA) as ex: H = list(ex.map(lambda n: guardado(f"h{n}", lambda: ia.json_da_ia(pedido(assunto, segundos, I[O[n - 1]]), pasta, f"historia-h{n}", certo, avisa=avisa)), range(1, len(O) + 1)))
    ordem, porque, notas = escolhe("historias", [tela(F, False) for F in H], 1, 2, pares=True); F = H[ordem[0]]; C = guardado("critica-1", lambda: critica(F, pasta, "critica-1"))
    for i, x in enumerate(notas):
        if i not in ordem: avisa(f"  fora: {H[i]['titulo']} fugiu do assunto (é {x['sobre']})")
    avisa(f"  a plateia escolheu {F['titulo']}" + (f": {porque}" if porque else ""))
    if notas[ordem[0]]["nota"] < FIEL: avisa(f"  atenção: nenhuma das três ficou bem no assunto pedido. Esta é {notas[ordem[0]]['sobre']}. Veja as outras ideias antes de seguir")
    for v in range(2, VOLTAS + 1):
        if C["nota"] >= PASSA and not C["trava"]: break
        N = guardado(f"v{v}", lambda: ia.json_da_ia(pedido(assunto, segundos) + REESCREVA.format(nota=C["nota"], parecer=parecer(C), filme=json.dumps(F, ensure_ascii=False)), pasta, f"historia-v{v}", certo, avisa=avisa))
        venceu = guardado(f"v{v}-ordem", lambda: plateia(assunto, [tela(F, False), tela(N, False)], pasta, f"v{v}", 4, pares=True))["ordem"][0] == 1
        avisa(f"  volta {v}: {len(C['trava'])} coisa(s) a consertar, e a plateia preferiu a versão {'nova' if venceu else 'antiga'}")
        if not venceu: break
        F, C = N, guardado(f"critica-{v}", lambda: critica(N, pasta, f"critica-{v}"))
    return F, C, I[O[ordem[0]]]["titulo"]


REESCREVA = """
---

Você já escreveu este filme, que está abaixo. Um leitor frio, que só viu as cenas e as frases, deu nota {nota}. O que ele disse:

{parecer}

Escreva a versão seguinte do filme inteiro. Ela tem de ser mais simples que esta, nunca mais complicada: conserto que acrescenta objeto, pessoa, lugar, regra ou frase é quase sempre errado. Tire, junte, mostre com mais clareza. As sugestões são só sugestões. Se ele contou uma história diferente da sua, o erro está nas cenas. O que ele marcou como "não mexer" fica igual, palavra por palavra. Responda com o JSON COMPLETO.

{filme}
"""


def outras(pasta):
    """As ideias deste assunto, para o dono poder trocar. Lista vazia se a história não nasceu de ideias."""
    f = Path(pasta) / "versoes/ideias.json"; return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []


def reescreve(F, pedido_dono, segundos, pasta, achou=None, avisa=print):
    """A história inteira de novo, com o que o dono pediu. Uma volta só. achou = o parecer que ele leu: pode aceitar uma sugestão de lá."""
    n = len(list((Path(pasta) / "cru").glob("historia-dono*.pedido.txt"))) + 1
    texto = pedido(F["assunto"], segundos) + f"""
---

Você já escreveu este filme, que está abaixo. O dono do filme leu e pediu:

{pedido_dono}

Escreva o filme de novo, com esse pedido atendido por inteiro. O que ele não criticou e ainda serve fica como está. Responda com o JSON COMPLETO.

{json.dumps({k: v for k, v in F.items() if k != "nome"}, ensure_ascii=False)}
""" + (f"\nO que um leitor frio tinha dito, e o dono leu. Só atenda o que o pedido dele citar; o resto do filme fica igual, palavra por palavra:\n\n{achou}\n" if achou else "") + "".join(f"\n{x}" for x in (["As ideias que nasceram deste assunto. Se ele escolheu uma delas, conte essa, inteira, no lugar da atual:\n"] + [conta(i) + "\n" for i in outras(pasta)] if outras(pasta) else []))
    N = ia.json_da_ia(texto, pasta, f"historia-dono{n}", lambda F2: contrato.valida(arruma(F2, F["assunto"], segundos), segundos), avisa=avisa)
    velhas = {(c["quadro"], c["movimento"]): c for c in F["cenas"]}          # cena que não mudou fica com os ajustes que a pessoa já tinha pedido (som desligado, começo mais tarde…)
    for c in N["cenas"]: c.update({k: v for k, v in velhas.get((c["quadro"], c["movimento"]), {}).items() if k in ("ajuste", "refs", "seg")})
    tinha, tem = {c["id"] for c in F["cenas"] if c.get("ajuste")}, {c["id"] for c in N["cenas"] if c.get("ajuste")}
    if tinha - tem: avisa(f"  a cena mudou, e o ajuste que ela tinha (som, começo ou volume) saiu: {' '.join(sorted(tinha - tem))}. Se ainda quiser, peça de novo com refaz")
    return N


def detalhe(F, alvo, pedido_dono, pasta):
    """O cartão final, o título ou a música. Só a montagem muda: nada é desenhado nem animado de novo. Devolve o filme mudado."""
    def aplica(o):
        v = o["valor"]; sai = {"tam"} | ({"de"} if isinstance(v, dict) and v.get("arquivo") != F["musica"].get("arquivo") else set())          # letra e trecho escolhidos para o valor de antes
        return {**F, alvo: {**{k: x for k, x in F[alvo].items() if k not in sai}, **v} if isinstance(F[alvo], dict) else v}
    def confere(o): return contrato.valida(aplica(o)) if type(o.get("valor")) is type(F[alvo]) else ["valor tem de ser " + ("um objeto, como o de hoje" if isinstance(F[alvo], dict) else "um texto")]
    hoje = {k: v for k, v in F[alvo].items() if k not in ("tam", "tela", "de")} if isinstance(F[alvo], dict) else F[alvo]
    return aplica(ia.json_da_ia("\n".join([(AQUI / "detalhe.md").read_text(encoding="utf-8"), "---", f"\nA história: {F['resumo']}", "\nAs frases da tela:", *[f"- {c['frase']['texto'].replace('|', ' ')}" for c in F["cenas"] if c.get("frase")],
        *(["\nAs músicas que existem:"] + [f"- `{m['arquivo']}`: {m['clima']}" for m in contrato.MUSICAS] if alvo == "musica" else []), f"\nO que mudar: {alvo}. Hoje é assim:\n\n{json.dumps(hoje, ensure_ascii=False, indent=1)}", f"\nO pedido do dono: {pedido_dono}"]), pasta, f"detalhe-{alvo}", confere))


def muda(F, alvo, pedido_dono, pasta, imagens=(), so=None, tem=None):
    """Uma cena ou uma ficha. tem = {cena: segundos do clipe pronto}. Devolve (filme mudado, "desenho" | "movimento" | "montagem")."""
    ficha = "-" in alvo; velho = next(x for x in F["fichas"] + F["cenas"] if x["id"] == alvo); chave = "ficha" if ficha else "cena"; antes = len(contrato.valida(F))
    def aplica(o):
        N = json.loads(json.dumps(F)); L = N["fichas" if ficha else "cenas"]; L[[x["id"] for x in L].index(alvo)] = {**o[chave], "id": alvo}
        if ficha and o.get("descricao") and velho.get("pessoa"): N["pessoas"][velho["pessoa"]] = o["descricao"]
        return N
    def confere(o):
        if o.get("refazer") not in ("desenho", "movimento", "montagem") or not isinstance(o.get(chave), dict): return [f"faltou refazer (desenho, movimento ou montagem) ou {chave}"]
        if so and o["refazer"] != so: return [f"aqui o defeito é do {so}: refazer é {so}, e o texto dele tem de mudar"]
        N = aplica(o); E = contrato.valida(N)
        if len(E) > antes: return E
        usa, usava = (contrato.precisa(N), contrato.precisa(F)) if o["refazer"] == "montagem" else ({}, {})          # mudança de tempo tem de caber no clipe que já existe, senão ele seria feito, e talvez pago, outra vez
        return [f"{i}: o clipe pronto tem {tem[i]} s e a mudança pede {usa[i]:g} s (de + tela × vel + a fusão da cena seguinte). Encurte tela ou mude menos o de; clipe novo só se o dono pedir" for i in usa if tem and i in tem and usa[i] > max(tem[i] + contrato.SEGURA, usava[i])]          # só a cena que esta mudança alongou
    texto = "\n".join([(AQUI / "muda.md").read_text(encoding="utf-8"), "---", f"\nA história: {F['resumo']}", f"\nO objeto de cor viva: {F['cor']['objeto']}", "\nAs pessoas:", *[f"- {k}: {v}" for k, v in F["pessoas"].items()],
                       "\nAs cenas, na ordem:", *[f"- {c['id']}: {c['ve']}" for c in F["cenas"]], *([f"\nO clipe pronto desta cena tem {tem[alvo]} segundos."] if tem and alvo in tem else []), f"\nO que mudar ({alvo}), como está hoje:\n\n{json.dumps(velho, ensure_ascii=False, indent=1)}", f"\nO pedido do dono: {pedido_dono}"])
    o = ia.json_da_ia(texto, pasta, f"muda-{alvo}", confere, imagens=imagens); N = aplica(o); novo = next(x for x in N["fichas"] + N["cenas"] if x["id"] == alvo)
    igual = lambda *K: all(velho.get(k) == novo.get(k) for k in K)          # o que mudou de fato vence o que a IA disse que mudou
    if not igual("quadro", "pedido", "de", "espelho", "lugar", "refs") or N["pessoas"] != F["pessoas"]: return N, "desenho"
    return N, "movimento" if o["refazer"] == "montagem" and not igual("movimento", "seg") else o["refazer"]
