"""Bichos de feltro: ovelha, cordeiro e cachorro. Olham para -Y quando `vira` é 0."""
import math
from base import *


class Ovelha:
    def __init__(s, tam=1.0, la=(.70, .65, .56), cara=(.60, .52, .43), pata=(.10, .075, .06), cordeiro=False, tosada=False, magra=0.0, molhado=0.0, semente=1, fios=1.0):
        s.raiz = eixo("ovelha"); s.raiz.scale = (tam * (.46 if cordeiro else 1),) * 3; s.corpo = eixo("corpo", s.raiz, (0, 0, .62)); s.semente = semente; s.cordeiro = cordeiro; r = random.Random(semente)
        ml, mc, mp = feltro(la, var=.12, relevo=.5, molhado=molhado), feltro(cara, var=.1, relevo=.2, molhado=molhado), feltro(pata, relevo=.2, molhado=molhado); g = (.76 if cordeiro or tosada else 1) * (1 - .22 * magra)
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=1); d = V((semente * 3.1, 0, semente))
        for v in bm.verts:
            n = v.co.normalized(); base = V((n.x * .30 * g, n.y * .47, n.z * .30 * g)); f = 0 if tosada or cordeiro else .075 * (1 - noise.voronoi(n * 3.6 + d)[0][0] * 1.9); v.co = base * (1 + f * 2.2) + n * noise.noise(n * 2 + d) * .02
        c = malha("la", bm, ml, s.corpo); s.la = c; comp = .014 if tosada else .026 if cordeiro else .036; pelo(c, (46000 if not cordeiro else 22000) * fios, comp, ml, .0042 if not tosada else .003, 1.3, cacho=0 if tosada else .010, semente=semente, sombra=True)
        if magra:
            for y in (-.16, -.06, .04, .14): torno([(.232 * (1 - .2 * magra), -.012), (.245 * (1 - .2 * magra), 0), (.232 * (1 - .2 * magra), .012)], ml, eixo("costela", s.corpo, (0, y, 0)), lados=28).rotation_euler = (math.pi / 2, 0, 0)
        s.patas = []
        for x in (-.14, .14):
            for y in (-.27, .27):
                q = eixo("pata", s.corpo, (x * (g + .1), y, -.14)); capsula(.052 if not cordeiro else .062, .40, mp, q, .040 if not cordeiro else .052); s.patas.append(q)
        s.pescoco = eixo("pescoco", s.corpo, (0, -.36, .12)); pe = bola(.17, ml, s.pescoco, (0, -.04, .07), (.88, .95, 1.1), sub=3, amassa=.06); pelo(pe, 9000 * fios, comp, ml, .0042 if not tosada else .004, .9, semente=semente + 1)
        s.cabeca = eixo("cabeca", s.pescoco, (0, -.13, .20)); K = 1.35 if cordeiro else 1.0; e = eixo("escala", s.cabeca); e.scale = (K,) * 3
        cr = bola(.115, mc, e, (0, -.05, 0), (.80, 1.0, .92), amassa=.02); pelo(cr, 1300 * fios, .010, mc, .003, .4); f = bola(.082, mc, e, (0, -.165, -.045), (.78, 1.18, .74), amassa=.02); pelo(f, 700 * fios, .008, mc, .003, .4)
        bola(.028, feltro((.10, .06, .055)), e, (0, -.262, -.030), (1.1, .6, .7), sub=2)
        if not cordeiro: t = bola(.10, ml, e, (0, .02, .085), (1, .9, .65), amassa=.08); pelo(t, 5000 * fios, .032, ml, .0042, .9, semente=semente + 2)
        s.orelhas = []
        for x in (-1, 1):
            o = eixo("orelha", e, (x * .085, 0, .035)); q = bola(.075, mc, o, (x * .06, 0, -.012), (1.0, .32, .52)); pelo(q, 300 * fios, .010, mc, .003, .4); s.orelhas.append((o, x))
            bola(.0175, liso((.012, .009, .008), .12), e, (x * .079, -.125, .022), sub=2, amassa=0)
        s.palpebras = [bola(.027, mc, e, (x * .076, -.122, .024), sub=2, amassa=0) for x in (-1, 1)]; s.rabo = capsula(.045, .12, ml, eixo("rabo", s.corpo, (0, .46, .02))); s.olhos_fechados(False); s.cabeca_(0, 0)

    def em(s, x, y, z=0.0, graus=0.0): s.raiz.location = (x, y, z); s.raiz.rotation_euler = (0, 0, math.radians(graus)); return s
    def olhos_fechados(s, sim):
        for p in s.palpebras: p.hide_render = not sim
        return s

    def cabeca_(s, baixa=0.0, lado=0.0, tomba=0.0):
        """baixa em graus: 0 = em pé, 70 = pastando."""
        s.pescoco.rotation_euler = (math.radians(baixa * .75), 0, math.radians(lado * .4)); s.cabeca.rotation_euler = (math.radians(baixa * .05), math.radians(tomba), math.radians(lado * .6)); return s

    def orelha(s, g):
        for o, x in s.orelhas: o.rotation_euler = (0, math.radians(x * g), 0)
        return s

    def passo(s, fase, forca=1.0):
        for k, q in enumerate(s.patas): q.rotation_euler = (math.radians(24 * forca) * math.sin(2 * math.pi * (fase + (0, .5, .5, 0)[k])), 0, 0)
        s.corpo.location.z = .62 + .018 * forca * abs(math.sin(2 * math.pi * fase)); s.corpo.rotation_euler = (math.radians(1.5 * forca * math.sin(4 * math.pi * fase)), 0, 0); s.orelha(6 * forca * math.sin(4 * math.pi * fase)); return s

    def deita(s, k=1.0):
        for n, q in enumerate(s.patas): q.rotation_euler = (math.radians(-82 * k if n in (0, 2) else 82 * k), 0, 0)
        s.corpo.location.z = .62 - .36 * k; return s


class Cachorro:
    def __init__(s, tam=1.0, cor=(.05, .045, .04), peito=None, semente=1, fios=1.0, olho=None):
        s.raiz = eixo("cachorro"); s.raiz.scale = (tam,) * 3; m = feltro(cor); s.corpo = eixo("corpo", s.raiz, (0, 0, .46)); c = bola(.19, m, s.corpo, esc=(.78, 1.9, .9), semente=semente, sub=4); pelo(c, 9000 * fios, .035, m, .003, .5); s.patas = []
        if peito: q = bola(.14, feltro(peito), s.corpo, (0, -.25, -.03), (.8, .8, 1)); pelo(q, 700 * fios, .03, feltro(peito), .004, .5)
        for x in (-.09, .09):
            for y in (-.24, .26): q = eixo("pata", s.corpo, (x, y, -.06)); capsula(.042, .37, m, q, .032); s.patas.append(q)
        s.cabeca = eixo("cabeca", s.corpo, (0, -.36, .20)); entre((0, -.20, .04), (0, -.36, .20), .095, m, s.corpo, .08); b = bola(.115, m, s.cabeca, (0, -.03, .03), (.9, 1, .9)); pelo(b, 900 * fios, .02, m, .004, .5); entre((0, -.10, .01), (0, -.23, -.02), .055, m, s.cabeca, .042); bola(.022, liso((.01, .01, .01), .3), s.cabeca, (0, -.28, .0), sub=2)
        for x in (-1, 1):
            o = capsula(.036, .10, m, s.cabeca, .012); aponta(o, V((x * .065, .0, .10)), V((x * .085, .03, .21))); bola(.015, luz_propria(olho, 6) if olho else liso((.012, .009, .008), .12), s.cabeca, (x * .048, -.125, .055), sub=2, amassa=0)
        s.rabo = eixo("rabo", s.corpo, (0, .34, .06)); r = capsula(.035, .30, m, s.rabo, .018); aponta(r, V((0, 0, 0)), V((0, .22, .18))); pelo(r, 500 * fios, .04, m, .004, .5)

    def em(s, x, y, z=0.0, graus=0.0): s.raiz.location = (x, y, z); s.raiz.rotation_euler = (0, 0, math.radians(graus)); return s
    def passo(s, fase, forca=1.0):
        for k, q in enumerate(s.patas): q.rotation_euler = (math.radians(30 * forca) * math.sin(2 * math.pi * (fase + (0, .5, .5, 0)[k])), 0, 0)
        s.corpo.location.z = .46 + .03 * forca * abs(math.sin(2 * math.pi * fase)); return s
    def senta(s): s.corpo.rotation_euler = (math.radians(-28), 0, 0); s.corpo.location.z = .38; s.patas[1].rotation_euler = s.patas[3].rotation_euler = (math.radians(-70), 0, 0); s.patas[0].rotation_euler = s.patas[2].rotation_euler = (math.radians(28), 0, 0); s.cabeca.rotation_euler = (math.radians(26), 0, 0); return s
