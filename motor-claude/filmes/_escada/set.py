"""O cenário comum dos cinco filmes da escada AL1–AL6: o cursor, a tela, os papéis, a escada, o escritório e o elenco.
Cada filme tem um atalho para este arquivo em cenas/set.py."""
import math, random
from pathlib import Path
from mundo import *; from gente import *; from coisas import *

AMARELO = (.956, .604, .008)                                                   # #FACC15 em luz linear
FONTES = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"), Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf")
DEGRAUS = (("AL1", "você faz"), ("AL2", "ela responde"), ("AL3", "fazem juntos"), ("AL4", "você confere"), ("AL5", "roda sozinha"), ("AL6", "propõe melhorar"))


def mostra(o, sim=True):
    for x in (o, *o.children_recursive): x.hide_render = not sim


def fonte(k):
    f = FONTES[k]; return bpy.data.fonts.load(str(f), check_existing=True) if f.exists() else None


def texto(s, pai=None, pos=(0, 0, 0), tam=.1, mat=None, rot=(90, 0, 0), mono=False, meio=True, grosso=.0, fundo=.002):
    """Letra de verdade na cena. Sem giro, fica em pé e de frente para -Y."""
    c = bpy.data.curves.new("texto", "FONT"); c.body = s; c.size = tam; c.align_x = "CENTER" if meio else "LEFT"; c.align_y = "CENTER" if meio else "TOP"; c.offset = grosso; c.extrude = fundo
    if f := fonte(1 if mono else 0): c.font = f
    if mat: c.materials.append(mat)
    o = bpy.data.objects.new("texto", c); o.location = pos; o.rotation_euler = [math.radians(a) for a in rot]; o.visible_shadow = False; return liga(o, pai)


# ---------- a IA ----------
class Cursor:
    """O cursor do terminal, que sai da tela e trabalha. A origem é o pé dele."""
    def __init__(s, forca=5, tam=1.0, semente=0):
        s.raiz = eixo("cursor"); s.f = forca; s.tam = tam; s.n = semente; s.m = luz_propria(AMARELO, 1.7, False); s.b = caixa((.095, .055, .175), s.m, s.raiz, (0, 0, .0875), .016); s.b.visible_shadow = False
        s.luz = lampada((0, -.09, .12), forca, (1, .70, .14), .10, s.raiz)
    def em(s, p, tomba=0.0, gira=0.0): s.raiz.location = V(p); s.raiz.rotation_euler = (0, math.radians(tomba), math.radians(gira)); return s
    def lig(s, k=1.0, t=None):
        """k = 0 some. Com t, pisca devagar como cursor de verdade."""
        q = k if t is None else k * (1 if (t + s.n * .37) % 1.1 < .72 else .22)
        s.luz.data.energy = s.f * q; s.m.node_tree.nodes["Emission"].inputs[1].default_value = .10 + 1.6 * q; e = s.tam if k > .01 else .0001; s.raiz.scale = (e, e, e); return s
    def pula(s, a, b, k, alto=.25):
        """Salto de a até b; k de 0 a 1. Estica no ar e amassa no chão."""
        k = limita(k); p = V(a).lerp(V(b), k); p.z += alto * 4 * k * (1 - k); s.em(p, 10 * math.sin(math.pi * k) * (1 if b[0] >= a[0] else -1)); v = math.sin(math.pi * k); s.b.scale = (1 - .12 * v, 1, 1 + .18 * v); return s
    def anda(s, a, b, t, ritmo=2.0, alto=.05):
        """Vai e volta entre a e b aos pulinhos."""
        k = .5 - .5 * math.cos(math.pi * t * ritmo / 2 + s.n); p = V(a).lerp(V(b), k); p.z += alto * abs(math.sin(math.pi * t * ritmo * 1.5 + s.n)); return s.em(p, 7 * math.sin(math.pi * t * ritmo / 2 + s.n))


class Tela:
    """Monitor. chat(): balões claros. terminal([...]): fundo preto, texto mono e cursor. A base fica em pos."""
    def __init__(s, pos, graus=0, tam=1.0, brilho=1.0):
        s.raiz = eixo("tela", None, pos); s.raiz.rotation_euler = (0, 0, math.radians(graus)); s.raiz.scale = (tam,) * 3; s.w, s.h = .74, .46; s.br = brilho; s.z = .40
        casco = liso((.045, .045, .05), .5); caixa((.80, .045, .52), casco, s.raiz, (0, .025, s.z), .02); caixa((.07, .05, .16), casco, s.raiz, (0, .04, .09), .01); caixa((.30, .20, .02), casco, s.raiz, (0, .03, .01), .008)
        s.vidro = luz_propria((.006, .007, .010), 1, False); caixa((s.w, .006, s.h), s.vidro, s.raiz, (0, -.002, s.z), .002); s.luz = painel_filho(s.raiz, (0, -.05, s.z), 0, .5); s.frente = -.009; s.linhas = []; s.baloes = []; s.cur = None
    def _fundo(s, cor, luz, forca): e = s.vidro.node_tree.nodes["Emission"]; e.inputs[0].default_value = (*cor, 1); e.inputs[1].default_value = s.br; s.luz.data.color = luz; s.luz.data.energy = forca * s.br
    def apaga(s): s._fundo((.004, .004, .006), (0, 0, 0), 0); return s
    def terminal(s, linhas=(), tam=.052, luz=3.0):
        """linhas = [(texto, cor, começa em t, letras por segundo)]. Depois, a cada quadro: escreve(t)."""
        s._fundo((.004, .005, .008), (1, .72, .25), luz); s.tam = tam; cores = {"eu": luz_propria(AMARELO, 1.5, False), "ela": luz_propria((.75, .80, .86), 1.0, False), "ok": luz_propria((.10, .72, .25), 1.2, False)}
        for k, (tx, c, *q) in enumerate(linhas): s.linhas.append((texto("", s.raiz, (-s.w / 2 + .035, s.frente, s.z + s.h / 2 - .04 - k * tam * 1.45), tam, cores[c], mono=True, meio=False, fundo=0), tx, q[0] if q else -9, q[1] if len(q) > 1 else 14))
        m = texto("M" * 20, None, tam=tam, mono=True, meio=False); ossos(); s.passo = m.dimensions.x / 20; bpy.data.objects.remove(m); s.cur = caixa((tam * .52, .004, tam * .92), luz_propria(AMARELO, 1.7, False), s.raiz, (0, s.frente, 0), 0); s.escreve(0); return s
    def escreve(s, t, cursor=True):
        ult, fim = 0, 0
        for k, (o, tx, ini, v) in enumerate(s.linhas):
            n = int(limita((t - ini) * v, 0, len(tx))); o.data.body = tx[:n]
            if t >= ini: ult, fim = k, n
        s.cur.location = (-s.w / 2 + .035 + s.passo * (fim + .75), s.frente, s.z + s.h / 2 - .04 - s.tam * (1.45 * ult + .50)); s.cur.hide_render = not cursor or t % 1.0 > .68; return s
    def chat(s, luz=5):
        """Conversa: os balões dela à esquerda, os meus à direita. A cada quadro: conversa(n) mostra os n primeiros."""
        s._fundo((.16, .19, .24), (.62, .78, 1), luz); m = {0: luz_propria((.60, .66, .74), 1, False), 1: luz_propria((.10, .32, .62), 1, False)}; cinza = luz_propria((.24, .28, .34), 1, False)
        for k, (q, w, n) in enumerate(((1, .30, 1), (0, .46, 3), (1, .24, 1), (0, .42, 2))):
            z = s.z + s.h / 2 - (.055, .155, .265, .355)[k]; h = .038 + .026 * n; g = eixo("balao", s.raiz, ((s.w / 2 - .03 - w / 2) * (1 if q else -1), s.frente, z)); caixa((w, .004, h), m[q], g, (0, 0, 0), .0015)
            for j in range(n): caixa((w * (.8 if j < n - 1 else .5), .002, .010), cinza if not q else m[0], g, (-w * (.05 if j < n - 1 else .20), -.004, (n - 1) * .013 - j * .026), 0)
            s.baloes.append(g)
        return s
    def conversa(s, n):
        for k, g in enumerate(s.baloes): mostra(g, k < n)
        return s
    def ponto(s, x=0.0, z=0.0, fora=.05): ossos(); return s.raiz.matrix_world @ V((x, -fora, s.z + z))


def painel_filho(pai, pos, forca, tam):
    d = bpy.data.lights.new("brilho", "AREA"); d.energy = forca; d.size = tam; o = liga(bpy.data.objects.new("brilho", d), pai); o.location = pos; o.rotation_euler = (math.radians(90), 0, 0); return o


# ---------- o trabalho ----------
class Papeis:
    """A pilha de trabalho. fluxo(k): as k primeiras folhas já passaram de a para b; `voa` = quantas ficam no ar ao mesmo tempo."""
    def __init__(s, a, b, n=30, semente=1, alto=.13, gros=.013, frente=.34, cor=(.70, .67, .60)):
        r = random.Random(semente); m = feltro(cor, var=.07, grao=30, relevo=.12); s.a, s.b, s.n, s.g, s.alto, s.frente = V(a), V(b), n, gros, alto, frente; s.L = []; risco = feltro((.20, .22, .27), relevo=0)
        for k in range(n):
            o = caixa((.215, .285, gros * .8), m, None, a, .003); [caixa((.13 - .04 * (j == 2), .010, .001), risco, o, (-.015 - .02 * (j == 2), .06 - .05 * j, gros * .42), 0) for j in range(3)]
            s.L.append((o, *[r.uniform(-1, 1) for _ in range(6)]))
        s.fluxo(0)
    def fluxo(s, k, voa=1.6):
        for j, (o, a1, a2, a3, b1, b2, b3) in enumerate(s.L):
            u = suave(limita((k - j) / voa)) if voa else float(k > j); pa = s.a + V((a1 * .014, a2 * .014, (s.n - 1 - j + .5) * s.g)); pb = s.b + V((b1 * .010, b2 * .010, (j + .5) * s.g)); p = pa.lerp(pb, u); arco = 4 * u * (1 - u); p.z += s.alto * arco * (1 + .35 * a3); p.y -= s.frente * arco * (1 + .3 * a1)
            o.location = p; o.rotation_euler = (.5 * arco * b2, .45 * arco * a2, mistura(a3 * .13, b3 * .06, u) + arco * b1 * .5)
        return s
    def folha(s, j): return s.L[j][0]


def mostra_papeis(P, sim=True): [mostra(l[0], sim) for l in P.L]


def bandeja(pos, cor=(.13, .15, .18)):
    m = feltro(cor, relevo=.25); r = eixo("bandeja", None, pos); caixa((.28, .35, .014), m, r, (0, 0, .007), .004)
    for x in (-.14, .14): caixa((.012, .35, .055), m, r, (x, 0, .028), .004)
    caixa((.28, .012, .055), m, r, (0, .17, .028), .004); return r


def teclado(pos, graus=0):
    r = eixo("teclado", None, pos); r.rotation_euler = (0, 0, math.radians(graus)); caixa((.40, .14, .018), liso((.05, .05, .055), .5), r, (0, 0, .01), .006); m = liso((.17, .17, .18), .6)
    for j in range(4):
        for k in range(11): caixa((.027, .024, .010), m, r, (-.165 + .033 * k, .045 - .030 * j, .023), .003)
    return r


def luminaria(pos, forca=16, cor=(1, .62, .30), graus=0):
    """Luminária de mesa. Devolve a luz."""
    r = eixo("luminaria", None, pos); r.rotation_euler = (0, 0, math.radians(graus)); m = liso((.10, .16, .15), .45, .3); torno([(0, 0), (.085, 0), (.085, .018), (.0, .026)], m, r, lados=24); entre((0, 0, .02), (-.03, 0, .33), .009, m, r); entre((-.03, 0, .33), (.10, -.05, .47), .009, m, r)
    c = torno([(.022, .05), (.04, .045), (.095, -.05), (.090, -.05), (.03, .035)], m, r, (.12, -.06, .46), lados=28); c.visible_shadow = False; b = bola(.030, luz_propria(cor, 6, False), r, (.12, -.06, .425), sub=2, amassa=0); b.visible_shadow = False
    l = lampada((.12, -.06, .39), forca, cor, .06, r); l["bulbo"] = b.name; return l


def acende(l, forca):
    l.data.energy = forca; bpy.data.objects[l["bulbo"]].active_material.node_tree.nodes["Emission"].inputs[1].default_value = 6 if forca > .5 else .02


class Relogio:
    """De parede, sem números: os ponteiros contam a hora."""
    def __init__(s, pos, raio=.21):
        s.raiz = eixo("relogio", None, pos); d = torno([(0, 0), (raio, 0), (raio * 1.08, .02), (raio * 1.08, .05), (0, .05)], feltro((.62, .58, .50), var=.06, relevo=.15), s.raiz, lados=40); d.rotation_euler = (math.radians(90), 0, 0); d.location.y = .02
        arg = torno([(raio, .03), (raio * 1.14, .03), (raio * 1.14, .07), (raio, .07)], feltro((.12, .08, .05)), s.raiz, lados=40); arg.rotation_euler = (math.radians(90), 0, 0); arg.location.y = .02; p = feltro((.03, .03, .035), relevo=0); s.P = []
        for k in range(12): a = math.pi / 6 * k; caixa((.012, .006, .035 if k % 3 == 0 else .018), p, s.raiz, (math.sin(a) * raio * .84, -.036, math.cos(a) * raio * .84), 0, rot=(0, a, 0))
        for c, w in ((raio * .50, .020), (raio * .76, .013)): e = eixo("ponteiro", s.raiz, (0, -.042, 0)); caixa((w, .006, c), p, e, (0, 0, c / 2 - .015), .002); s.P.append(e)
        bola(.016, p, s.raiz, (0, -.045, 0), sub=2)
    def hora(s, h): s.P[0].rotation_euler = (0, math.pi / 6 * (h % 12), 0); s.P[1].rotation_euler = (0, 2 * math.pi * (h % 1), 0); return s


class Sino:
    """Campainha de mesa: o alarme. toca(k) balança."""
    def __init__(s, pos):
        s.raiz = eixo("sino", None, pos); m = liso((.62, .36, .07), .28, .9); torno([(0, 0), (.095, 0), (.095, .02), (0, .02)], liso((.05, .04, .035), .5), s.raiz, lados=28); s.c = eixo("copa", s.raiz, (0, 0, .025)); torno([(.082, 0), (.086, .006), (.076, .035), (.045, .062), (0, .070)], m, s.c, lados=32); bola(.012, m, s.c, (0, 0, .078), sub=2)
        s.luz = lampada((0, -.05, .16), 0, (1, .25, .08), .05, s.raiz)
    def toca(s, k, t): s.c.rotation_euler = (0, math.radians(13 * k * math.sin(t * 46)), 0); s.luz.data.energy = 5 * k; return s


def xicara(pos, cor=(.55, .20, .12)):
    r = eixo("xicara", None, pos); torno([(0, .0), (.034, 0), (.043, .03), (.045, .085), (.040, .085), (.037, .02), (0, .015)], liso(cor, .35), r, lados=24); torno([(0, .072), (.040, .072)], liso((.06, .03, .015), .2), r, lados=20)
    P = [V((.043 + .026 * math.sin(a), 0, .045 + .024 * math.cos(a))) for a in (math.pi * k / 6 for k in range(7))]; [entre(a, b, .006, liso(cor, .35), r) for a, b in zip(P, P[1:])]; return r


def carimbo():
    """Origem = o cabo, por onde a mão segura."""
    r = eixo("carimbo"); m = feltro((.26, .12, .06), relevo=.2); bola(.030, m, r, (0, 0, .0), (1, 1, 1.1), sub=3); entre((0, 0, 0), (0, 0, -.07), .014, m, r); caixa((.085, .055, .028), m, r, (0, 0, -.082), .006); caixa((.080, .050, .008), liso((.02, .22, .06), .5), r, (0, 0, -.099), .002); return r


def chave(tam=1.0, pai=None):
    """Chave antiga de latão. Origem = o meio da argola; a ponta desce."""
    r = eixo("chave", pai); r.scale = (tam,) * 3; m = liso((.80, .50, .09), .25, .85); P = [V((.030 * math.cos(a), 0, .030 * math.sin(a))) for a in (2 * math.pi * k / 16 for k in range(17))]
    [entre(a, b, .0075, m, r) for a, b in zip(P, P[1:])]; entre((0, 0, -.03), (0, 0, -.15), .0075, m, r); caixa((.034, .009, .013), m, r, (.018, 0, -.140), .002); caixa((.025, .009, .013), m, r, (.014, 0, -.115), .002); return r


class Cofre:
    """A caixa das regras, com fechadura. abre(k) levanta a tampa. Origem = o meio da base."""
    def __init__(s, pos, graus=0, tam=1.0, nome="REGRAS"):
        s.raiz = eixo("cofre", None, pos); s.raiz.rotation_euler = (0, 0, math.radians(graus)); s.raiz.scale = (tam,) * 3; m = feltro((.12, .16, .22), relevo=.3); lat = liso((.70, .44, .10), .3, .85); caixa((.42, .28, .20), m, s.raiz, (0, 0, .10), .015); s.t = eixo("tampa", s.raiz, (0, .14, .20)); caixa((.43, .29, .075), m, s.t, (0, -.14, .038), .015)
        for x in (-.15, .15): caixa((.03, .012, .20), lat, s.raiz, (x, -.142, .10), .003)
        caixa((.075, .012, .085), lat, s.raiz, (0, -.145, .125), .006); caixa((.012, .006, .030), liso((.01, .01, .01), .8), s.raiz, (0, -.153, .120), 0); s.fenda = V((0, -.16, .125)); texto(nome, s.raiz, (0, -.146, .045), .056, luz_propria(AMARELO, .9, False))
    def abre(s, k): s.t.rotation_euler = (math.radians(-68 * k), 0, 0); return s
    def ponto(s): ossos(); return s.raiz.matrix_world @ s.fenda


# ---------- o escritório ----------
TAMPO = .765; ENTRADA, SAIDA = V((-1.02, .02, TAMPO)), V((1.10, -.10, TAMPO + .014)); LUGAR = (-.36, .50, 14); PALCO = V((.0, -.27, TAMPO))      # onde ficam a pilha, a bandeja do pronto, quem trabalha e o cursor
CAMERA_MESA = dict(pos=(.05, -3.05, 1.62), alvo=(.04, .10, 1.02), lente=36, abertura=4.5, foco=(-.1, .15, 1.1))


class Escritorio:
    """Mesa larga de frente para a câmera: pilha à esquerda, pessoa atrás, tela à direita virada para os dois, bandeja do pronto na ponta."""
    def __init__(s, hora="noite", parede=(.20, .25, .28), n=30, semente=1, tela=True, relogio=True, lampada_=11, dia=False, bandeja_=True):
        ceu(hora, estrelas=1 if hora == "noite" else 0, luz=.40 if not dia else .7); nevoa((.03, .035, .05) if not dia else (.4, .4, .4), 50, 90, .1); s.dia = dia
        sala(5.6, 4.2, 2.7, parede=parede, piso=(.17, .12, .085), janela=(-1.55, 1.60)); mesa((0, .08, 0), (2.75, .95, .74), (.24, .15, .09)); s.luz = luminaria((-.76, .40, TAMPO), lampada_, graus=20)
        s.papeis = Papeis(ENTRADA, SAIDA, n, semente) if n else None; bandeja((1.10, -.10, TAMPO)) if bandeja_ else None; s.tela = Tela((.47, .16, TAMPO), -36) if tela else None; s.teclado = teclado((-.06, -.02, TAMPO), 8); s.relogio = Relogio((.40, 2.02, 2.02)) if relogio else None; cadeira((LUGAR[0], .62, 0), 12, (.12, .10, .09))
        painel((-1.4, -3.4, 2.7), (0, 0, .9), 120 if dia else 62, 2.2, (1, .92, .82) if dia else (.66, .76, 1)); s.contra = painel((2.0, 1.5, 2.4), (-.2, .3, 1.1), 55 if dia else 34, 1.2, (1, .82, .60))
        if dia: painel((-1.55, 1.9, 2.0), (-.2, -.2, .9), 90, 1.0, (1, .90, .74))
        for k, (c, h) in enumerate((((.36, .12, .09), .25), ((.12, .22, .24), .29), ((.40, .30, .12), .23), ((.16, .20, .13), .27), ((.30, .28, .25), .24))): caixa((.055, .19, h), feltro(c, relevo=.2), None, (1.62 + .062 * k, 1.85, 1.43 + h / 2), .006)
        tabua((.62, .26, .04), MADEIRA, None, (1.75, 1.88, 1.41))
    def senta(s, p, lugar=LUGAR): p.em(lugar[0], lugar[1], 0, lugar[2]); p.senta(.50); return p


def digita(p, t, k=1.0, x=-.06, y=-.03):
    """As duas mãos no teclado, um dedo de cada vez."""
    for d, s, f in (("d", -1, 0), ("e", 1, 1.7)): p.mao(d, (x + s * .10 + .012 * math.sin(t * 9 + f), y + .02, TAMPO + .058 + .022 * k * max(0, math.sin(t * 17 + f * 2))), cotovelo=(.7, .3, -.6))


def respira(t, s=0): return .5 * math.sin(t * 1.5 + s)


# câmeras do escritório
CAMERA_PERTO = dict(pos=(.02, -2.30, 1.52), alvo=(.03, .20, 1.10), lente=40, abertura=3.5, foco=(-.30, .35, 1.2))      # a pessoa e a tela
CAMERA_TELA = dict(pos=(-.10, -.80, 1.24), alvo=(.455, .16, 1.13), lente=38, abertura=5.0, foco=(.47, .16, 1.16))        # a tela enche o quadro
CARIMBA = V((-.16, -.12, TAMPO))                                                                                        # onde ele confere


def confere(p, c, t, ini=0.0, ritmo=1.0):
    """A mão direita bate o carimbo em CARIMBA, uma vez por `ritmo` segundos. Devolve quantas já bateu."""
    f = max(0, t - ini) / ritmo; q = f % 1; b = 1 - rampa(q, .30, .46) + rampa(q, .56, .85); p.mao("d", CARIMBA + V((0, 0, .135 + .20 * limita(b))), cotovelo=(.8, .3, -.5)); c.location = p.ponto_mao("d") + V((0, 0, -.012)); return f


class Revisao:
    """O AL4: o cursor traz a folha pronta, a pessoa carimba, a folha vai para a bandeja. Uma por batida."""
    def __init__(s, p, x=0.0, n=9, luz=4, saida=None):
        d = V((x, 0, 0)); s.d = d; s.p, s.n, s.k, s.c = p, n, carimbo(), Cursor(luz); s.A = Papeis(V((-.72, -.14, TAMPO)) + d, CARIMBA + d, n, 3); s.B = Papeis(CARIMBA + d, saida or SAIDA + d, n, 5, alto=.24, frente=.26)
    def anda(s, t, ini=.1, ritmo=1.0):
        f = max(0, t - ini) / ritmo; n = int(f); q = f % 1; b = 1 - rampa(q, .38, .50) + rampa(q, .56, .74); s.p.mao("d", CARIMBA + s.d + V((0, 0, .135 + .20 * limita(b))), cotovelo=(.8, .3, -.5)); s.k.location = s.p.ponto_mao("d") + V((0, 0, -.012)); a, m = V((-.72, -.14, TAMPO)) + s.d, CARIMBA + s.d
        for j in range(s.n):
            o = s.A.folha(j); u = rampa(q, .0, .34) if j == n else 0; o.hide_render = j < n or (j == n and q > .62); o.location = V((a.x, a.y, TAMPO + .013 * (s.n - j) + .006)).lerp(m + V((0, 0, .008)), u) + V((0, 0, .10 * u * (1 - u))); o.rotation_euler = (0, 0, .1 * math.sin(j * 5) * (1 - u)); s.B.folha(j).hide_render = j > n or (j == n and q <= .62)
        s.B.fluxo(n + limita((q - .62) / .38) if q > .62 else n, voa=1); s.c.lig(1).em(a.lerp(m, rampa(q, 0, .34) - rampa(q, .5, .95)) + V((-.02, -.21, .04 * abs(math.sin(2 * math.pi * q)))), 6 * math.sin(2 * math.pi * q))


class Copia:
    """O AL2: lê na tela e copia no papel. Uma volta a cada 2,4 s."""
    def __init__(s, p, tela, x=0.0):
        s.p, s.tela, s.x = p, tela, x; caixa((.215, .285, .006), feltro((.70, .67, .60), var=.07, relevo=.12), None, (x - .26, -.13, TAMPO + .006), .002); s.l = eixo("lapis"); entre((0, 0, 0), (.03, .07, .14), .008, feltro((.60, .10, .05)), s.l)
    def anda(s, t, triste=.4, fase=0.0):
        q = ((t + fase) % 2.4) / 2.4; r = rampa(q, .38, .50) - rampa(q, .90, 1.0); w = V((s.x - .30 + .03 * math.sin(t * 9) * (r > .8), -.12, TAMPO + .012)); s.l.location = w; s.p.corpo_(frente=10); s.p.mao("d", w + V((0, .03, .085)), cotovelo=(.8, .3, -.5)).mao("e", (s.x - .06, -.02, TAMPO + .055)); s.p.olha(s.tela.ponto().lerp(w, r)).pisca_em((t + fase) % 2.4, 1.0, 2.25, triste=triste)


def vai_embora(p, t, ini=.6, fim=-1.75, lugar=LUGAR, volta=-78):
    """Levanta da cadeira e sai pela esquerda."""
    k = rampa(t, ini, ini + 1); an = limita((t - ini - 1.1) / 3.0); g = 84 * (1 - k); p.em(mistura(lugar[0], fim, an), mistura(lugar[1], .74, k), 0, mistura(lugar[2], volta, rampa(t, ini + .7, ini + 1.3)))
    if an > 0: p.passo(an * 1.7, .8 if an < 1 else 0)
    else: p.pose_pernas((g, g), (g, g)); p.corpo.location.z = (.50 - p.quadril + .06) * (1 - k)
    p.corpo_(frente=16 * math.sin(math.pi * k)); p.mao("d", None).mao("e", (lugar[0] + .16, .15, TAMPO + .05) if k < .6 else None)


def ideia(pai=None):
    """A folha azul: a proposta de melhoria."""
    r = eixo("ideia", pai); caixa((.30, .22, .008), feltro((.06, .20, .46), var=.06, relevo=.1), r, (0, 0, 0), .003); m = luz_propria((.75, .86, 1), .9, False)
    for x, y in ((-.095, .04), (0, -.035), (.095, .04)): torno([(.022, 0), (.026, .002), (.022, .004)], m, r, (x, y, .003), lados=20)
    for a, b in (((-.075, .025), (-.02, -.02)), ((.02, -.02), (.075, .025))): entre((*a, .005), (*b, .005), .0025, m, r)
    return r


# ---------- a escada ----------
LARG, SUBIDA, BASE = 1.32, .40, .92
def degrau(i): return V(((i - 3.5) * LARG, .55, BASE + SUBIDA * (i - 1)))        # onde se pisa no degrau i, de 1 a 6


class Escada:
    """Seis degraus largos de madeira com o nome de cada um na frente. luz([k1..k6]) acende."""
    def __init__(s, estrelas=1):
        ceu("noite", estrelas=estrelas, luz=.55); nevoa((.012, .018, .04), 14, 60, .92); s.D = []; caixa((60, 40, .1), feltro((.05, .065, .10), grao=9), None, (0, 8, -.05), 0)
        for i, (n, q) in enumerate(DEGRAUS, 1):
            h = BASE + SUBIDA * (i - 1); x = (i - 3.5) * LARG; tabua((LARG - .03, 1.5, h - .05), (.17, .115, .08), None, (x, .75, (h - .05) / 2), semente=i); tabua((LARG + .02, 1.6, .06), (.30, .20, .12), None, (x, .72, h - .03), semente=i + 9)
            ma, mb = luz_propria(AMARELO, .3, False), luz_propria((.85, .87, .92), .3, False); texto(n, None, (x, -.015, h - .32), .40, ma, fundo=.012); texto(q, None, (x, -.015, h - .68), .205, mb, fundo=.004); f = caixa((LARG - .06, .03, .022), ma, None, (x, -.09, h - .03), .005); l = lampada((x, -.55, h - .05), 0, (1, .68, .20), .25); s.D.append((ma, mb, l))
        painel((-3.5, -7, 5.5), (0, 0, 1.8), 330, 4, (.62, .72, 1)); painel((4.5, 5, 6), (0, .5, 2.2), 420, 3, (1, .80, .55))
    def luz(s, K):
        for (a, b, l), k in zip(s.D, K): a.node_tree.nodes["Emission"].inputs[1].default_value = .10 + 1.35 * k; b.node_tree.nodes["Emission"].inputs[1].default_value = .10 + .95 * k; l.data.energy = 26 * k
        return s


CAMERA_ESCADA = dict(pos=(0, -12.6, 2.45), alvo=(0, .4, 2.27), lente=48)                          # sobra chão embaixo para a frase
def olha_escada(k=0.0): z = V(CAMERA_ESCADA['pos']); camera((z.x, z.y + k, z.z), CAMERA_ESCADA['alvo'], CAMERA_ESCADA['lente'])


def sobe(p, i, k, y=.55, de=None):
    """Do degrau i para o i+1; k de 0 a 1. Anda até a beira, sobe e chega ao meio."""
    a, b = degrau(i), degrau(i + 1); k = limita(k); q = suave(limita((k - .28) / .40)); p.em(mistura(a.x, b.x, k), y, mistura(a.z, b.z, q), 70 if 0 < k < 1 else 28); p.passo(k * 1.1, 1.0 if 0 < k < 1 else 0); return p


# ---------- a mesa do jantar ----------
class Jantar:
    """Janto em Casa: mesa posta para dois, um lustre baixo e a janela da noite. Lugar da filha à esquerda, do pai à direita."""
    FILHA, PAI = (-.80, .32, 38), (.80, .32, -38)
    def __init__(s):
        ceu("noite", estrelas=1, luz=.45); nevoa((.05, .035, .025), 50, 90, .1); sala(5.0, 4.0, 2.7, parede=(.40, .27, .18), janela=(0, 1.65)); mesa((0, 0, 0), (1.9, .95, .74), (.28, .17, .10)); entre((0, .05, 2.7), (0, .05, 1.98), .008, feltro((.03, .03, .03))); c = torno([(.03, .16), (.06, .15), (.20, 0), (.195, 0), (.05, .13)], liso((.60, .22, .07), .45), None, (0, .05, 1.84), lados=32); c.visible_shadow = False
        b = bola(.045, luz_propria((1, .66, .32), 5, False), None, (0, .05, 1.86), sub=2, amassa=0); b.visible_shadow = False; s.l = lampada((0, .05, 1.78), 48, (1, .64, .32), .10); painel((-.6, -3.4, 2.2), (0, 0, .9), 60, 2.0, (1, .80, .62)); painel((0, 1.6, 2.4), (0, 0, 1), 26, 1, (.6, .72, 1)); s.vapor = []
        for x in (-.52, .52):
            torno([(0, .0), (.09, 0), (.145, .022), (.14, .026), (.085, .008), (0, .008)], liso((.72, .69, .62), .3), None, (x, -.02, .765), lados=32); bola(.07, feltro((.62, .40, .10)), None, (x - .02, -.02, .785), (1, .9, .42), semente=2); bola(.045, feltro((.10, .24, .06)), None, (x + .055, .01, .785), (1, 1, .6), semente=3); entre((x + .18, -.09, .77), (x + .18, .07, .77), .006, liso((.5, .5, .5), .3, .8))
        torno([(0, 0), (.085, 0), (.11, .06), (.10, .13), (.03, .16), (0, .165)], liso((.10, .22, .26), .4), None, (0, .33, .765), lados=30)
        for x, y, g in (s.FILHA, s.PAI): cadeira((x, y + .06, 0), g, (.20, .12, .07))
        tabua((.7, .05, .5), (.20, .13, .08), None, (-1.75, 1.97, 1.70)); caixa((.6, .02, .4), feltro((.16, .28, .30)), None, (-1.75, 1.94, 1.70), .003)


CAMERA_JANTAR = dict(pos=(0, -2.95, 1.55), alvo=(0, .10, 1.10), lente=35, abertura=5.0, foco=(0, .2, 1.1))                # C01 = C09


# ---------- as duas salas ----------
class DuasSalas:
    """Duas Janelas: a casa cortada ao meio. Rui à esquerda, Nina à direita; o mesmo trabalho e a placa do degrau na parede."""
    X = (-1.55, 1.55)
    def __init__(s, telas=("chat", "chat"), n=26, pedidos=(), escura=None):
        ceu("noite", estrelas=1, luz=.40); nevoa((.03, .035, .05), 50, 90, .1); caixa((40, .1, 20), feltro((.03, .04, .075)), None, (0, 6, 5), 0); s.S = []; escuro = feltro((.14, .10, .075), var=.25)
        caixa((6.5, 3.6, .30), escuro, None, (0, .9, -.17), .02); caixa((6.5, 3.6, .22), feltro((.20, .085, .06), var=.25, grao=9), None, (0, .9, 2.72), .03)
        for x in (-3.10, 0, 3.10): caixa((.16, 3.4, 2.62), escuro, None, (x, .9, 1.30), .015)
        for j, x in enumerate(s.X):
            caixa((2.96, .1, 2.6), feltro([q * (.22 if j == escura else 1) for q in ((.23, .22, .16), (.17, .22, .32))[j]], var=.15, grao=5, relevo=.3), None, (x, 1.75, 1.3), .01); mesa((x, .1, 0), (2.45, .90, .74), (.24, .15, .09)); l = luminaria((x - .74, .36, TAMPO), 11, graus=20); a, b = V((x - .98, .02, TAMPO)), V((x + .98, -.10, TAMPO + .014)); bandeja((x + .98, -.10, TAMPO)); P = Papeis(a, b, n, 2); T = Tela((x + .46, .18, TAMPO), -34)
            T.chat() if telas[j] == "chat" else T.terminal(pedidos); teclado((x - .06, -.02, TAMPO), 8); tabua((.62, .04, .34), (.26, .17, .10), None, (x + .15, 1.68, 2.02)); m = luz_propria(AMARELO, 1.1, False); pl = {k: texto(f"AL{k}", None, (x + .15, 1.655, 2.02), .20, m) for k in range(1, 7)}; cadeira((x - .36, .64, 0), 12, (.12, .10, .09)); teto = lampada((x, .3, 2.35), 44, (1, .82, .62), .3); s.S.append(dict(x=x, luz=l, papeis=P, tela=T, placa=pl, teto=teto))
        painel((-2.5, -5.5, 3.2), (0, 0, 1), 270, 3, (.74, .80, 1), sombra=False)
    def placa(s, j, k):
        for i, o in s.S[j]["placa"].items(): o.hide_render = i != k
    def senta(s, p, j): p.em(s.X[j] - .36, .50, 0, 14); p.senta(.50); return p
    def digita(s, p, j, t, k=1.0): digita(p, t, k, x=s.X[j] - .06)
    def palco(s, j, dx=0.0): return V((s.X[j] + dx, -.24, TAMPO))


CAMERA_CASA = dict(pos=(0, -6.75, 1.72), alvo=(0, .2, 1.20), lente=40)
def camera_sala(j): x = DuasSalas.X[j]; return dict(pos=(x + .02, -2.55, 1.52), alvo=(x + .03, .20, 1.08), lente=38, abertura=3.8, foco=(x - .3, .35, 1.2))


# ---------- o elenco ----------
def oculos(p, cor=(.05, .04, .035)):
    R = p.R; m = liso(cor, .3, .3); y, z = -R * 1.03, R * 1.02; A = [2 * math.pi * k / 18 for k in range(19)]
    for x in (-1, 1): [entre((x * R * .36 + R * .26 * math.cos(a), y, z + R * .26 * math.sin(a)), (x * R * .36 + R * .26 * math.cos(b), y, z + R * .26 * math.sin(b)), R * .020, m, p.cabeca, amassa=0) for a, b in zip(A, A[1:])]; entre((x * R * .62, y, z), (x * R * .97, 0, z + R * .02), R * .018, m, p.cabeca)
    entre((-R * .10, y, z + R * .03), (R * .10, y, z + R * .03), R * .020, m, p.cabeca)


def pessoa(altura, **k): return Pessoa(altura, **{"chapeu": None, "roupa": "camisa", "calca": (.10, .12, .17), "bota": (.05, .04, .04), **k})
def lia(): return pessoa(1.66, pele=(.42, .235, .145), cor_roupa=(.50, .16, .09), corte="coque", cabelo=(.035, .022, .018), semente=3)                     # Seis Degraus: blusa cor de telha
def osvaldo(): p = pessoa(1.72, pele=(.62, .38, .26), cor_roupa=(.13, .22, .30), roupa="casaco", faixa=(.40, .38, .34), cabelo=(.50, .49, .47), bigode=(.50, .49, .47), semente=5); oculos(p); return p
def rui(): return pessoa(1.76, pele=(.58, .34, .22), cor_roupa=(.17, .27, .16), cabelo=(.06, .035, .02), barba=(.06, .035, .02), semente=6)               # Duas Janelas, à esquerda: camisa verde
def nina(): return pessoa(1.64, pele=(.36, .19, .115), cor_roupa=(.20, .24, .48), corte="coque", cabelo=(.02, .014, .012), semente=7)                    # Duas Janelas, à direita: blusa azul
def caio(): return pessoa(1.78, pele=(.48, .27, .17), cor_roupa=(.42, .36, .27), cabelo=(.03, .02, .016), semente=8)                                       # Janto em Casa: o pai
def bia(): return pessoa(1.26, pele=(.48, .27, .17), cor_roupa=(.52, .20, .22), corte="coque", cabelo=(.03, .02, .016), crianca=True, semente=9)
def cida(): p = pessoa(1.62, pele=(.52, .30, .19), cor_roupa=(.30, .13, .24), roupa="casaco", faixa=(.45, .38, .34), corte="coque", cabelo=(.62, .60, .58), semente=10); oculos(p); return p      # A Chave
def teo(): return pessoa(1.58, pele=(.38, .21, .13), cor_roupa=(.52, .38, .10), cabelo=(.025, .016, .013), semente=11)                                    # o aprendiz
