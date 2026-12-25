"""Coisas: porteira, cerca, lampião, casa, galpão, fogão a lenha, balde, mamadeira, mala, caminhão, móveis, árvore."""
import math
from base import *

MADEIRA, CINZA = (.17, .115, .075), (.24, .215, .185)


def tabua(tam, cor=MADEIRA, pai=None, pos=(0, 0, 0), rot=(0, 0, 0), semente=0): return caixa(tam, feltro(cor, var=.3, grao=16, relevo=.45), pai, pos, .012, .006, semente, "tabua", rot)


class Lampiao:
    """A luz do filme. lig(k) acende de 0 a 1. A lâmpada anda junto com ele."""
    def __init__(s, forca=38, cor=(1.0, .52, .16), tam=1.0):
        s.raiz = eixo("lampiao"); s.raiz.scale = (tam,) * 3; s.cor, s.forca = cor, forca; mt = liso((.045, .035, .03), .45, .7)
        torno([(.0, -.30), (.085, -.30), (.09, -.27), (.085, -.235), (.055, -.22), (.05, -.20)], mt, s.raiz, lados=24); torno([(.052, -.07), (.058, -.05), (.04, -.02), (.02, .0), (.0, .0)], mt, s.raiz, lados=24)
        v = torno([(.048, -.20), (.072, -.16), (.070, -.11), (.05, -.07)], vidro(cor, .22), s.raiz, lados=24); v.visible_shadow = False; s.mch = luz_propria(cor, 14, False); s.chama = bola(.024, s.mch, s.raiz, (0, 0, -.14), (.8, .8, 1.7), sub=3, amassa=0); s.chama.visible_shadow = False
        for x in (-.082, .082): entre((x, 0, -.27), (x * .7, 0, -.03), .005, mt, s.raiz)
        P = [V((.075 * math.cos(a), 0, -.02 + .11 * math.sin(a))) for a in (math.pi * k / 10 for k in range(11))]
        for a, b in zip(P, P[1:]): entre(a, b, .005, mt, s.raiz)
        s.luz = lampada((0, 0, -.14), forca, cor, .05, s.raiz); s.lig(1)
    def em(s, p): s.raiz.location = V(p); return s                       # p = o ponto por onde se segura (a alça)
    def lig(s, k, t=0): f = k * (1 + .05 * treme(t, 5)); s.luz.data.energy = s.forca * f; s.mch.node_tree.nodes["Emission"].inputs[1].default_value = 14 * f + .02; s.chama.scale = (1, 1, .2 + .8 * min(1, k) * (1 + .12 * treme(t, 9))) if k > .02 else (.001,) * 3; return s


class Porteira:
    """Moirões e folha de tábuas. A folha gira no moirão da direita (x = larg). abre(graus). gancho = onde o lampião fica."""
    def __init__(s, larg=2.3, cor=CINZA, H=lambda x, y: 0, y=0.0, velha=0.0):
        s.larg = larg; m = feltro(cor, var=.3, grao=14, relevo=.5); z0, z1 = H(0, y), H(larg, y)
        for x, z, a in ((0, z0, 1.72), (larg, z1, 1.52)): o = entre((x, y, z - .1), (x + .02, y, z + a), .095, m, raio2=.085, amassa=.06); pelo(o, 700, .012, m, .003)
        b = entre((.03, y, z0 + 1.55), (.03, y - .30, z0 + 1.58), .022, m); s.gancho = V((.03, y - .27, z0 + 1.545)); s.folha = eixo("folha", None, (larg - .1, y, z1))
        for k, h in enumerate((.28, .55, .82, 1.09)): tabua((larg - .22, .04, .12), cor, s.folha, (-(larg - .22) / 2, 0, h), (0, math.radians((-1) ** k * .6), 0), k)
        for x in (-.09, -(larg - .32)): tabua((.10, .05, 1.05), cor, s.folha, (x, -.03, .68), semente=7)
        entre((-.12, -.035, .25), (-(larg - .34), -.035, 1.12), .035, m, s.folha)
    def abre(s, g): s.folha.rotation_euler = (0, 0, math.radians(g)); return s


def cerca(pontos, H, cor=CINZA, fios=(.35, .65, .95), passo=2.4, alto=1.12, mole=.0, caida=()):
    """Moirões e arame seguindo os pontos [(x, y), ...]. caida = índices de vão sem arame."""
    m = feltro(cor, var=.3, grao=14, relevo=.5); ma = liso((.20, .20, .20), .5, .6); P = []
    for (x0, y0), (x1, y1) in zip(pontos, pontos[1:]):
        n = max(1, round(math.hypot(x1 - x0, y1 - y0) / passo)); P += [(mistura(x0, x1, k / n), mistura(y0, y1, k / n)) for k in range(n)]
    P.append(pontos[-1]); r = random.Random(4); T = []
    for x, y in P: z = H(x, y); dx, dy = r.uniform(-.05, .05), r.uniform(-.05, .05); entre((x, y, z - .1), (x + dx, y + dy, z + alto), .055, m, raio2=.048, amassa=.08); T.append(V((x, y, z)))
    for k, (a, b) in enumerate(zip(T, T[1:])):
        if k in caida: continue
        for h in fios: entre(a + V((0, 0, h)), b + V((0, 0, h)), .006, ma)
    return T


def arvore(x, y, z, alto=4.5, copa=(.075, .095, .04), seca=False, semente=1):
    r = random.Random(semente); m = feltro((.11, .08, .06), var=.3, relevo=.6); entre((x, y, z - .2), (x + .15, y, z + alto * .5), .20, m, raio2=.12, amassa=.1); topo = V((x + .15, y, z + alto * .5)); mc = feltro(copa, var=.35, grao=5, relevo=.7)
    for k in range(6 if seca else 5):
        a = k * 1.2 + r.uniform(0, .6); q = topo + V((math.cos(a) * alto * .3, math.sin(a) * alto * .22, alto * r.uniform(.16, .42))); entre(topo - V((0, 0, .1)), q, .075, m, raio2=.03)
        if seca:
            for j in range(3): entre(q, q + V((r.uniform(-.6, .6), r.uniform(-.4, .4), r.uniform(.2, .8))), .028, m, raio2=.008)
    if not seca:
        for k in range(9): a = k * .9; c = bola(alto * r.uniform(.17, .25), mc, None, topo + V((math.cos(a) * alto * .25, math.sin(a) * alto * .2, alto * r.uniform(.15, .45))), (1.15, 1, .8), semente=k, amassa=.08); pelo(c, 1700, .10, mc, .010, 1)


def casa(pos=(0, 0, 0), graus=0, janela=1.0, porta=False, parede=(.50, .45, .37), telha=(.22, .085, .055), chamine=True):
    """Casa de campo com janela acesa. Devolve (raiz, luz da janela)."""
    r = eixo("casa", None, pos); r.rotation_euler = (0, 0, math.radians(graus)); caixa((6, 4, 2.6), feltro(parede, var=.15, grao=5), r, (0, 0, 1.3), .05, .02); mt = feltro(telha, var=.3, grao=9, relevo=.8)
    for s_ in (-1, 1): caixa((6.8, 2.75, .16), mt, r, (0, s_ * 1.18, 3.12), .05, .02, rot=(math.radians(-s_ * 27), 0, 0))
    bm = bmesh.new(); f = [[bm.verts.new((x, y, z)) for y, z in ((-2, 2.55), (2, 2.55), (0, 3.6))] for x in (-2.98, 2.98)]
    for q in f: bm.faces.new(q)
    malha("oitao", bm, feltro(parede, var=.15, grao=5), r, liso_=False); mj = luz_propria((1, .55, .2), 3.2 * janela + .01)
    for x in (-1.7, 1.6):
        caixa((.95, .06, .95), mj, r, (x, -2.0, 1.45), .01); [tabua(q, MADEIRA, r, (x + dx, -2.05, 1.45 + dz)) for q, dx, dz in (((.06, .05, 1.0), 0, 0), ((1.0, .05, .06), 0, 0), ((1.15, .08, .09), 0, -.5), ((1.15, .08, .09), 0, .5), ((.09, .08, 1.1), -.52, 0), ((.09, .08, 1.1), .52, 0))]
    tabua((.95, .08, 1.95), (.12, .085, .06), r, (0, -2.02, .98)); l = lampada((1.6, -2.7, 1.4), 45 * janela, (1, .55, .2), .4, r)
    if chamine: caixa((.55, .55, 1.6), feltro((.28, .20, .16), grao=8), r, (2.0, .7, 3.7), .04, .02)
    return r, l


def fogao(pos=(0, 0, 0), graus=0, forca=60):
    """Fogão a lenha com fogo na boca. Devolve (raiz, luz): use fogo(luz, t)."""
    r = eixo("fogao", None, pos); r.rotation_euler = (0, 0, math.radians(graus)); caixa((1.7, .85, .85), feltro((.42, .33, .27), var=.2, grao=7), r, (0, 0, .425), .05, .02); caixa((1.8, .95, .07), liso((.03, .03, .032), .5, .5), r, (0, 0, .885), .02)
    caixa((.52, .05, .40), liso((.012, .010, .010), .8), r, (-.3, -.42, .42), .02); me = luz_propria((1, .27, .04), 9, False)
    for k in range(6): bola(.065, me, r, (-.48 + .075 * k, -.42, .32 + .035 * (k % 2)), (.8, .5, 1.3 + .6 * (k % 3)), sub=2, amassa=.1, semente=k)
    for k in range(3): entre((-.55 + .14 * k, -.36, .26), (-.2 + .06 * k, -.72 - .05 * k, .25), .035, feltro((.10, .07, .05)), r)
    ch = entre((.55, .2, .9), (.55, .2, 3.2), .10, liso((.04, .04, .042), .5, .5), r); l = lampada((-.3, -.85, .48), forca, (1, .40, .12), .18, r); return r, l


def fogo(l, t, base=60): l.data.energy = base * (1 + .16 * treme(t, 3) + .08 * treme(t, 8, passo=12))


def chaleira(pos, pai=None):
    m = liso((.05, .055, .06), .4, .6); torno([(.0, 0), (.13, 0), (.15, .06), (.12, .15), (.05, .19), (.0, .20)], m, pai, pos, lados=24); entre(V(pos) + V((.12, 0, .07)), V(pos) + V((.23, 0, .16)), .018, m, pai)


def sala(larg=6, fundo=4.6, alto=2.8, parede=(.30, .23, .17), piso=(.15, .10, .07), janela=None, noite=True):
    """Cômodo aberto para a câmera (o lado -Y não tem parede). janela = (x, z) na parede do fundo; o vidro mostra o céu."""
    mp = feltro(parede, var=.2, grao=5, relevo=.4)
    for k in range(int(larg / .32) + 1): tabua((.30, fundo + 3, .06), piso, None, (-larg / 2 + .32 * k, -1.2, -.03), semente=k)
    caixa((larg, fundo + 3, .05), feltro((.02, .015, .012)), None, (0, -1.2, -.10), 0)
    if janela:
        x, z = janela; w, h = .62, .60; y = fundo / 2 + .06
        for t_, p in (((x - w + larg / 2, .12, alto), ((x - w - larg / 2) / 2, y, alto / 2)), ((larg / 2 - x - w, .12, alto), ((x + w + larg / 2) / 2, y, alto / 2)), ((2 * w, .12, z - h), (x, y, (z - h) / 2)), ((2 * w, .12, alto - z - h), (x, y, (alto + z + h) / 2))): caixa(t_, mp, None, p, .01)
        for q, dx, dz in (((.05, .06, 2 * h), 0, 0), ((2 * w, .06, .05), 0, 0), ((2 * w + .2, .14, .08), 0, -h), ((2 * w + .2, .12, .08), 0, h), ((.08, .12, 2 * h), -w, 0), ((.08, .12, 2 * h), w, 0)): tabua(q, MADEIRA, None, (x + dx, fundo / 2 - .01, z + dz))
    else: caixa((larg, .12, alto), mp, None, (0, fundo / 2 + .06, alto / 2), .01)
    for x in (-larg / 2, larg / 2): caixa((.12, fundo + 3, alto), mp, None, (x, -1.2, alto / 2), .01)
    for k in range(4): entre((-larg / 2, -2 + k * 1.3, alto), (larg / 2, -2 + k * 1.3, alto), .07, feltro(MADEIRA, var=.3))
    caixa((larg, fundo + 3, .08), feltro((.12, .085, .06)), None, (0, -1.2, alto + .12), .01)


def cadeira(pos, graus=0, cor=MADEIRA):
    r = eixo("cadeira", None, pos); r.rotation_euler = (0, 0, math.radians(graus)); tabua((.46, .46, .05), cor, r, (0, 0, .45))
    for x in (-.19, .19): [entre((x, y, 0), (x, y, a), .024, feltro(cor), r) for y, a in ((-.19, .45), (.19, 1.0))]
    for z in (.66, .92): tabua((.42, .03, .09), cor, r, (0, .19, z))
    return r


def mesa(pos, tam=(1.2, .75, .74), cor=MADEIRA):
    r = eixo("mesa", None, pos); tabua((tam[0], tam[1], .05), cor, r, (0, 0, tam[2])); [entre((x * (tam[0] / 2 - .08), y * (tam[1] / 2 - .08), 0), (x * (tam[0] / 2 - .08), y * (tam[1] / 2 - .08), tam[2]), .032, feltro(cor), r) for x in (-1, 1) for y in (-1, 1)]; return r


def balde(cor=(.20, .21, .22), agua=.0):
    r = eixo("balde"); torno([(.0, -.36), (.105, -.36), (.145, -.08), (.152, -.08), (.15, -.07), (.138, -.08), (.10, -.34), (.0, -.34)], liso(cor, .45, .7), r, lados=28); P = [V((.145 * math.cos(a), 0, -.09 + .11 * math.sin(a))) for a in (math.pi * k / 8 for k in range(9))]
    for a, b in zip(P, P[1:]): entre(a, b, .006, liso(cor, .45, .7), r)
    if agua: torno([(.0, 0), (.135, 0)], liso((.10, .13, .15), .05), r, (0, 0, -.13), lados=28)
    return r                                                                      # origem = a alça


def mamadeira():
    r = eixo("mamadeira"); torno([(.0, 0), (.036, 0), (.038, .02), (.038, .12), (.022, .15), (.0, .15)], liso((.86, .83, .76), .25), r, lados=20); torno([(.024, .145), (.024, .165), (.010, .185), (.008, .21), (.0, .215)], liso((.45, .22, .10), .5), r, lados=16); return r


def mala(cor=(.20, .11, .06)):
    r = eixo("mala"); caixa((.62, .20, .42), feltro(cor, relevo=.25), r, (0, 0, -.27), .05, .008); [caixa((.05, .21, .43), feltro((.08, .05, .035)), r, (x, 0, -.27), .01) for x in (-.17, .17)]; entre((-.09, 0, -.05), (.09, 0, -.05), .014, feltro((.08, .05, .035)), r); return r


def fardo(pos, tam=(.85, .6, .6), semente=1, cor=(.62, .55, .44)):
    """Bolsa de lã crua."""
    m = feltro(cor, var=.15, relevo=.6); o = caixa(tam, m, None, pos, .16, .05, semente); pelo(o, 1500, .035, m, .005, .9); mc = feltro((.16, .11, .07))
    for x in (-.22, .22): caixa((.025, tam[1] + .04, tam[2] + .04), mc, None, V(pos) + V((x * tam[0] / .85, 0, 0)), .08)
    return o


def velo(pos, tam=.3, semente=1, cor=(.70, .65, .56)): m = feltro(cor, var=.12, relevo=.5); o = bola(tam, m, None, pos, (1.3, 1, .5), amassa=.12, semente=semente); pelo(o, 3000, .05, m, .005, 1, cacho=.012, semente=semente); return o


def tesoura(pai=None):
    """Tesoura de tosquia (martelo): duas lâminas e o arco."""
    r = eixo("tesoura", pai); m = liso((.35, .35, .36), .3, .9)
    for x in (-1, 1): caixa((.032, .008, .17), m, r, (x * .022, 0, -.16), .003, rot=(0, math.radians(x * 5), 0)); entre((x * .028, 0, -.08), (x * .035, 0, .04), .009, m, r)
    P = [V((.035 * math.cos(a), 0, .04 + .035 * math.sin(a))) for a in (math.pi * k / 8 for k in range(9))]; [entre(a, b, .009, m, r) for a, b in zip(P, P[1:])]; return r


def caminhao(cor=(.10, .105, .11), farol=True):
    """Caminhão de carroceria alta, visto de trás ou de lado. Frente para -Y."""
    r = eixo("caminhao"); m = feltro(cor, var=.15, relevo=.2); caixa((2.2, 1.9, 2.0), m, r, (0, -3.0, 1.65), .15, .02); caixa((1.7, .05, .7), liso((.02, .025, .03), .1), r, (0, -3.97, 2.05), .03); caixa((2.3, 7.4, .22), feltro((.06, .055, .05)), r, (0, .2, .82), .03)
    for x in (-1.1, 1.1): [tabua((.06, 5.2, .20), (.16, .10, .065), r, (x, 1.2, 1.15 + .36 * k), semente=k) for k in range(5)]; [tabua((.09, .10, 1.9), (.12, .08, .05), r, (x, y, 1.8)) for y in (-1.3, .4, 2.1, 3.75)]
    [tabua((2.2, .06, .20), (.16, .10, .065), r, (0, 3.8, 1.15 + .36 * k), semente=k) for k in range(5)]
    for x in (-1.0, 1.0):
        for y in (-2.9, 1.9, 2.95): o = torno([(.0, -.15), (.36, -.15), (.46, -.12), (.46, .12), (.36, .15), (.0, .15)], feltro((.018, .017, .017)), r, (x, y, .46), lados=24); o.rotation_euler = (0, math.pi / 2, 0)
        caixa((.24, .05, .14), luz_propria((1, .03, .015), 9), r, (x * .92, 3.93, .92), .02)
        if farol: bola(.13, luz_propria((1, .85, .6), 10), r, (x * .8, -3.98, 1.15), (1, .4, 1), sub=2, amassa=0)
    r["luz"] = 0; lampada((0, 4.4, .95), 60, (1, .05, .02), .3, r); return r
