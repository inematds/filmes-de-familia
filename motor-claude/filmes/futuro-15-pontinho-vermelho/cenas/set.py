"""O futuro em feltro: elenco, máquinas e lugares dos cinco filmes futuro-*. Um arquivo só: os outros quatro filmes têm um link para ele."""
import math
from mundo import *; from gente import *; from bichos import *; from coisas import *

PRETO = (.03, .022, .02)


TOUCA_C = (0, .15, 1.09)


def touca(p, mat, raios=(1.07, 1.07, 1.09), testa=1.58, cai=.52, semente=0):
    """Casca sobre a cabeça, cortada num plano que desce da testa até a nuca: deixa o rosto e as orelhas livres."""
    R = p.R; c = V(TOUCA_C) * R; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1)
    for v in bm.verts: v.co = V([v.co[i] * raios[i] * R for i in range(3)])
    irregular(bm, .015 * R, 1.6 / R, semente)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-5, plane_co=V((0, -.8 * R, testa * R)) - c, plane_no=V((0, cai, 1)).normalized(), clear_inner=True)
    o = malha("touca", bm, mat, p.cabeca, c); md = o.modifiers.new("grosso", "SOLIDIFY"); md.thickness = .05 * R; md.offset = 0; return o


def dois_coques(p):
    R = p.R; m = feltro(PRETO); h = touca(p, m, semente=6); pelo(h, 7000, R * .07, m, .0024, .5)
    for x in (-1, 1): q = bola(R * .42, m, p.cabeca, (x * R * .66, R * .14, R * 2.02), semente=7 + x, amassa=.05); pelo(q, 2200, R * .10, m, .0026, .7)


def mostra(o, sim=True):
    """Mostra ou esconde um objeto e tudo o que está preso nele. Pode ser chamada dentro de quadro(t)."""
    for q in (o, *o.children_recursive): q.hide_render = not sim
    return o


def aro(raio, gros, mat, pai=None, pos=(0, 0, 0), rot=(0, 0, 0), lados=36):
    """Anel deitado (eixo z). Com rot=(pi/2, 0, 0) fica em pé, de frente para -Y."""
    P = [(raio + gros * math.cos(2 * math.pi * k / 8), gros * math.sin(2 * math.pi * k / 8)) for k in range(9)]
    o = torno(P, mat, pai, pos, lados=lados, nome="aro"); o.rotation_euler = rot; return o


def deitado(p, x, y, z=.175, graus=0):
    """Deita de costas. (x, y) = os pés; com graus=0 a cabeça aponta para +X, o rosto para cima e a mão "e" fica do lado da câmera.
    Use no lugar de em()."""
    p.em(x, y, z, graus); M = Matrix(((0, 0, 1), (-1, 0, 0), (0, -1, 0))); p.raiz.rotation_euler = (Matrix.Rotation(math.radians(graus), 3, "Z") @ M).to_euler(); return p


class Saia:
    """Saia de torno presa no quadril. sentada(True) troca pela forma de quem está sentado ou agachado."""
    def __init__(s, p, cor, comp=.44, barra=.35, cintura=.205, pregas=12):
        m = feltro(cor); N = 10; s.r = lambda z: mistura(cintura, barra, limita(-z / comp) ** .8); P = [(cintura * .97, .05)] + [(s.r(-comp * k / N), -comp * k / N) for k in range(N + 1)]
        P += [(barra - .018, -comp + .004), (mistura(cintura, barra, .5) - .02, -comp * .5)]; s.pe = o = torno(P, m, p.corpo, (0, 0, p.quadril), lados=72, esc=(1, .88), amassa=.008, nome="saia")
        for v in o.data.vertices: k = 1 + .045 * limita(-v.co.z / comp) * math.cos(pregas * math.atan2(v.co.y, v.co.x)); v.co.x *= k; v.co.y *= k
        o.data.update(); pelo(o, 16000, .016, m, .0024, .7)
        s.sent = bola(1, m, p.corpo, (0, -.17, p.quadril - .015), (.29, .37, .165), sub=4, amassa=.012, nome="saia_sentada"); pelo(s.sent, 11000, .016, m, .0024, .7); s.sentada(False)
    def sentada(s, sim=True): mostra(s.pe, not sim); mostra(s.sent, sim); return s


def cabelo_crespo(p, cor):
    R = p.R; m = feltro(cor, var=.1); N = 46
    for k in range(N):
        nz = 1 - 2 * (k + .5) / N; r = math.sqrt(1 - nz * nz); a = k * 2.39996; nx, ny = r * math.cos(a), r * math.sin(a)
        if nz < -.15 or ny < -.62 or (ny < -.12 and nz < .60): continue
        b = bola(R * .33, m, p.cabeca, (nx * R * 1.02, R * .10 + ny * R * 1.0, R * 1.02 + nz * R * 1.08), sub=2, amassa=.08, semente=k); pelo(b, 650, .030, m, .0032, 1.0, cacho=.008, semente=k + 1)

# ====================================================================
# Daqui para baixo: o futuro
# ====================================================================
MORENA, CLARA, PRETA = (.44, .25, .155), (.66, .40, .27), (.24, .125, .08)
PRETO, GRISALHO, BRANCO = (.03, .022, .02), (.30, .285, .27), (.80, .78, .74)
AZUL_LUZ, AMBAR = (.22, .58, 1.0), (1.0, .55, .14)
CEUS.update(cidade=((.012, .016, .045), (.05, .045, .12), (.26, .14, .26), .8), aurora=((.16, .26, .50), (.70, .48, .42), (1.0, .66, .34), .75),
            marte=((.30, .17, .10), (.55, .30, .17), (.80, .48, .28), .8), marte_poente=((.13, .085, .07), (.27, .20, .20), (.26, .42, .70), .7), marte_noite=((.010, .009, .016), (.035, .022, .026), (.10, .050, .042), .75))


def pessoa(altura, pele=MORENA, saia=None, **k):
    p = Pessoa(altura, pele=pele, **{"chapeu": None, "roupa": "camisa", "cabelo": PRETO, **k}); p.saia = Saia(p, saia) if saia else None; return p


def senta_em(p, x, y, topo, graus=0):
    """Senta num assento de altura topo. Vale por em() e senta()."""
    p.em(x, y, topo - .45 * p.k, graus).senta(.45)
    if p.saia: p.saia.sentada(True)
    return p


def sorriso(p, k=1.0):
    """Dois cantinhos na boca. Chame uma vez; devolve f(k) para animar."""
    R = p.R; m = feltro([.20, .09, .06]); L = [(capsula(R * .022, R * .15, m, p.cabeca, R * .014, amassa=0), x) for x in (-1, 1)]
    def f(k):
        for o, x in L: aponta(o, V((x * R * .09, -R * .905, R * (.44 if p.crianca else .40)))
                              , V((x * R * .24, -R * .86, R * ((.44 if p.crianca else .40) + .11 * k)))); o.scale = (1, 1, max(.02, k))
    f(k); return f


def bone(cor=(.62, .40, .05), R=.158, pai=None):
    """Boné: a origem é o centro da base da copa."""
    r = eixo("bone", pai); m = feltro(cor, relevo=.25); c = torno([(.0, R * .78), (R * .5, R * .74), (R * .9, R * .48), (R * 1.08, R * .1), (R * 1.09, -R * .12), (R * 1.03, -R * .12)], m, r, lados=36, amassa=.006); pelo(c, 5000, .008, m, .002)
    b = bola(1, m, r, (0, -R * 1.18, -R * .02), (R * .78, R * .72, R * .07), amassa=.01); pelo(b, 1500, .006, m, .002); return r


def veste_bone(p, b): R = p.R; b.parent = p.cabeca; b.location = (0, R * .06, R * 1.42); b.rotation_euler = (math.radians(-4), 0, 0); return b


# ---------- o elenco ----------
def pai28(chapeu=True):
    p = pessoa(1.76, roupa="casaco", cor_roupa=(.07, .14, .30), faixa=(.05, .10, .22), calca=(.06, .115, .25), bigode=PRETO, semente=1); p.bone = bone()
    veste_bone(p, p.bone) if chapeu else setattr(p.bone, 'location', (0, 0, -9))
    return p
def filho28(): return pessoa(1.18, crianca=True, cor_roupa=(.52, .62, .66), calca=(.42, .52, .56), bota=MORENA, semente=2)
def mae28(): return pessoa(1.64, saia=(.13, .25, .17), cor_roupa=(.15, .28, .19), corte="coque", semente=3)

def avo31(sentada=False): p = pessoa(1.54, CLARA, saia=(.24, .13, .27), roupa="casaco", cor_roupa=(.30, .16, .33), faixa=(.20, .10, .22), cabelo=BRANCO, corte="coque", semente=4); return p
def neta31(maior=False):
    p = pessoa(1.36 if maior else 1.16, CLARA, crianca=True, cor_roupa=(.70, .47, .10) if not maior else (.16, .36, .36), calca=(.62, .42, .10), bota=CLARA, corte="nenhum", saia=(.12, .27, .27) if maior else None, semente=5); dois_coques(p); return p

def mae36(): return pessoa(1.66, saia=(.27, .28, .31), cor_roupa=(.33, .34, .37), corte="coque", semente=6)
def filha36(): p = pessoa(1.16, crianca=True, roupa="casaco", cor_roupa=(.78, .50, .05), faixa=(.60, .38, .05), calca=(.16, .17, .22), corte="nenhum", semente=7); dois_coques(p); return p
def pai36(): return pessoa(1.76, roupa="casaco", cor_roupa=(.17, .19, .24), calca=(.10, .11, .14), barba=PRETO, semente=8)

def pai41(idade=1): c = {1: PRETO, 2: GRISALHO, 3: BRANCO}[idade]; return Pessoa({1: 1.76, 2: 1.75, 3: 1.70}[idade], cabelo=c, bigode=c, semente=1)
def filha41(): p = pessoa(1.12, crianca=True, roupa="casaco", cor_roupa=(.80, .52, .05), faixa=(.55, .34, .04), calca=(.12, .14, .22), corte="nenhum", semente=9); dois_coques(p); return p
def astronauta(capacete=True):
    p = pessoa(1.68, roupa="casaco", cor_roupa=(.72, .73, .74), faixa=(.85, .52, .04), calca=(.66, .67, .69), bota=(.80, .48, .04), corte="nenhum", semente=9); dois_coques(p); m = feltro((.60, .61, .63), var=.08, relevo=.2)
    caixa((.34, .17, .44), m, p.tronco, (0, .25, .36), .05, .006); [bola(.020, luz_propria(c, 2.5), p.tronco, (x, -.175, .40), sub=2, amassa=0) for x, c in ((-.10, AMBAR), (-.04, AZUL_LUZ))]
    p.cap = elmo(p.cabeca, p.R) if capacete else None; return p


def elmo(pai=None, R=.158):
    r = eixo("elmo", pai, (0, .01, R * 1.02)); v = bola(R * 1.62, vidro((.75, .88, 1), .10), r, sub=4, amassa=0); v.visible_shadow = False; m = feltro((.70, .71, .73), var=.06, relevo=.15)
    aro(R * 1.12, R * .16, m, r, (0, 0, -R * 1.18)); c = torno([(R * 1.66, -R * .25), (R * 1.70, 0), (R * 1.66, R * .25)], m, r, lados=48); c.rotation_euler = (math.radians(90 - 14), 0, 0); c.location = (0, R * .55, 0); c.scale = (.93, .93, 1); return r


def avo46(idade=1):
    c = (BRANCO if idade > 1 else (.60, .58, .55)); return pessoa({1: 1.70, 2: 1.64, 3: 1.60}[idade], CLARA, roupa="casaco", cor_roupa=(.32, .06, .08), faixa=(.60, .55, .46), calca=(.13, .11, .11), cabelo=c, barba=c, bigode=c, chapeu="boina", cor_chapeu=(.16, .11, .08), semente=10)
def neto46(idade=1):
    a, q = {1: (1.08, dict(crianca=True)), 2: (1.36, dict(crianca=True)), 3: (1.72, dict()), 4: (1.76, dict(barba=PRETO, roupa="casaco", faixa=(.10, .20, .12)))}[idade]; p = pessoa(a, **{"cor_roupa": (.12, .33, .17), "calca": (.15, .14, .16), "corte": "nenhum", "semente": 11, **q}); cabelo_crespo(p, PRETO); return p
def bisneta(): p = pessoa(.88, crianca=True, cor_roupa=(.85, .58, .06), saia=(.85, .58, .06), corte="nenhum", semente=12); dois_coques(p); return p


# ---------- as máquinas ----------
def dobra(a, b, o, alvo, la, lb, polo, frente=None):
    """Dois pedaços a e b do ponto o até o alvo, com o cotovelo para o lado de polo. Tudo no espaço do pai deles."""
    o, v = V(o), V(alvo) - V(o); L = limita(v.length, abs(la - lb) + .02, la + lb - .004); u = v.normalized(); h = (la ** 2 - lb ** 2 + L * L) / (2 * L); q = V(polo); q = (q - u * q.dot(u)).normalized(); c = o + u * h + q * math.sqrt(max(0, la ** 2 - h * h)); f = o + u * L; aponta(a, o, c); aponta(b, c, f); return c, f


class Robo:
    """Robô da casa: corpo de ovo, visor escuro, dois olhos de luz. Desliza. Olha para -Y com graus=0. Mesma conversa da Pessoa: em, mao, ponto_mao, olha."""
    def __init__(s, alto=1.18, cor=(.74, .73, .70), olho=AMBAR, detalhe=(.86, .50, .08), semente=1):
        s.k = alto / 1.18; s.raiz = r = eixo("robo"); r.scale = (s.k,) * 3; m, md, pr = feltro(cor, var=.05, relevo=.16, grao=50), feltro(detalhe, var=.1, relevo=.2), liso((.012, .013, .018), .12)
        torno([(.0, .03), (.17, .03), (.20, .07), (.19, .12), (.0, .13)], feltro((.12, .12, .13), relevo=.2), r, lados=32); s.tronco = eixo("tronco", r)
        c = torno([(.0, .13), (.13, .135), (.215, .22), (.245, .36), (.235, .50), (.19, .63), (.12, .71), (.07, .735), (.0, .74)], m, s.tronco, lados=44, esc=(1, .88), amassa=.004); pelo(c, 9000, .007, m, .0018, .5)
        torno([(.243, .315), (.252, .32), (.252, .345), (.243, .35)], md, s.tronco, lados=44, esc=(1, .88)); s.mp = luz_propria(olho, 5); s.peito = bola(.030, s.mp, s.tronco, (0, -.205, .52), (1, .5, 1), sub=3, amassa=0)
        s.cabeca = eixo("cabeca", s.tronco, (0, 0, .74)); c = bola(1, m, s.cabeca, (0, 0, .19), (.235, .20, .185), sub=4, amassa=.004); pelo(c, 7000, .007, m, .0018, .5); bola(1, pr, s.cabeca, (0, -.055, .19), (.195, .165, .135), sub=4, amassa=0)
        s.mo = luz_propria(olho, 9); s.olhos = [bola(.034, s.mo, s.cabeca, (x, -.212, .20), (.85, .35, 1.15), sub=3, amassa=0) for x in (-.075, .075)]; s.luz = lampada((0, -.34, .20), 3.2, olho, .08, s.cabeca)
        for x in (-1, 1): bola(.045, md, s.cabeca, (x * .235, 0, .19), (.5, 1, 1), sub=3)
        s.b = {}
        for d, x in (("d", -1), ("e", 1)):
            bola(.062, md, s.tronco, (x * .235, 0, .57), sub=3); a, b = capsula(.042, .32, m, s.tronco, .038), capsula(.038, .27, m, s.tronco, .034); h = eixo("mao", s.tronco); bola(.058, md, h, (0, 0, 0), (1, .8, 1.1), sub=3); s.b[d] = (a, b, h, x); s.mao(d, None)
        s.graus = 0
    def em(s, x, y, z=0.0, graus=0.0): s.raiz.location = (x, y, z); s.graus = graus; s.raiz.rotation_euler = (0, 0, math.radians(graus)); return s
    def mao(s, d, ponto, polo=(.6, .3, -.8)):
        a, b, h, x = s.b[d]; o = V((x * .245, 0, .57))
        if ponto is None: alvo = o + V((x * .06, -.03, -.40))
        elif ponto[0] == "t": alvo = V(ponto[1:])
        else: ossos(); alvo = s.tronco.matrix_world.inverted() @ V(ponto)
        h.location = dobra(a, b, o, alvo, .32, .31, (x * polo[0], polo[1], polo[2]))[1]; return s
    def corpo_(s, frente=0.0): s.tronco.rotation_euler = (math.radians(frente), 0, 0); return s
    def ponto_mao(s, d): ossos(); return s.b[d][2].matrix_world.translation.copy()
    def olha(s, ponto=None, lado=0.0, cima=0.0, tomba=0.0):
        if ponto is not None: ossos(); p = s.tronco.matrix_world.inverted() @ V(ponto) - V((0, 0, .93)); lado = math.degrees(math.atan2(p.x, -p.y)); cima = math.degrees(math.atan2(p.z, math.hypot(p.x, p.y)))
        s.cabeca.rotation_euler = (math.radians(-limita(cima, -35, 45)), math.radians(tomba), math.radians(limita(lado, -80, 80))); return s
    def olhos_(s, t=0, abre=1.0, *pisca):
        f = min([abre] + [abs(t - i) / .12 for i in pisca if abs(t - i) < .12])
        for o in s.olhos: o.scale = (1, 1, max(.12, f))
        return s


class Orbe:
    """A luz que responde tudo: uma bola que flutua, com um anel. lig(k) de 0 a 1."""
    def __init__(s, forca=26, cor=AZUL_LUZ, tam=1.0):
        s.raiz = eixo("orbe"); s.raiz.scale = (tam,) * 3; s.forca = forca; s.cor = cor; s.m = luz_propria(cor, 6, False); s.b = bola(.075, s.m, s.raiz, sub=4, amassa=0); s.b.visible_shadow = False
        s.mv = vidro((.7, .86, 1), .16); v = bola(.105, s.mv, s.raiz, sub=4, amassa=0); v.visible_shadow = False; s.anel = aro(.135, .0065, liso((.62, .64, .68), .25, .9), s.raiz); s.anel.visible_shadow = False; s.luz = lampada((0, 0, 0), forca, cor, .09, s.raiz)
    def em(s, p, t=0, f=0): s.raiz.location = V(p) + V((0, 0, .018 * math.sin(t * 1.7 + f))); s.anel.rotation_euler = (.35 + .1 * math.sin(t + f), .2 * math.cos(t * .8 + f), 0); return s
    def lig(s, k, t=0):
        k = k * (1 + .03 * math.sin(t * 5)); s.luz.data.energy = s.forca * k; e = s.m.node_tree.nodes["Emission"].inputs; e[1].default_value = .06 + 6 * k; c = [mistura(.10, x, min(1, k * 2)) for x in s.cor]; e[0].default_value = (*c, 1); return s


class Braco:
    """Braço de fábrica com luz azul. alvo(p) leva a ponta até um ponto do mundo."""
    def __init__(s, pos, tam=1.0, cor=(.60, .33, .06), fino=1.0, luz=AZUL_LUZ, forca=9):
        s.raiz = eixo("braco", None, pos); s.tam = tam; m, c = feltro(cor, var=.1, relevo=.2), feltro((.10, .105, .12), relevo=.2); torno([(.0, .0), (.26, .0), (.26, .06), (.17, .12), (.15, .55), (.0, .60)], c, s.raiz, lados=28); s.la, s.lb = .95 * tam, .90 * tam; f = fino
        s.a = capsula(.105 * f, s.la, m, s.raiz, .085 * f); s.b = capsula(.080 * f, s.lb, m, s.raiz, .055 * f); s.j = bola(.125 * f, c, s.raiz, sub=3); bola(.155 * f, c, s.raiz, (0, 0, .62), sub=3)
        s.p = eixo("ponta", s.raiz); bola(.075 * f, c, s.p, sub=3); [caixa((.03 * f, .09 * f, .17 * f), c, s.p, (x * .06 * f, 0, -.12 * f), .008) for x in (-1, 1)]; aro(.085 * f, .014 * f, luz_propria(luz, 9, False), s.p, (0, 0, -.01)); s.luz = lampada((0, 0, -.16), forca, luz, .06, s.p)
        aro(.13 * f, .016, luz_propria(luz, 6, False), s.raiz, (0, 0, .50))
    def alvo(s, p, polo=(0, 0, 1)): v = V(p) - s.raiz.location; c, f = dobra(s.a, s.b, (0, 0, .62), v, s.la, s.lb, polo); s.j.location = c; s.p.location = f; return s
    def ponta(s): return s.raiz.location + s.p.location


def caixote(tam=.34, cor=(.46, .31, .17), semente=1):
    r = eixo("caixote"); caixa((tam * 1.15, tam, tam * .8), feltro(cor, var=.14, relevo=.3), r, (0, 0, tam * .4), .02, .004, semente); caixa((tam * .22, tam * 1.02, tam * .82), feltro((.62, .50, .30), relevo=.2), r, (0, 0, tam * .4), .012); return r


class Fabrica:
    """Galpão fundo com esteira na frente e fileiras de braços. A esteira corre para +X em y=0, com o topo a .82. luz(k) = as lâmpadas do teto."""
    def __init__(s, bracos=((-1.9, .95), (1.9, .95)), fundo=True, caixas=7, porta=False):
        nevoa((.012, .018, .032), 9, 34, .93); mp = feltro((.13, .14, .16), var=.2, grao=5, relevo=.3); caixa((40, 34, .1), feltro((.10, .105, .115), var=.25, grao=4, relevo=.2), None, (0, 10, -.05), 0); caixa((40, .2, 8), mp, None, (0, 19, 4), 0)
        caixa((26, .74, .12), feltro((.045, .047, .052), relevo=.2), None, (0, 0, .76), .03); [caixa((26, .05, .16), feltro((.60, .40, .05), relevo=.2), None, (0, y, .75), .015) for y in (-.40, .40)]; [caixa((.10, .6, .72), mp, None, (x * 1.3, 0, .36), .01) for x in range(-9, 10)]
        s.caixas = [caixote(semente=k) for k in range(caixas)]; s.br = [Braco((x, y, 0)) for x, y in bracos]; s.long = []
        if fundo:
            for j in range(3):
                y = 5.0 + 3.6 * j; caixa((30, .7, .8), feltro((.05, .052, .058)), None, (0, y - .9, .40), .02)
                for k in range(7): b = Braco((-8.4 + 2.8 * k + .5 * (j % 2), y, 0), forca=0); b.f = k * 1.7 + j; s.long.append(b)
        s.teto = []
        for j in range(4):
            y = .8 + 3.9 * j; L = [(luz_propria((.92, .96, 1), 6), x) for x in (-4.6, 0, 4.6)]; [caixa((2.6, .22, .07), m, None, (x, y, 4.3), .02) for m, x in L]; s.teto.append(([m for m, _ in L], [painel((x, y, 4.2), (x, y, 0), 95, 1.6, (.88, .94, 1)) for _, x in L[1:2]]))
    def luz(s, j, k):
        M, P = s.teto[j]; [setattr(m.node_tree.nodes["Emission"].inputs[1], "default_value", 6 * k + .01) for m in M]; [setattr(p.data, "energy", 240 * k) for p in P]; return s
    def anda(s, t, vel=.42, esp=1.15, ini=-3.6):
        for k, c in enumerate(s.caixas): c.location = (ini + (k * esp + vel * t) % (len(s.caixas) * esp), 0, .82)
        for k, b in enumerate(s.br): u = math.sin(2 * math.pi * (t * .30 + k * .37)); x, y, _ = b.raiz.location; b.alvo((x + .28 * math.cos(t * 1.9 + k), y - .95, 1.42 + .24 * u))
        for b in s.long: x, y, _ = b.raiz.location; b.alvo((x + .7 * math.sin(t * 1.1 + b.f), y - .95, 1.45 + .4 * math.sin(t * 1.8 + b.f * 2)))
        return s


# ---------- a cidade ----------
def cidade(y=(26, 90), larg=70, n=46, alto=(9, 34), semente=1, base=-14.0, corpo=(.045, .05, .085), acesa=.42, cores=((1, .72, .36), (.45, .75, 1), (1, .45, .75)), forca=3.2, livre=0.0, vivo=True):
    """Torres com janelas acesas, redondas e quadradas. livre = meia largura vazia no centro perto da câmera."""
    r = random.Random(semente); m = feltro(corpo, var=.15, grao=2, relevo=.2); J = [bmesh.new() for _ in cores]
    def janela(bm, c, u, w, h): a, b = u * w / 2, V((0, 0, h / 2)); bm.faces.new([bm.verts.new(q) for q in (c - a - b, c + a - b, c + a + b, c - a + b)])
    for k in range(n):
        yy = mistura(y[0], y[1], (k + r.random()) / n); x = r.uniform(-larg, larg) * (.45 + .55 * yy / y[1])
        if abs(x) < livre * (1 - (yy - y[0]) / (y[1] - y[0])): x = math.copysign(livre + r.uniform(0, 6), x)
        h = r.uniform(*alto) * (.7 + .6 * yy / y[1]); w = r.uniform(3.2, 6.5); q = r.randrange(len(cores)); red = r.random() < .45
        if red:
            torno([(w * .5, 0), (w * .52, h * .5), (w * .40, h * .86), (w * .2, h * .98), (.0, h)], m, None, (x, yy, base), lados=28); entre((x, yy, base + h), (x, yy, base + h * 1.18), .10, m); bola(.28, luz_propria((1, .12, .10), 8), None, (x, yy, base + h * 1.18), sub=2, amassa=0)
            if r.random() < .6: aro(w * .56, .12, luz_propria(cores[q], forca * 1.2), None, (x, yy, base + h * r.uniform(.45, .8)))
        else: caixa((w, w, h), m, None, (x, yy, base + h / 2), .25)
        for i in range(int(h / 1.5)):
            z = 1.0 + 1.5 * i
            if red and z > h * .82: continue
            for j in range(5):
                if r.random() > acesa: continue
                if red: a = math.radians(-90 + (j - 2) * 30); R = w * (.50 + .02 * min(1, z / h * 2) if z < h * .5 else mistura(.52, .40, (z / h - .5) / .36)) + .06; c = V((x + R * math.cos(a), yy + R * math.sin(a), base + z)); u = V((-math.sin(a), math.cos(a), 0))
                else: c = V((x + (j - 2) * w * .185, yy - w / 2 - .06, base + z)); u = V((1, 0, 0))
                janela(J[q if r.random() < .7 else 0], c, u, w * .11, .72)
    return [malha("janelas", bm, luz_propria(c, forca), liso_=False) for bm, c in zip(J, cores)]


class Voadores:
    """Carros no céu, em faixas, com farol e lanterna."""
    def __init__(s, n=16, y=(16, 60), z=(1, 16), larg=46, semente=2, tam=1.0):
        r = random.Random(semente); s.L = []; s.larg = larg; mf, ml, mc = luz_propria((1, .92, .75), 12), luz_propria((1, .08, .05), 9), feltro((.32, .34, .40), relevo=.15)
        for k in range(n):
            o = eixo("voador"); o.scale = (tam,) * 3; bola(1, mc, o, esc=(.95, .42, .26), sub=3, amassa=.01); bola(1, liso((.03, .04, .07), .1), o, (.08, 0, .16), (.48, .32, .20), sub=3, amassa=0); [bola(.10, mf, o, (.88, yy, -.02), sub=2, amassa=0) for yy in (-.2, .2)]; [bola(.09, ml, o, (-.9, yy, .02), sub=2, amassa=0) for yy in (-.2, .2)]; bola(1, luz_propria(AZUL_LUZ, 4), o, (0, 0, -.24), (.55, .26, .035), sub=2, amassa=0)
            s.L.append((o, r.uniform(*y), r.uniform(*z), r.choice((-1, 1)), r.uniform(3.0, 6.5), r.uniform(0, 2 * larg)))
    def anda(s, t):
        for o, y, z, d, v, f in s.L: o.location = (d * ((f + v * t) % (2 * s.larg) - s.larg), y, z + .15 * math.sin(t + f)); o.rotation_euler = (0, 0, 0 if d > 0 else math.pi)
        return s


# ---------- o espaço ----------
class Foguete:
    def __init__(s, tam=1.0):
        s.raiz = r = eixo("foguete"); r.scale = (tam,) * 3; m, c = feltro((.78, .77, .74), var=.05, relevo=.12), feltro((.80, .30, .05), relevo=.15); torno([(.0, 7.4), (.22, 7.1), (.55, 6.3), (.74, 5.2), (.78, 4.0), (.78, .8), (.62, .35), (.0, .35)], m, r, lados=36); torno([(.785, 3.7), (.80, 3.72), (.80, 4.1), (.785, 4.12)], c, r, lados=36); torno([(.0, 7.45), (.23, 7.12), (.40, 6.75), (.41, 6.70), (.0, 6.70)], c, r, lados=36)
        for a in (0, 90, 180, 270): e = eixo("aleta", r); e.rotation_euler = (0, 0, math.radians(a + 20)); caixa((.75, .09, 1.3), c, e, (1.0, 0, .75), .04, rot=(0, math.radians(18), 0))
        bola(.24, luz_propria((1, .75, .35), 4), r, (0, -.70, 5.1), (1, .3, 1), sub=3, amassa=0); s.f = eixo("fogo", r, (0, 0, .3)); s.m = luz_propria((1, .50, .12), 16, False); torno([(.0, 0), (.42, -.1), (.50, -.8), (.30, -2.4), (.0, -4.2)], s.m, s.f, lados=24); torno([(.0, .02), (.24, -.05), (.26, -.7), (.0, -2.3)], luz_propria((1, .92, .7), 30, False), s.f, (0, -.3, 0), lados=20); s.luz = lampada((0, 0, -1.5), 9000 * tam ** 2, (1, .55, .2), 1.2, r)
    def em(s, x, y, z, fogo=1, t=0): s.raiz.location = (x, y, z); s.f.scale = (max(.001, fogo),) * 2 + (max(.001, fogo * (1 + .12 * treme(t, 4, passo=14))),); s.luz.data.energy = 9000 * s.raiz.scale.x ** 2 * fogo * (1 + .15 * treme(t, 6, passo=14)); return s


def marte(ceu_="marte", semente=5, pedras=70, forca=1.0):
    """Chão de Marte. Chama o céu e devolve H."""
    ceu(ceu_, estrelas=1 if ceu_ == "marte_noite" else 0, forca=forca); H = campo(cor=(.36, .125, .05), fios=0, onda=1.15, semente=semente); r = random.Random(semente); m = feltro((.27, .095, .045), var=.3, grao=9, relevo=.6)
    for k in range(pedras):
        a, d = r.uniform(0, 6.28), 2.6 + 30 * r.random() ** 1.6; x, y = d * math.cos(a), d * math.sin(a)
        if y < -1 and abs(x) < 3: continue
        t = r.uniform(.05, .30) * (1 + d / 18); bola(t, m, None, (x, y, H(x, y) + t * .2), (1.3, 1, .75), sub=2, amassa=.16, semente=k)
    return H


class Casa:
    """Casa redonda de Marte. lig(k) acende por dentro."""
    def __init__(s, pos, raio=2.4, forca=160):
        s.raiz = r = eixo("casa", None, pos); m, c = feltro((.70, .67, .62), var=.08, relevo=.25), feltro((.80, .44, .08), relevo=.2); s.forca = forca; P = [(raio * math.cos(a), raio * .80 * math.sin(a)) for a in (math.pi / 2 * k / 12 for k in range(13))]; torno([(raio * 1.05, -.3), (raio * 1.05, .12), (raio, .14)] + P, m, r, lados=48, amassa=.02)
        for k in range(8): a0 = 2 * math.pi * k / 8 + .2; [entre((x * math.cos(a0) * 1.012, x * math.sin(a0) * 1.012, z * 1.012), (x2 * math.cos(a0) * 1.012, x2 * math.sin(a0) * 1.012, z2 * 1.012), .035, c, r, amassa=0) for (x, z), (x2, z2) in zip(P[::2], P[2::2])]
        s.m = luz_propria((1, .60, .24), 2.2); f = raio * .92; e = eixo("porta", r); caixa((raio * .42, .5, raio * .62), m, e, (0, -raio, raio * .30), .10); caixa((raio * .28, .06, raio * .46), s.m, e, (0, -raio - .26, raio * .26), .05); s.j = [bola(raio * .15, s.m, r, (raio * .80 * math.sin(q), -raio * .80 * math.cos(q) * .98, raio * .44), (1, .55, 1), sub=3, amassa=0) for q in (-.95, .95)]; s.luz = lampada((0, -raio - 1.0, raio * .35), forca, (1, .62, .28), .4, r)
    def lig(s, k): s.m.node_tree.nodes["Emission"].inputs[1].default_value = .03 + 2.2 * k; s.luz.data.energy = s.forca * k; return s


# ---------- a casa ----------
class Cama:
    """Cama ao longo de X, cabeceira em +X, colchão a .50. Quem deita: deitado(p, pe_x, 0, .56). coberta.location.x puxa a coberta."""
    def __init__(s, cor=(.62, .10, .09), larg=.98, corpo=.27, peito=.15, listra=(.80, .66, .42), fim=.84, comeca=-.62, vulto=.27):
        md = feltro((.22, .14, .085), var=.25, grao=14, relevo=.4); caixa((2.05, larg + .06, .12), md, None, (.38, 0, .30), .02); [entre((x, y, 0), (x, y, a), .038, md) for x, a in ((-.62, .74), (1.40, 1.02)) for y in (-larg / 2, larg / 2)]; [caixa((.05, larg, .16), md, None, q, .02) for q in ((1.40, 0, .86), (1.40, 0, .62), (-.62, 0, .62))]
        ml = feltro((.66, .63, .57), var=.06); caixa((1.98, larg, .16), ml, None, (.38, 0, .42), .05, .005); t = caixa((.42, larg * .78, .20), ml, None, (1.17, .05, .575), .08, .012, 4); t.rotation_euler = (0, math.radians(-14), 0); pelo(t, 2500, .008, ml, .002)
        bm = bmesh.new(); nx, ny = 44, 40; X = []; m2 = feltro(listra, var=.1, grao=30)
        for i in range(nx + 1):
            f = []; x = mistura(comeca, fim, i / nx); q = min(1, (x - comeca) / .25) * (.72 + .28 * math.sin(math.pi * limita((x - comeca) / (fim - comeca))))
            for j in range(ny + 1):
                y = mistura(-larg / 2 - .34, larg / 2 + .34, j / ny); fora = max(0, abs(y) - larg / 2 - .02); yy = math.copysign(min(abs(y), larg / 2 + .02), y); z = .515 + (corpo * q + peito * suave((x - .05) / .55)) * math.exp(-(yy / vulto) ** 4) + .010 * math.sin(x * 23) * math.sin(y * 19) - fora; f.append(bm.verts.new((x, yy + math.copysign(.02 * math.sin(x * 15) * min(1, fora * 6), y), z)))
            X.append(f)
        for i in range(nx):
            for j in range(ny): bm.faces.new((X[i][j], X[i + 1][j], X[i + 1][j + 1], X[i][j + 1])).material_index = 1 if i in (nx - 3, nx - 4, nx - 7) else 0
        idx = [f.material_index for f in bm.faces]; m = feltro(cor, var=.12, grao=30, relevo=.45); s.coberta = o = malha("coberta", bm, m); o.data.materials.append(m2); o.data.polygons.foreach_set("material_index", idx); md_ = o.modifiers.new("grosso", "SOLIDIFY"); md_.thickness = .022; md_.offset = 1; pelo(o, 16000, .010, m, .0022, .6)


class Quarto:
    """O quarto dos filmes 1 e 2. hora: noite ou manha. A porta (um vão de luz) fica à esquerda, x=-1.75; a janela, em x=-.35; a cama à direita."""
    def __init__(s, hora="noite", cor=(.62, .10, .09), parede=(.20, .24, .30), abajur=True, porta=1.0, enche=26, **k):
        dia = hora == "manha"; ceu("manha" if dia else "noite", estrelas=0 if dia else 1, luz=.55 if dia else .5); nevoa((.03, .03, .04), 50, 90, .1); sala(5.2, 3.4, 2.7, parede, janela=(-.35, 1.55)); s.cama = Cama(cor, **k); s.mp = luz_propria((1, .62, .30), (.42 if not dia else .25) * porta + .01); caixa((.86, .05, 2.02), s.mp, None, (-1.80, 1.68, 1.01), .01)
        [tabua(q, (.20, .13, .08), None, p) for q, p in (((.10, .12, 2.12), (-2.28, 1.66, 1.06)), ((.10, .12, 2.12), (-1.32, 1.66, 1.06)), ((1.06, .12, .10), (-1.80, 1.66, 2.12)))]; s.luzp = painel((-1.8, 1.45, 1.4), (.2, -.4, .8), 32 * porta, .9, (1, .62, .30)); s.fp = 32 * porta
        tabua((.42, .40, .05), MADEIRA, None, (1.86, .42, .60)); [entre((1.86 + x, .42 + y, 0), (1.86 + x, .42 + y, .6), .02, feltro(MADEIRA)) for x in (-.16, .16) for y in (-.15, .15)]; torno([(.0, .62), (.07, .62), (.03, .68), (.02, .80), (.0, .80)], liso((.35, .22, .10), .4, .6), None, (1.86, .42, 0), lados=20); s.ma = luz_propria((1, .66, .32), 2.6 if abajur else .02); torno([(.15, .78), (.09, 1.0)], s.ma, None, (1.86, .42, 0), lados=28); s.ab = lampada((1.80, .26, .92), 34 if abajur else 0, (1, .60, .26), .12)
        if dia: s.sol = sol((-.50, 1.15, .72), 5.2, (1, .80, .50), 1.2); painel((-.35, 1.5, 1.6), (.6, -.6, .7), 190, 1.3, (1, .80, .54)); painel((.2, -3.4, 2.6), (.4, .1, .8), 88, 2.6, (1, .91, .78))
        else: painel((-.35, 1.55, 1.7), (.5, -.2, .6), 26, 1.1, (.50, .64, 1)); painel((-.6, -3.4, 2.4), (.4, .1, .8), enche, 2.4, (.56, .66, 1)); painel((1.5, -2.3, 2.1), (.95, 0, .9), 20, .9, (1, .72, .46))


def quadro_quarto(k=0.0): return dict(pos=(.10 + .05 * k, -3.55 + .12 * k, 1.72), alvo=(.12, .25, .98), lente=35, abertura=5.6, foco=(.6, .1, .9))


def deita_na_cama(p, x, y=0, z=.66, ergue=16, graus=0):
    """Deitado com a cabeça no travesseiro, um pouco erguida para o rosto aparecer."""
    deitado(p, x, y, z, graus).corpo_(frente=ergue)
    if p.saia: mostra(p.saia.pe, False)
    [mostra(q, False) for q, _ in p.pernas]; return p                          # as pernas ficam debaixo da coberta


class Mesa:
    """Sala com mesa redonda de frente para a câmera; quem senta fica atrás (y=.62) e nas pontas (x=+-.95). topo .74, assento .46."""
    TOPO = .765
    def __init__(s, hora="noite", parede=(.30, .22, .17), janela=(0, 1.62), luz=60, enche=30, futuro=False, pendura=True, contra=30, toalha=(.62, .60, .55)):
        amb = {"noite": "noite", "manha": "manha", "cidade": "cidade", "tarde": "tardinha"}[hora]; ceu(amb, estrelas=1 if hora == "noite" else 0, luz=.45); nevoa((.05, .04, .07), 60, 160, .35); sala(6.2, 4.2, 2.8, parede, janela=janela, piso=(.15, .10, .07) if not futuro else (.14, .145, .17)); s.cid = cidade(y=(20, 60), larg=30, n=26, alto=(10, 24), base=-9) if futuro else None
        mt = feltro(toalha, var=.06, relevo=.3); torno([(.0, .765), (.80, .765), (.84, .755), (.855, .70), (.875, .50), (.862, .50), (.84, .70), (.0, .745)], mt, None, (0, 0, 0), lados=64, esc=(1.15, .72), amassa=.006); torno([(.0, .02), (.30, .02), (.06, .10), (.06, .74), (.0, .74)], feltro(MADEIRA), None, lados=24)
        s.luz = lampada((0, -.10, 2.05), luz, (1, .68, .36), .16) if pendura else None
        if pendura: torno([(.05, 2.32), (.10, 2.28), (.25, 2.12), (.24, 2.115)], feltro((.55, .30, .07)), None, (0, -.10, 0), lados=32); entre((0, -.10, 2.85), (0, -.10, 2.3), .008, liso((.02, .02, .02)))
        s.enche = painel((0, -3.6, 2.3), (0, .2, 1.0), enche, 2.6, (.62, .70, 1) if hora != "manha" else (.95, .95, 1)); s.contra = painel((janela[0], 1.85, 1.9), (0, .2, 1.0), contra, 1.1, {"noite": (.5, .64, 1), "manha": (1, .85, .62), "cidade": (.70, .55, 1), "tarde": (1, .6, .35)}[hora])
        for g, (x, y) in ((0, (0, .95)), (90, (-1.18, .12)), (-90, (1.18, .12))): cadeira((x, y, 0), {0: 0, 90: 90, -90: -90}[g])


def quadro_mesa(k=0.0, perto=0.0): return dict(pos=(0, mistura(-3.35, -2.5, perto) + .14 * k, mistura(1.42, 1.36, perto)), alvo=(0, .30, mistura(1.02, 1.10, perto)), lente=38, abertura=4.5, foco=(0, .25, 1.1))


class Bolo:
    """Bolo com n velas. Origem no prato. lig(k, t) acende as chamas."""
    def __init__(s, n=6, raio=.17, alto=.15, forca=24, cor=(.86, .76, .60), pos=(0, 0, .765)):
        s.raiz = r = eixo("bolo", None, pos); s.forca = forca; torno([(.0, .0), (raio * 1.35, .0), (raio * 1.4, .012), (.0, .014)], liso((.55, .57, .60), .25), r, lados=36); m = feltro(cor, var=.06, relevo=.3); torno([(raio, .014), (raio * 1.01, alto * .5), (raio * .98, alto), (raio * .9, alto + .012), (.0, alto + .012)], m, r, lados=44, amassa=.006); mr = feltro((.70, .10, .10), var=.1, relevo=.3)
        torno([(raio * 1.015, alto * .42), (raio * 1.035, alto * .46), (raio * 1.015, alto * .54)], mr, r, lados=44); [bola(.020, mr, r, (raio * .88 * math.cos(a), raio * .88 * math.sin(a), alto + .018), sub=2, semente=k) for k, a in enumerate(2 * math.pi * k / 14 for k in range(14))]
        s.m = luz_propria((1, .58, .16), 15, False); s.ch = []; g = 2.39996
        for k in range(n):
            q = raio * .74 * math.sqrt((k + .5) / n) if n > 1 else 0; x, y = q * math.cos(k * g), q * math.sin(k * g); h = .075; cv = ((.90, .80, .25), (.30, .60, .75), (.85, .40, .40), (.85, .85, .82))[k % 4]; entre((x, y, alto + .005), (x, y, alto + .01 + h), .0055, feltro(cv, var=.05), r, amassa=0); c = bola(.0115, s.m, r, (x, y, alto + .032 + h), (.8, .8, 1.7), sub=2, amassa=0); c.visible_shadow = False; s.ch.append(c)
        s.luz = lampada((0, -.02, alto + .20), forca, (1, .58, .22), .10, r)
    def lig(s, k, t=0):
        s.luz.data.energy = s.forca * k * (1 + .07 * treme(t, 5) + .04 * treme(t, 8, passo=12))
        for j, c in enumerate(s.ch): f = k * (1 + .18 * treme(t, j + 20, passo=9)); c.scale = (max(.001, min(1, f)),) * 2 + (max(.001, f),)
        return s


def coracao(tam=.16, pai=None, brilho=0.0):
    """Coração de lã vermelha."""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
    for v in bm.verts:
        x, y, z = v.co; a = math.atan2(x, z); r = math.hypot(x, z); hx = .80 * math.sin(a) ** 3 * 1.0; hz = (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 17; v.co = V((hx * r * 1.12, y * .52 * (1 - .25 * abs(z)), hz * r)) * tam
    m = feltro((.66, .035, .04), var=.12, relevo=.4, brilho=brilho); o = malha("coracao", bm, m, pai); pelo(o, 9000, .010, m, .0022, .7); return o


def luar(forca=1.1): return sol((.5, .62, .75), forca, (.50, .64, 1.0), 4)
QUADRO_COXILHA = dict(pos=(0, -4.7, 1.30), alvo=(.15, 0, 1.52), lente=33)                                             # filme 4: C01 = C05 = C09
PONTO = V((8.8, 40, 13.4))                                                                                            # onde fica o pontinho no céu do filme 4
def estrela(cor=(1, .16, .06), pos=PONTO, raio=.20, forca=14): return bola(raio, luz_propria(cor, forca, False), None, pos, sub=3, amassa=0)


# ---------- miudezas ----------
def prato(pos, comida=True):
    torno([(.0, .004), (.085, .004), (.125, .018), (.130, .018), (.09, .0), (.0, .0)], liso((.62, .62, .60), .25), None, pos, lados=32)
    if comida: [bola(q, feltro(c, var=.2, relevo=.5), None, V(pos) + V(d), (1.2, 1, .6), sub=3, amassa=.1, semente=k) for k, (q, c, d) in enumerate(((.045, (.70, .66, .55), (-.03, 0, .02)), (.035, (.16, .07, .04), (.045, .01, .02)), (.028, (.18, .32, .08), (.01, -.045, .02))))]


def xicara(cor=(.75, .45, .10)):
    r = eixo("xicara"); m = liso(cor, .3); torno([(.0, 0), (.032, 0), (.042, .03), (.045, .075), (.040, .075), (.035, .01), (.0, .008)], m, r, lados=24); a = aro(.022, .006, m, r, (.058, 0, .04), (math.pi / 2, 0, 0)); return r


def batidas(t, t0, passo=.75):
    """As duas batidinhas: 0 com a mão pousada, 1 no alto. Sobe e desce duas vezes a partir de t0."""
    u = (t - t0) / passo; return math.sin(math.pi * (u % 1)) ** 1.3 if 0 <= u < 2 else 0.0


# ---------- filme 3 ----------
class SalaFutura:
    """Sala com sofá de frente para a câmera e a cidade na janela. Assentos em x = -.62, 0, .62: senta_em(p, x, .30, SalaFutura.TOPO)."""
    TOPO = .47
    def __init__(s, enche=22, contra=26, janela=1.55):
        ceu("cidade", luz=.40); nevoa((.05, .04, .08), 60, 160, .35); sala(6.6, 4.0, 2.8, (.20, .20, .27), janela=(janela, 1.62), piso=(.12, .125, .15)); s.cid = cidade(y=(20, 60), larg=32, n=30, alto=(10, 24), base=-9); m = feltro((.30, .20, .34), var=.12, relevo=.35)
        caixa((2.15, .82, .30), m, None, (0, .62, .27), .10, .01); caixa((2.15, .26, .62), m, None, (0, 1.05, .66), .11, .01); [caixa((.26, .86, .48), m, None, (x, .62, .40), .11, .01) for x in (-1.16, 1.16)]
        painel((0, -3.8, 2.6), (0, .4, .9), enche, 2.6, (.60, .66, 1)); painel((janela, 1.75, 1.9), (0, .3, 1), contra, 1.1, (.80, .50, 1))


def faixa(pontos, H, larg=1.2, cor=(.50, .40, .28), sobe=.035):
    """Caminho no chão, seguindo os pontos."""
    bm = bmesh.new(); P = []
    for (a, b), (c, d) in zip(pontos, pontos[1:]): P += [(mistura(a, c, k / 12), mistura(b, d, k / 12)) for k in range(12)]
    P.append(pontos[-1]); X = []
    for k, (x, y) in enumerate(P):
        x2, y2 = P[min(k + 1, len(P) - 1)]; x1, y1 = P[max(k - 1, 0)]; L = math.hypot(x2 - x1, y2 - y1); nx, ny = (y2 - y1) / L, -(x2 - x1) / L; w = larg / 2 * (1 + .08 * math.sin(k * 2.3)); X.append([bm.verts.new((x + nx * w * u, y + ny * w * u, max(H(x + nx * w * u, y + ny * w * u), H(x, y)) + sobe)) for u in (-1, -.5, 0, .5, 1)])
    for a, b in zip(X, X[1:]): [bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])) for i in range(4)]
    return malha("faixa", bm, feltro(cor, var=.25, relevo=.4))
