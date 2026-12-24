"""A história: escreve, confere, dá para um leitor frio e reescreve. A receita está em historia.md e o leitor em critica.md."""
import json
from pathlib import Path
import contrato, ia

AQUI = Path(__file__).resolve().parent
VOLTAS, PASSA = 3, 8.5                          # até 3 voltas; abaixo de 8,5, ou com trava, reescreve


def exemplo():
    """Um pedaço de No Colo, só para mostrar o formato: duas pessoas, o lugar e um par de cenas-espelho."""
    F = json.loads((AQUI / "exemplo.json").read_text(encoding="utf-8")); pega = lambda L, ids: [{k: v for k, v in x.items() if k != "ajuste"} for x in L if x["id"] in ids]
    return json.dumps({**{k: F[k] for k in ("titulo", "cor", "estilo")}, "pessoas": {k: F["pessoas"][k] for k in ("CAIO3", "DORA85")}, "fichas": pega(F["fichas"], ("c-caio3", "c-dora85", "c-escada")),
                       "cenas": pega(F["cenas"], ("C04", "C14")), "cartao": {"linhas": ["…", "…"], "forma": "mar"}}, ensure_ascii=False, indent=1)


def pedido(assunto, segundos):
    musicas = "\n".join(f"- `{m['arquivo']}`: {m['clima']}" for m in contrato.MUSICAS)
    return ((AQUI / "historia.md").read_text(encoding="utf-8") + f"\n## 7. As músicas\n\n{musicas}\n\n## 8. Um pedaço de outro filme, só para ver o formato\n\nNão reaproveite pessoa, lugar, gesto nem objeto dele.\n\n```json\n{exemplo()}\n```\n"
            + f"\n## O assunto\n\n{assunto}\n\nO filme inteiro tem {segundos} segundos: as cenas somam {segundos - 6:.0f} e o cartão final, 6. São de {segundos / 5.6:.0f} a {segundos / 4.2:.0f} cenas.\n")


def arruma(F, assunto):
    """O que o motor sabe melhor que a IA: o assunto como foi dito e os campos de ajuste, que só nascem depois de ver."""
    F["assunto"] = assunto
    for c in F.get("cenas") or []:
        for k in ("ajuste", "refs", "seg"): c.pop(k, None)
    return F


def tela(F, pedidos=True):
    """O filme como o leitor recebe: primeiro só o que se vê e as frases; depois, os pedidos de desenho."""
    L = ["## O que se vê", ""] + [f"[{c['id']}, {c['tela']:g} s] {c['ve']}" + (f"\n    NA TELA: \"{c['frase']['texto'].replace('|', ' ')}\"" if c.get("frase") else "") for c in F["cenas"]]
    L += [f"[cartão final, 6 s] Fundo escuro. NA TELA: \"{' '.join(F['cartao']['linhas'])}\" Embaixo, o título: {F['titulo']}."]
    if pedidos: L += ["", "## Os pedidos de desenho, em inglês", ""] + [f"[{c['id']}] {contrato.texto(F, c['quadro'])}\n    MOVIMENTO: {contrato.texto(F, c['movimento'])}" for c in F["cenas"]]
    return "\n".join(L) + "\n"


def critica(F, pasta, nome="critica"):
    def confere(o): return [] if isinstance(o.get("nota"), (int, float)) and isinstance(o.get("trava"), list) and all(isinstance(x, dict) and x.get("problema") for x in o["trava"]) else ["faltou nota (número) ou trava (lista de objetos com cena, problema e conserto)"]
    return ia.json_da_ia((AQUI / "critica.md").read_text(encoding="utf-8") + "\n" + tela(F), pasta, nome, confere, avisa=lambda *_: None)


def parecer(C):
    """A crítica em texto, para a IA que reescreve e para gente ler."""
    return "\n".join([f"Contou assim o que entendeu: {C.get('recontou', '')}", *[f"- Ficou sem saber: {x}" for x in C.get("perguntas") or []], f"- Não mexer: {C.get('melhor', '')}", *[f"- {x.get('cena', '')}: {x['problema']} Sugestão: {x.get('conserto', '')}" for x in C["trava"]]])


def historia(assunto, segundos, pasta, avisa=print):
    """Escreve, dá para um leitor frio e reescreve, até três voltas; fica a de maior nota. Devolve (filme, crítica).
    Cada volta fica gravada em versoes/: se a IA parar no meio, rodar de novo continua dali."""
    V = Path(pasta) / "versoes"; V.mkdir(parents=True, exist_ok=True); P = pedido(assunto, segundos); R = []
    def guardado(arq, faz):
        if not arq.exists(): o = faz(); arq.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")
        return json.loads(arq.read_text(encoding="utf-8"))
    for v in range(1, VOLTAS + 1):
        texto = P if v == 1 else P + f"""
---

Você já escreveu este filme, que está abaixo. Um leitor frio, que só viu as cenas e as frases, deu nota {R[-1][1]['nota']}. O que ele disse:

{parecer(R[-1][1])}

Escreva a versão seguinte do filme inteiro. As sugestões são só sugestões: ache um conserto melhor, se houver. Se ele contou uma história diferente da sua, o erro está nas cenas. Quase sempre o conserto é uma imagem mais clara ou uma frase a menos, nunca uma explicação a mais. O que funciona fica como está. Responda com o JSON COMPLETO.

{json.dumps(R[-1][0], ensure_ascii=False)}
"""
        F = guardado(V / f"v{v}.json", lambda: ia.json_da_ia(texto, pasta, f"historia-v{v}", lambda F: contrato.valida(arruma(F, assunto), segundos), avisa=avisa))
        C = guardado(V / f"v{v}-critica.json", lambda: critica(F, pasta, f"critica-v{v}")); R.append((F, C, v))
        avisa(f"  volta {v}: {F['titulo']}, nota {C['nota']:g} do leitor frio, {len(C['trava'])} coisa(s) a consertar")
        if C["nota"] >= PASSA and not C["trava"]: break
    return max(R, key=lambda r: (r[1]["nota"], r[2]))[:2]


def reescreve(F, pedido_dono, segundos, pasta, avisa=print):
    """A história inteira de novo, com o que o dono pediu. Uma volta só e a leitura fria."""
    n = len(list((Path(pasta) / "cru").glob("historia-dono*.pedido.txt"))) + 1
    texto = pedido(F["assunto"], segundos) + f"""
---

Você já escreveu este filme, que está abaixo. O dono do filme leu e pediu:

{pedido_dono}

Escreva o filme de novo, com esse pedido atendido por inteiro. Se ele escolheu outra ideia da lista, conte essa. O que ele não criticou e ainda serve fica como está. Responda com o JSON COMPLETO.

{json.dumps({k: v for k, v in F.items() if k != "nome"}, ensure_ascii=False)}
"""
    N = ia.json_da_ia(texto, pasta, f"historia-dono{n}", lambda F2: contrato.valida(arruma(F2, F["assunto"]), segundos), avisa=avisa); return N, critica(N, pasta, f"critica-dono{n}")


def muda(F, alvo, pedido_dono, pasta, imagens=(), so=None):
    """Uma cena ou uma ficha. Devolve (filme mudado, "desenho" | "movimento" | "montagem")."""
    ficha = "-" in alvo; velho = next(x for x in F["fichas"] + F["cenas"] if x["id"] == alvo); chave = "ficha" if ficha else "cena"; antes = len(contrato.valida(F))
    def aplica(o):
        N = json.loads(json.dumps(F)); L = N["fichas" if ficha else "cenas"]; L[[x["id"] for x in L].index(alvo)] = {**o[chave], "id": alvo}
        if ficha and o.get("pessoa") and velho.get("pessoa"): N["pessoas"][velho["pessoa"]] = o["pessoa"]
        return N
    def confere(o):
        if o.get("refazer") not in ("desenho", "movimento", "montagem") or not isinstance(o.get(chave), dict): return [f"faltou refazer (desenho, movimento ou montagem) ou {chave}"]
        if so == "movimento" and o["refazer"] != "movimento": return ["aqui só o movimento pode mudar: refazer é movimento"]
        E = contrato.valida(aplica(o)); return E if len(E) > antes else []
    texto = "\n".join([(AQUI / "muda.md").read_text(encoding="utf-8"), "---", f"\nA história: {F['resumo']}", f"\nO objeto de cor viva: {F['cor']['objeto']}", "\nAs pessoas:", *[f"- {k}: {v}" for k, v in F["pessoas"].items()],
                       "\nAs cenas, na ordem:", *[f"- {c['id']}: {c['ve']}" for c in F["cenas"]], f"\nO que mudar ({alvo}), como está hoje:\n\n{json.dumps(velho, ensure_ascii=False, indent=1)}", f"\nO pedido do dono: {pedido_dono}"])
    o = ia.json_da_ia(texto, pasta, f"muda-{alvo}", confere, imagens=imagens); N = aplica(o); novo = next(x for x in N["fichas"] + N["cenas"] if x["id"] == alvo)
    igual = lambda *K: all(velho.get(k) == novo.get(k) for k in K)          # o que mudou de fato vence o que a IA disse que mudou
    if not igual("quadro", "pedido", "de", "espelho", "lugar", "refs") or N["pessoas"] != F["pessoas"]: return N, "desenho"
    return N, "movimento" if o["refazer"] == "montagem" and not igual("movimento", "seg") else o["refazer"]
