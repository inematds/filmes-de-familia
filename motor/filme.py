#!/usr/bin/env python3
"""Um assunto entra, o filme sai. Faz uma etapa por vez e para, para você olhar.

  filme.py novo "<assunto>" [--nome x] [--segundos 90]      escreve a história e mostra
  filme.py segue <nome> [--gerador agnes|magnific] [--creditos N]      diz sim para o que você viu e faz a próxima etapa
  filme.py refaz <nome> <C04 | c-ana | cartao | titulo | musica | historia> "<o que mudar>"      refaz só aquilo e o que depende dele
  filme.py volta <nome>                                     desfaz a última mudança: história, desenhos e clipes de antes
  filme.py olha <nome> [C04 ...]                            a IA compara desenho ou clipe com a ficha e o pedido
  filme.py estado [nome]                                    onde cada filme parou e qual é o próximo comando

As etapas: historia → fichas → quadros → ensaio → clipes → filme.
  --direto       não para entre as etapas; a IA confere no seu lugar e refaz até 2 vezes. Vale em novo e em segue
  --gerador      quem faz os clipes. Não há padrão: sem este nome, o motor para no ensaio
  --creditos N   até quantos créditos pode gastar no Magnific, nesta vez. Sem isto, ele só mostra o preço
  --ia claude    quem escreve e confere: claude ou codex, pela sua assinatura

Saída: 0 pronto para você olhar · 3 a IA ou o Codex parou, rode de novo depois · 4 falta a sua autorização"""
import argparse, fcntl, hashlib, json, math, os, re, shutil, subprocess, sys, time, unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent; KIT = AQUI.parent / "kit"; sys.path[:0] = [str(AQUI), str(KIT)]
import contrato, escrita, ia, olho
from comum import SAIDA, marca
from ia import Parou

BASE = SAIDA.resolve(); MUSICA = Path(os.environ.get("FILMES_MUSICA", BASE / "musica")).expanduser().resolve()
CLIPE = tuple(os.environ.get("FILMES_MAGNIFIC", "minimax-video-3_0,2k").split(","))          # modelo e tamanho no Magnific
ETAPAS = ["historia", "fichas", "quadros", "ensaio", "clipes", "filme"]; JUNTOS = 4
OLHE = {"historia": "Leia as frases em voz alta, uma atrás da outra. Emociona sem explicação? Se não, mude agora: ainda é de graça.",
        "fichas": "É essa pessoa? Olhe o rosto, o cabelo, a marca e a idade. O filme inteiro sai destes desenhos.",
        "quadros": "O rosto e a roupa são os da ficha? Cada mão segura o que devia? O lugar continua o mesmo? Algum desenho conta o final antes da hora?",
        "ensaio": "Dá tempo de ler cada frase? A música sobe junto com a história? Mudar agora ainda não custa nenhum clipe.",
        "clipes": "Abra os clipes um por um, com som. Procure mão a mais, rosto que muda, objeto que some, voz fora de hora.",
        "filme": "Mostre a alguém que não participou e não explique nada antes. Pergunte o que essa pessoa entendeu."}


class Falta(Exception):
    """Falta uma autorização sua: o motor não decide gasto."""


def le(p):
    try: return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    except ValueError as x: raise SystemExit(f"{p} não abre: {x}. Se você mexeu nele à mão, confira vírgulas e aspas; a versão anterior pode estar em antigo/")


def poe(p, o): p.parent.mkdir(parents=True, exist_ok=True); t = p.with_suffix(".novo"); t.write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); t.replace(p)
def soma(*x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]
def agora(): return time.strftime("%d/%m %H:%M")
def comando(*a): return "python3 motor/filme.py " + " ".join(a)


def apelido(s):
    """Nome de pasta a partir do assunto: sem acento, até 32 letras, sem palavra cortada nem "de" sobrando no fim."""
    liga = "o a os as um uma de do da dos das e em no na com que por para ao".split(); P = re.findall(r"[a-z0-9]+", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
    while len(P) > 1 and (P[0] in liga[:6]): P.pop(0)
    while len(P) > 1 and (len("-".join(P)) > 32 or P[-1] in liga): P.pop()
    return "-".join(P)[:32]


class Filme:
    def __init__(s, nome):
        s.nome, s.P, s.tr = nome, BASE / nome, None; s.F = le(s.P / "filme.json")
        s.E = {"nome": nome, "etapa": None, "fazendo": None, "gerador": None, "feito": {}, "visto": {}, "guardado": {}, "enviado": {}, "tamanho": {}, "errado": [], **le(s.P / "estado.json")}; s.mudou, s.olhou = False, 0

    # ---------- pasta e estado ----------
    def tranca(s):
        s.P.mkdir(parents=True, exist_ok=True); s.tr = open(s.P / ".trava", "w")
        try: fcntl.flock(s.tr, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError: raise SystemExit(f"já há uma etapa rodando em {s.nome}: espere terminar")
        return s

    def grava(s): poe(s.P / "estado.json", s.E); s.F and poe(s.P / "filme.json", s.F)
    def anota(s, txt): s.E["errado"].append(f"{agora()} · {txt}"); print(f"  anotado: {txt}", flush=True); s.grava()
    def proxima(s): return s.E["fazendo"] or (ETAPAS[ETAPAS.index(s.E["etapa"]) + 1:] + [None])[0] if s.E["etapa"] else "historia"

    def kit(s, prog, *a):
        """Roda um programa do kit dentro da pasta deste filme e mostra o que ele diz. Devolve (saída, texto)."""
        amb = {**ia.ambiente(), "FILMES_SAIDA": str(s.P), "FILMES_ROTEIRO": str(s.P / "roteiro"), "PYTHONUNBUFFERED": "1"}; L = []
        with subprocess.Popen(["bash" if prog.endswith(".sh") else sys.executable, str(KIT / prog), *map(str, a)], env=amb, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as p:
            for l in p.stdout: L.append(l); print("   " + l.rstrip()[:220], flush=True)
        return p.returncode, "".join(L)

    # nada é apagado: o que sai vai para antigo/. Lá, cada desenho e clipe fica com a soma do pedido que o fez, e volta sozinho se aquele pedido voltar
    def antigo(s, fim):
        """Um nome livre em antigo/, na ordem do tempo."""
        (s.P / "antigo").mkdir(exist_ok=True); t = time.strftime("%y%m%d-%H%M%S"); return next(p for n in range(1, 1000) if not (p := s.P / "antigo" / f"{t}-{n:02d}-{fim}").exists())

    def afasta(s, *arqs, recusa=False):
        """recusa: a pessoa ou o olho não quis este. Só o comando volta o traz. Devolve os nomes em antigo/."""
        nomes = []
        for f in arqs:
            if not (f.exists() or f.is_symlink()): continue
            novo = s.antigo(f"{f.parent.name}-{f.name}"); f.rename(novo); k = f.stem if f.suffix == ".png" else f"{f.parent.name}/{f.stem}"
            if f.suffix in (".png", ".mp4") and (sm := s.E["feito"].pop(k, None)): s.E["guardado"][novo.name] = {"de": k, "soma": sm, "recusa": recusa, "tamanho": s.E["tamanho"].get(k)}; nomes.append(novo.name)
        return nomes

    def traz(s, k, sm, nome=None):
        """O que já foi feito com este mesmo pedido volta, em vez de ser feito, e talvez cobrado, outra vez."""
        nome = nome or next((n for n, g in reversed(list(s.E["guardado"].items())) if (g["de"], g["soma"], g["recusa"]) == (k, sm, False) and (s.P / "antigo" / n).exists()), None)
        if nome: arq = s.arquivo(k); arq.parent.mkdir(parents=True, exist_ok=True); (s.P / "antigo" / nome).rename(arq); tam = s.E["guardado"].pop(nome).get("tamanho"); s.E["feito"][k] = sm; s.E["tamanho"].update({k: tam} if tam else {}); print(f"  {k} já estava pronto com este pedido: trouxe de volta", flush=True)
        return bool(nome)

    def arquivo(s, k): return s.P / f"{k}.mp4" if "/" in k else s.P / "quadros" / ("ficha" if "-" in k else "") / f"{k}.png"

    def guarda(s, recusou=()):
        """Antes de mudar: a história de agora, com o que o leitor disse dela, fica em antigo/ para o comando volta."""
        s.mudou = True
        poe(s.antigo("filme.json"), {**s.F, "leitor": s.E.get("leitor"), "etapa": s.E["etapa"], "ideia": s.E.get("ideia"), "recusou": list(recusou)})

    # ---------- o que já foi feito, e se ainda vale ----------
    def prepara(s, motor="agnes", trechos=None):
        if E := contrato.valida(s.F): raise SystemExit(f"o filme.json de {s.nome} tem erro: " + "; ".join(E[:5]))          # só acontece se alguém mexeu à mão
        s.F["nome"] = s.nome; contrato.prepara(s.F, s.P / "roteiro", motor, s.E.get("trechos", []) if trechos is None else trechos, CLIPE)

    def listas(s, tipo): return sorted((s.P / "roteiro/listas").glob(f"{s.nome}-{tipo}-*.json"), key=lambda p: int(p.stem.rsplit("-", 1)[1]))

    def desenhos(s, tipo):
        """(id, arquivo, soma) na ordem em que são feitos. A soma leva o pedido e as imagens de referência: mudou um, o desenho não vale mais."""
        for lista in s.listas(tipo):
            for x in json.loads(lista.read_text(encoding="utf-8")): yield Path(x["saida"]).stem, s.P / x["saida"], soma(x["prompt"], [marca(s.P / r) for r in x["refs"]]) if all((s.P / r).exists() for r in x["refs"]) else None

    def clipes_de(s, g):
        """Mudar tempo ou ajuste não derruba o clipe pronto, a não ser que falte mais de 0,6 s dele: até aí, a montagem segura o último quadro."""
        usa = contrato.precisa(s.F)
        for c in le(s.P / "roteiro/cenas.json"):
            i = c["id"]; tem = s.E["tamanho"].get(f"{g}/{i}"); yield i, s.P / g / f"{i}.mp4", soma(c["movimento"], marca(s.P / f"quadros/{i}.png"), *([c["seg"]] if tem and usa[i] > tem + contrato.SEGURA else []))

    def montagem(s): return soma(contrato.itens(s.F), [c.get("frase") for c in s.F["cenas"]], contrato.cartao(s.F), s.F["musica"], s.F["auge"], os.environ.get("FILMES_ASSINATURA"))          # o que muda o ensaio e o filme sem mudar desenho nem clipe

    def vencidos(s, itens, prefixo="", tira=None):
        """Afasta o que foi feito com um pedido que mudou e anota o que é novo. Devolve os ids afastados."""
        saiu = []
        for i, arq, sm in itens:
            k = prefixo + i
            if arq.exists() and sm and s.E["feito"].setdefault(k, s.E["enviado"].get(k, sm)) == sm: continue
            if arq.exists(): (tira or s.afasta)(arq); saiu.append(i)
            s.E["feito"].pop(k, None)
            if sm and s.traz(k, sm) and i in saiu: saiu.remove(i)
        s.grava(); return saiu

    def registra(s):
        """Antes de mudar a história: o que uma rodada interrompida deixou pronto fica marcado com o pedido de agora, e não passa por desenho do pedido novo."""
        s.prepara(); g = s.E["gerador"]
        for tipo in ("fichas", "quadros"): s.vencidos(s.desenhos(tipo))
        if g: s.vencidos(s.clipes_de(g), g + "/", lambda arq: s.tira_clipe(g, arq.stem))

    # ---------- as etapas ----------
    def historia(s, **_):
        def avisa(t): print(t, flush=True)
        print("escrevendo a história: oito ideias, três escritas, uma escolhida, criticada e reescrita. Leva uns 10 minutos", flush=True)
        s.F, C, s.E["ideia"] = escrita.historia(s.E["assunto"], s.E["segundos"], s.P, avisa); s.E["leitor"] = escrita.leitor(C); s.mostra_historia()

    def mostra_historia(s):
        l = s.E.get("leitor"); nota = f"{l['nota']:g}".replace(".", ",") if l else ""; s.F["nome"] = s.nome; s.grava()
        achou = f"{l['parecer']}\n\nNota: {nota}. Ela é severa de propósito: com um problema sério, não passa de 8." if l else None
        (s.P / "HISTORIA.md").write_text(contrato.leitura(s.F, achou, escrita.outras(s.P), s.E.get("ideia")), encoding="utf-8")

    def desenha(s, tipo):
        s.prepara(); saiu = s.vencidos(s.desenhos(tipo)); falta = [i for i, arq, _ in s.desenhos(tipo) if not arq.exists()]
        if saiu: print(f"o pedido mudou, refaço: {' '.join(saiu)}", flush=True)
        if falta:
            print(f"{len(falta)} desenhos no {'Agnes' if os.environ.get('FILMES_DESENHO') == 'agnes' else 'Codex'}, {JUNTOS} por vez: {' '.join(falta)}", flush=True); rc, txt = s.kit("imagem.py", "lote", *s.listas(tipo), JUNTOS); s.vencidos(s.desenhos(tipo))
            falta = [i for i, arq, _ in s.desenhos(tipo) if not arq.exists()]
            if rc == 3: raise Parou(txt.strip().splitlines()[-1].removeprefix("parei: "))
            if rc or falta: raise Parou(f"faltou desenhar {' '.join(falta)}. Rode de novo: o que ficou pronto é pulado")
        s.folha(tipo, [arq for _, arq, _ in s.desenhos(tipo)])

    def fichas(s, **_): s.desenha("fichas")
    def quadros(s, **_): s.desenha("quadros")

    def folha(s, tipo, arqs):
        (s.P / "ver").mkdir(exist_ok=True); s.kit(*(("folha.py", s.P / f"ver/{tipo}.jpg", 6) if tipo == "clipes" else ("grade.py", s.P / f"ver/{tipo}.jpg", 4, 480)), *arqs)

    def musica(s):
        """Põe a música na pasta do filme e acha o trecho em que ela sobe no auge. Devolve o que vai para o corte."""
        m = s.F["musica"]; arq = s.P / "musica" / m["arquivo"]; dur = contrato.dura(s.F); auge, fim = contrato.comeca(s.F, s.F["auge"]), contrato.comeca(s.F, s.F["cenas"][-1]["id"])
        if not arq.exists():
            if not (MUSICA / m["arquivo"]).exists(): k = contrato.credito(m["arquivo"]) or {}; raise Parou(f"falta a música {m['arquivo']} em {MUSICA}. Baixe \"{k.get('titulo', '')}\" em {k.get('onde', 'um lugar que permita o uso')}, salve com esse nome e rode de novo")
            arq.parent.mkdir(exist_ok=True); shutil.copy2(MUSICA / m["arquivo"], arq)
        if m.get("de") is not None: t = {"de": m["de"], "ini": 0, "dur": dur}
        elif (s.E.get("trecho") or {}).get("soma") == (k := soma(m["arquivo"], arq.stat().st_size, dur, auge, fim)): t = s.E["trecho"]
        else:
            import musica; t = musica.encaixa(arq, dur, auge, fim); s.E["trecho"] = {"soma": k, **t}; s.grava()
            print(f"a música entra a partir de {t['de']:g} s dela" + (f" e sobe {t['sobe']:g} dB no auge, aos {auge:.0f} s do filme" if t["sobe"] else ""), flush=True)
        s.E["trechos"] = [{"de": t["de"], "ini": t["ini"], "dur": t["dur"], "entra": 2.5 if t["ini"] else 1.0, "sai": 3.5, "ganho": 1.0}]; return s.E["trechos"]

    def ensaio(s, **_):
        s.prepara(trechos=s.musica()); rc, _ = s.kit("monta.py", s.nome, "--animatico")
        if rc: raise Parou("o ensaio não montou: a linha acima diz por quê")
        s.E["montado"] = s.montagem()

    # ---------- clipes: aqui moram os dois portões ----------
    def clipes(s, creditos=None, **_):
        g = s.E["gerador"]
        if not g: raise Falta(f"quem faz os clipes? Diga o nome: {comando('segue', s.nome, '--gerador agnes')} (US$ 0 por clipe em dezembro de 2026) ou --gerador magnific (gasta créditos; ele mostra o preço antes)")
        s.prepara(g, s.musica()); saiu = s.vencidos(s.clipes_de(g), g + "/", lambda arq: s.tira_clipe(g, arq.stem)); falta = s.sem_clipe(g)
        for i, _, sm in list(s.clipes_de(g)):          # pedido que saiu com o desenho ou o movimento de antes não serve mais, nem o clipe que ainda chegaria dele
            if i in falta and s.E["enviado"].get(f"{g}/{i}", sm) != sm: s.anota(f"{i}: o desenho ou o movimento mudou depois do pedido ao {g.capitalize()}. Aquele pedido foi abandonado"); s.tira_clipe(g, i)
        if saiu: print(f"o desenho ou o movimento mudou, refaço: {' '.join(saiu)}", flush=True)
        if falta:
            s.agnes(falta) if g == "agnes" else s.magnific(falta, creditos)
            s.vencidos(s.clipes_de(g), g + "/", lambda arq: s.tira_clipe(g, arq.stem)); falta = s.sem_clipe(g)
            if falta: raise Parou(f"sem clipe: {' '.join(falta)}. Rode de novo: o que chegou é pulado. Se uma cena falhar sempre, mude o pedido com refaz")
        s.folha("clipes", [arq for _, arq, _ in s.clipes_de(g)])

    def marca_envio(s, g, ids):
        """Antes de pedir: com que desenho, movimento e tamanho cada clipe foi pedido."""
        seg = {c["id"]: c["seg"] for c in le(s.P / "roteiro/cenas.json")}
        for i, _, sm in list(s.clipes_de(g)):
            if i in ids and s.E["enviado"].get(f"{g}/{i}") != sm: s.E["enviado"][f"{g}/{i}"], s.E["tamanho"][f"{g}/{i}"] = sm, seg[i]
        s.grava()

    def sem_clipe(s, g): return [i for i, arq, _ in s.clipes_de(g) if not arq.exists()]

    def tira_clipe(s, g, i, desenho=True, recusa=False):
        """Tira do caminho o clipe e o registro dele, senão o kit acha que já foi feito. No Magnific, também o desenho enviado."""
        nomes = s.afasta(s.P / g / f"{i}.mp4", s.P / g / f"{i}.task", recusa=recusa); s.E["enviado"].pop(f"{g}/{i}", None); s.E["tamanho"].pop(f"{g}/{i}", None)
        for f in ("geracoes.json", *(["ids.json"] if desenho else [])):
            if g == "magnific" and i in (d := le(s.P / "magnific" / f)):
                reg = d.pop(i); poe(s.P / "magnific" / f, d)
                if f == "geracoes.json": poe(s.antigo(f"magnific-{i}-geracao.json"), reg)          # se foi paga e ainda não chegou, o número dela fica aqui
        return nomes

    def agnes(s, falta):
        s.marca_envio("agnes", falta); print(f"{len(falta)} clipes no Agnes. Depois de uns 16 no dia, ele aceita um pedido a cada 5 minutos", flush=True); rc, txt = s.kit("agnes.py", "tudo", *falta)
        for l in txt.splitlines():
            if "FALHOU" in l or "RECUSADO" in l: s.anota(f"Agnes: {l.strip()[:200]}")
        if rc: raise Parou(f"o Agnes parou: {txt.strip().splitlines()[-1][:300] if txt.strip() else 'sem resposta'}")

    def magnific(s, falta, creditos):
        """Preço primeiro. Só gera com --creditos igual ou maior que o total, e só o que falta."""
        reg = le(s.P / "magnific/geracoes.json"); pagos = [i for i in falta if i in reg and not reg[i].get("falhou")]
        if pagos: print(f"já pagos e a caminho: {' '.join(pagos)}", flush=True); s.kit("magnific.py", "baixa"); falta = s.sem_clipe("magnific"); reg = le(s.P / "magnific/geracoes.json")
        falta = [i for i in falta if i not in reg or reg[i].get("falhou")]
        if not falta: return
        plano = s.P / "roteiro/falta-magnific.json"; poe(plano, [x for x in json.loads((s.P / f"roteiro/listas/{s.nome}-magnific.json").read_text(encoding="utf-8")) if x["id"] in falta])
        rc, txt = s.kit("magnific.py", "custo", plano); m = re.search(r"^total: ([\d.]+)\s*$", txt, re.M); total = float(m[1]) if m else 0
        if rc or not total: raise Parou("não consegui o preço de todos os clipes no Magnific, e sem o preço inteiro nada é gerado. Confira se o conector está ligado e rode de novo")
        disp = (creditos or 0) - s.E.get("gasto_agora", 0); total = math.ceil(total)
        if disp < total: raise Falta(f"{len(falta)} clipes no Magnific custam {total} créditos" + (f", e você autorizou {creditos}" + (f" ({s.E['gasto_agora']} já gastos)" if s.E.get("gasto_agora") else "") if creditos else "") + f". Para gerar: {comando('segue', s.nome, '--gerador magnific', f'--creditos {total}')}")
        for i in falta:
            if i in reg: s.tira_clipe("magnific", i, desenho=False)          # falhou antes: com o preço aprovado de novo, pode pedir outra vez
        s.E["gasto_agora"] = s.E.get("gasto_agora", 0) + total; s.E["creditos"] = s.E.get("creditos", 0) + total; s.E["por_segundo"] = total / sum(x["seg"] for x in json.loads(plano.read_text(encoding="utf-8"))); s.marca_envio("magnific", falta); print(f"autorizado: {total} créditos, {len(falta)} clipes", flush=True)
        s.kit("magnific.py", "sobe", *falta); fora = [i for i in falta if i not in le(s.P / "magnific/ids.json")]
        if fora: raise Parou(f"o Magnific não recebeu os desenhos {' '.join(fora)}. Nada foi gerado. Rode de novo")
        _, txt = s.kit("magnific.py", "lote", plano, "--uma-vez")          # repetir sozinho poderia passar do que foi autorizado
        for i, r in re.findall(r"^\S+ (C\d\d) SEM ID:(.*)$", txt, re.M):
            if "parallel" not in r.lower(): s.anota(f"Magnific, {i}: o pedido saiu e a confirmação não voltou. Veja no site se foi cobrado antes de autorizar de novo.{r[:160].rstrip()}")
        for i, g in le(s.P / "magnific/geracoes.json").items():
            if g.get("falhou"): s.anota(f"Magnific, {i}: {' '.join(str(g['falhou']).split())[:200]}")

    def filme(s, **_):
        g = s.E["gerador"]; s.prepara(g, s.musica()); rc, _ = s.kit("monta.py", s.nome, "--motor", g); mp4 = s.P / f"entrega/{s.nome}-{g}.mp4"
        if rc or not mp4.exists(): raise Parou("o filme não montou: a linha acima diz por quê")
        _, txt = s.kit("confere.sh", mp4); m = contrato.credito(s.F["musica"]["arquivo"]); L = [f"# {s.F['titulo']}", "", f"Filme: `{mp4.name}`. Gerador dos clipes: {g}.", "", "## Crédito da música, obrigatório em quem publicar", ""]
        L += [f"'{m['titulo']}' by {m['autor']} - released under {m['licenca']}. {m['onde'].split('//')[-1]}" if m else s.F["musica"].get("credito", "a música é sua: confira a licença"), "", "## Conferência técnica", "", f"`{txt.strip()}`", "", "## O que deu errado no caminho", "", *([f"- {x}" for x in s.E["errado"]] or ["- Nada anotado."])]
        (s.P / "entrega/LEIA.md").write_text("\n".join(L) + "\n", encoding="utf-8"); s.E["montado"] = s.montagem()

    # ---------- andar ----------
    def faz(s, etapa, **k):
        """Uma etapa. Se parar no meio, fica marcada: rodar de novo continua NELA, e não vale como sim para a seguinte."""
        s.E.update(etapa=([None] + ETAPAS)[ETAPAS.index(etapa)], fazendo=etapa); s.grava()          # quem refaz uma etapa volta para antes dela
        try: getattr(s, etapa)(**k)
        except Falta: s.E["fazendo"] = None; s.grava(); raise
        except Parou as x: s.anota(f"{etapa}: {x}"); raise
        s.E.update(etapa=etapa, fazendo=None); s.grava()

    def pendente(s):
        """A primeira etapa que ficou devendo depois de uma mudança (com refaz ou à mão no filme.json), sem passar de onde o filme já estava."""
        i = ETAPAS.index(s.E["etapa"] or "historia"); g = s.E["gerador"]; s.prepara(); vale = lambda L, p="": all(arq.exists() and sm and s.E["feito"].get(p + k, sm) == sm for k, arq, sm in L)
        for e, ok in (("fichas", lambda: vale(s.desenhos("fichas"))), ("quadros", lambda: vale(s.desenhos("quadros"))), ("clipes", lambda: vale(s.clipes_de(g), g + "/"))):
            if i >= ETAPAS.index(e) and not ok(): return e
        return ETAPAS[i] if ETAPAS[i] in ("ensaio", "filme") and s.E.get("montado") != s.montagem() else None          # só a montagem mudou

    def cabe(s, ids, creditos):
        """No Magnific, refazer cobra de novo: só dentro do que foi autorizado."""
        return s.E["gerador"] != "magnific" or (creditos or 0) - s.E.get("gasto_agora", 0) >= sum(v for i, v in contrato.segundos(s.F).items() if i in ids) * s.E.get("por_segundo", 1e9)

    def confere(s, tipo, **k):
        """No --direto, a IA olha no lugar da pessoa: refaz o que reprovou, até 2 vezes. O que sobrar vai para a lista do que deu errado."""
        for volta in range(3):
            ruins = olho.olha(s, tipo)
            if not ruins: return
            if volta == 2 or tipo == "clipes" and not s.cabe([i for i, _ in ruins], k.get("creditos")): break
            for i, r in ruins: s.anota(f"{i} reprovado na conferência: {r['problema']}"); s.muda(i, f"{r['problema']} Conserto sugerido: {r['conserto']}", so="movimento" if tipo == "clipes" else "desenho")
            s.faz(tipo, **k)
        for i, r in ruins: s.anota(f"{i} ficou assim depois de {volta} nova(s) tentativa(s): {r['problema']}")

    def anda(s, direto=False, **k):
        s.E["gasto_agora"] = 0
        while True:
            e = (s.E["etapa"] and s.pendente()) or s.proxima()
            if not e: return print(f"{s.nome} já está pronto: {s.P / 'entrega'}\nPara mudar uma cena: {comando('refaz', s.nome, 'C04', chr(34) + 'o que mudar' + chr(34))}")
            if direto and e == "clipes" and not s.E["gerador"]: s.mostra("ensaio")
            print(f"\n== {s.nome}: {e}", flush=True); s.faz(e, **k)
            if direto and e in ("fichas", "quadros", "clipes"): s.confere(e, **k)
            if not direto or e == "filme": return s.mostra(e)

    # ---------- mudar ----------
    def muda(s, alvo, pedido, so=None):
        """A IA muda só o pedido. Uma cena ou ficha por vez; o antigo fica guardado."""
        g = s.E["gerador"]; tem = {i: s.E["tamanho"][f"{g}/{i}"] for i, arq, _ in s.clipes_de(g) if arq.exists() and f"{g}/{i}" in s.E["tamanho"]} if g else {}
        novo, que = escrita.muda(s.F, alvo, pedido, s.P, s.imagem(alvo), so, tem); fora = []
        if que == "desenho": fora = s.afasta(*s.imagem(alvo), recusa=True)                          # mesmo com o pedido igual: a pessoa quer outra tentativa
        if que == "movimento" and s.E["gerador"]: fora = s.tira_clipe(s.E["gerador"], alvo, desenho=False, recusa=True)
        s.guarda(fora); s.F = novo; s.E.pop("leitor", None); s.grava(); return que

    def imagem(s, alvo): f = s.P / "quadros" / ("ficha" if "-" in alvo else "") / f"{alvo}.png"; return [f] if f.exists() else []

    def refaz(s, alvo, pedido, **k):
        if not s.F: raise SystemExit(f"{s.nome} ainda não tem história: {comando('segue', s.nome)}")
        s.E["gasto_agora"] = 0; tinha = s.E["etapa"]; s.registra()
        if alvo == "historia":
            print("reescrevendo a história", flush=True); velho = json.loads(json.dumps(s.F)); nova = escrita.reescreve(s.F, pedido, s.E["segundos"], s.P, (s.E.get("leitor") or {}).get("parecer"))
            s.guarda(); s.F = nova; s.E.update(etapa="historia", fazendo=None, leitor=None, ideia=next((i["titulo"] for i in escrita.outras(s.P) if i["titulo"].lower() in pedido.lower()), s.E.get("ideia"))); s.mostra_historia()
            try: s.E["leitor"] = escrita.leitor(escrita.critica(nova, s.P, f"critica-dono{len(list((s.P / 'antigo').glob('*-filme.json')))}")); s.mostra_historia()
            except Parou as x: s.anota(f"a história foi reescrita e está guardada, mas o leitor da IA não leu: {x}")
            achou = s.compara(velho); s.mostra("historia"); s.avisa_caidos(); return print(f"{achou}Não gostou? {comando('volta', s.nome)}")
        if alvo in ("cartao", "titulo", "musica"):
            print(f"mudando {alvo}: só a montagem é refeita", flush=True); nova = escrita.detalhe(s.F, alvo, pedido, s.P); s.guarda(); s.F = nova; s.E["errado"].append(f"{agora()} · {alvo} mudado: {pedido}"); s.mostra_historia(); e = s.pendente()
            if e: s.faz(e, **k)
            s.mostra(e or tinha or "historia"); return print(f"Não gostou? {comando('volta', s.nome)}")
        if alvo not in [x["id"] for x in s.F["cenas"] + s.F["fichas"]]: raise SystemExit(f"não conheço {alvo}: use o código de uma cena (C04), de uma ficha ({s.F['fichas'][0]['id']}), cartao, titulo, musica ou historia")
        print(f"mudando o pedido de {alvo}", flush=True); que = s.muda(alvo, pedido); s.E["errado"].append(f"{agora()} · {alvo} refeito ({que}): {pedido}"); s.mostra_historia(); e = s.pendente()
        if e: s.faz(e, **k)
        else: print(f"mudei {alvo} na história. Nada pronto precisou ser refeito.")
        s.mostra(e or tinha or "historia"); print(f"Não gostou? {comando('volta', s.nome)}")

    def avisa_caidos(s):
        """Antes do próximo sim: quanto do que está pronto deixa de servir com a história nova."""
        g = s.E["gerador"]; s.prepara(); cai = lambda L, p="": sum(arq.exists() and s.E["feito"].get(p + i, sm) != sm for i, arq, sm in L); d, c = cai(s.desenhos("fichas")) + cai(s.desenhos("quadros")), cai(s.clipes_de(g), g + "/") if g else 0
        if d or c: print(f"Atenção: com esta história, {d} desenho(s) já prontos" + (f" e {c} clipe(s)" if c else "") + " deixam de servir, e o que depende deles também.")

    def compara(s, velho):
        """Leitores novos veem a história de antes e a de agora, sem saber qual é qual. Só informa: quem decide é a pessoa."""
        try: antes, agora_ = escrita.plateia(s.E["assunto"], [escrita.tela(velho, False), escrita.tela(s.F, False)], s.P, "dono", 4, pares=True)["pontos"]
        except Parou: return ""
        return "\nQuatro leitores da IA viram a versão de antes e a de agora, sem saber qual era qual. " + (f"Empate: {antes} a {agora_}.\n" if antes == agora_ else f"Preferiram a de {'agora' if agora_ > antes else 'antes'}: {max(antes, agora_)} a {min(antes, agora_)}.\n")

    def volta(s, **k):
        """Desfaz a última mudança. A história de agora fica em antigo/, e o que estava pronto com a de antes volta sem ser feito de novo."""
        L = sorted((s.P / "antigo").glob("*-filme.json"))
        if not L: raise SystemExit(f"nada para desfazer em {s.nome}")
        s.E["gasto_agora"] = 0; s.registra(); velho = le(L[-1]); leitor, recusou = velho.pop("leitor", None), velho.pop("recusou", []); poe(s.antigo("desfeito.json"), s.F); L[-1].rename(s.antigo("voltou.json")); s.E.update(leitor=leitor, ideia=velho.pop("ideia", None), etapa=velho.pop("etapa", None) or "historia", fazendo=None); s.F = velho; s.mudou = True
        for nome in [n for n in recusou if n in s.E["guardado"]]: g = s.E["guardado"][nome]; s.afasta(s.arquivo(g["de"]), recusa=True); s.traz(g["de"], g["soma"], nome)
        s.mostra_historia(); e = s.pendente(); print(f"voltei {s.nome} para como estava antes da última mudança")
        if e: s.faz(e, **k)
        s.mostra(e or s.E["etapa"])

    # ---------- dizer onde está ----------
    def mostra(s, e):
        g = s.E["gerador"]; onde = {"historia": "HISTORIA.md", "fichas": "ver/fichas.jpg", "quadros": "ver/quadros.jpg", "ensaio": f"montagem/{s.nome}-animatico.mp4", "clipes": f"{g}/ (os clipes) e ver/clipes.jpg", "filme": f"entrega/{s.nome}-{g}.mp4 e entrega/LEIA.md"}[e]
        if e == "historia": print("\n" + "\n".join([s.F["titulo"].upper(), "", s.F["resumo"], ""] + [f"  {c['id']}  {c['frase']['texto'].replace('|', ' ')}" for c in s.F["cenas"] if c.get("frase")] + [f"  fim  {' '.join(s.F['cartao']['linhas'])}"]) + (f"\n\nQuem leu sem saber de nada contou assim: {conta}" if (conta := (s.E.get("leitor") or {}).get("contou")) else ""))
        print(f"\nPronto: {e}. Olhe {s.P}/{onde}\n{OLHE[e]}\n")
        if e == "historia" and len(L := escrita.outras(s.P)) > 1: print(f"Prefere outra ideia? São {len(L)}, contadas no fim do HISTORIA.md: {', '.join(i['titulo'] for i in L)}.\nPara trocar: {comando('refaz', s.nome, 'historia', chr(34) + 'quero esta: ' + L[-1]['titulo'] + chr(34))}\n")
        if e == "historia" and (L := (s.E.get("leitor") or {}).get("sugere")): print(f"O leitor deixou {len(L)} {'sugestões' if len(L) > 1 else 'sugestão'} no HISTORIA.md: {', '.join(L)}. Ele sempre acha alguma coisa, e nos nossos testes aceitar tudo deixou o filme mais explicado e mais fraco. Mude só o que incomodar você.\n")
        if e in ("fichas", "quadros", "clipes"): print(f"Segunda opinião, da IA: {comando('olha', s.nome)}")
        if e == "ensaio" and "FILMES_ASSINATURA" not in os.environ: print("A última linha do cartão é \"um filme do inema.club\". Para pôr a sua: FILMES_ASSINATURA=um filme da família Silva, no arquivo .env. Para tirar: FILMES_ASSINATURA=\"\"")
        if e != "filme": print(f"Está bom?   {comando('segue', s.nome)}" + (" --gerador agnes   (ou --gerador magnific, que mostra o preço antes)" if e == "ensaio" and not g else ""))
        if e in ("ensaio", "filme"): print("No lugar de C04 também valem cartao, titulo e musica, que só remontam.")
        print(f"Mudar algo? {comando('refaz', s.nome, 'historia' if e == 'historia' else 'c-…' if e == 'fichas' else 'C04', chr(34) + 'o que mudar' + chr(34))}")


def estado(nome=None):
    achou = [nome] if nome else sorted(p.parent.name for p in BASE.glob("*/estado.json"))
    if not achou: return print(f"nenhum filme em {BASE}. Comece: {comando('novo', chr(34) + 'o assunto' + chr(34))}")
    for n in achou:
        f = abre(n); e = f.proxima(); print(f"{n}: {f.F.get('titulo', '(sem título ainda)')} · feito até {f.E['etapa'] or 'nada'}" + (f" · parou no meio de {f.E['fazendo']}" if f.E["fazendo"] else "") + (f" · próximo: {comando('segue', n)}{' --gerador agnes|magnific' if e == 'clipes' and not f.E['gerador'] else ''} (faz {e})" if e else f" · pronto em {f.P / 'entrega'}"))
        if nome: [print(f"  {x}") for x in f.E["errado"][-8:]]


def abre(nome):
    if not (BASE / nome / "estado.json").exists(): raise SystemExit(f"não achei o filme {nome} em {BASE}. Veja os que existem: {comando('estado')}")
    return Filme(nome)


def main(args=None):
    A = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage=argparse.SUPPRESS); A.add_argument("acao", choices=["novo", "segue", "refaz", "volta", "olha", "estado"]); A.add_argument("resto", nargs="*")
    A.add_argument("--nome"); A.add_argument("--segundos", type=int, default=90); A.add_argument("--ia", choices=["claude", "codex"]); A.add_argument("--gerador", choices=["agnes", "magnific"]); A.add_argument("--creditos", type=float); A.add_argument("--direto", action="store_true")
    a = A.parse_args(args); r = a.resto; quer = {"novo": 1, "segue": 1, "refaz": 3, "volta": 1}.get(a.acao, 0)
    if a.acao in ("novo", "refaz"): r = r[:quer - 1] + ([" ".join(r[quer - 1:])] if r[quer - 1:] else [])          # sem aspas também vale
    if len(r) < quer or quer and len(r) > quer: raise SystemExit(__doc__)
    if a.ia: os.environ["FILMES_IA"] = a.ia
    f = None
    try:
        if a.acao == "estado": estado(r[0] if r else None); return 0
        if a.acao == "novo":
            if not 40 <= a.segundos <= 150: raise SystemExit("--segundos vai de 40 a 150")
            f = Filme(apelido(a.nome or r[0])); novo = not (f.P / "estado.json").exists()
            if f.nome in ("musica", "quadros", "agnes", "magnific", "montagem", "entrega", "roteiro"): raise SystemExit(f"{f.nome} é nome de pasta do kit: escolha outro com --nome")
            if not f.nome or novo and f.P.exists() and any(f.P.iterdir()): raise SystemExit(f"a pasta {f.P} já existe e não é de um filme do motor: escolha outro nome com --nome")
            if f.E["etapa"]: raise SystemExit(f"{f.nome} já existe. Para continuar: {comando('segue', f.nome)}. Para outro filme do mesmo assunto, use --nome")
            f.tranca(); f.E.update(assunto=f.E.get("assunto") or r[0].strip(), segundos=f.E.get("segundos") or a.segundos)
        else: f = abre(r[0]).tranca()
        if a.gerador: f.E["gerador"] = a.gerador
        if a.ia: f.E["ia"] = a.ia          # vale para este filme daqui em diante
        elif f.E.get("ia"): os.environ["FILMES_IA"] = f.E["ia"]
        if a.acao == "olha": return 1 if olho.mostra(f, r[1:]) else 0
        if a.acao == "refaz": f.refaz(r[1], r[2], creditos=a.creditos)
        elif a.acao == "volta": f.volta(creditos=a.creditos)
        else: f.anda(a.direto, creditos=a.creditos)
        return 0
    except Falta as x: print(f"\nPAREI, falta a sua autorização: {x}"); return 4
    except Parou as x:          # se a mudança pedida ainda não entrou, segue valeria como sim para o que a pessoa reprovou: o certo é repetir o pedido
        de_novo = comando("segue", f.nome) if a.acao in ("novo", "segue") or f.mudou else comando(a.acao, *(f'"{v}"' if " " in v else v for v in r))
        print(f"\nPAREI: {str(x).rstrip('.')}.\nQuando puder: {de_novo}"); return 3
    finally: f and f.tr and f.tr.close()


if __name__ == "__main__": sys.exit(main())
