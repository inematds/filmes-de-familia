"""O lugar: céu, coxilhas, capim, chuva, neblina, estrelas, nuvens de lã e poeira."""
import math
from base import *

CEUS = {   # zênite, meio, horizonte, luz do ambiente
 "tardinha": ((.10, .13, .26), (.52, .30, .28), (.95, .50, .24), .55), "noite": ((.006, .010, .026), (.014, .022, .050), (.035, .048, .085), .75),
 "tempestade": ((.018, .024, .034), (.042, .054, .068), (.085, .10, .115), .8), "manha": ((.22, .36, .58), (.55, .62, .68), (.98, .80, .58), .75),
 "geada": ((.36, .44, .55), (.62, .67, .72), (.88, .82, .76), .8), "seca": ((.42, .46, .48), (.78, .68, .50), (.98, .80, .52), .85), "nublado": ((.30, .34, .39), (.46, .49, .52), (.62, .63, .62), .8),
 "madrugada": ((.03, .05, .12), (.12, .15, .26), (.45, .32, .30), .7)}


def ceu(nome="tardinha", estrelas=0.0, forca=1.0, luz=None):
    """Degradê do céu + névoa da mesma cor do horizonte. Chame ANTES de criar os objetos."""
    z, m, h, amb = CEUS[nome]; w = bpy.data.worlds.new("ceu"); bpy.context.scene.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links; n.clear()
    co = n.new("ShaderNodeTexCoord"); sp = n.new("ShaderNodeSeparateXYZ"); r = n.new("ShaderNodeValToRGB"); l.new(co.outputs["Generated"], sp.inputs[0]); l.new(sp.outputs[2], r.inputs[0]); e = r.color_ramp.elements
    e[0].position = 0; e[0].color = (*h, 1); e[1].position = .62; e[1].color = (*z, 1); q = e.new(.16); q.color = (*m, 1)
    b1, b2 = n.new("ShaderNodeBackground"), n.new("ShaderNodeBackground"); b1.inputs[1].default_value = forca; b2.inputs[1].default_value = amb if luz is None else luz; lp = n.new("ShaderNodeLightPath"); mx = n.new("ShaderNodeMixShader"); o = n.new("ShaderNodeOutputWorld")
    l.new(r.outputs[0], b1.inputs[0]); l.new(r.outputs[0], b2.inputs[0]); l.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); l.new(b2.outputs[0], mx.inputs[1]); l.new(b1.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0])
    meio = [mistura(a, b, .35) * forca for a, b in zip(h, m)]; nevoa(meio, 16, 190 if nome != "tempestade" else 70, .93)
    if estrelas:
        rd = random.Random(3); bm = bmesh.new()
        for _ in range(int(520 * estrelas)):
            a, el = rd.uniform(0, 2 * math.pi), math.asin(rd.uniform(.05, .98)); p = V((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el))) * 600; bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rd.uniform(.35, 1.25) ** 1.6, matrix=Matrix.Translation(p))
        malha("estrelas", bm, luz_propria((1, .95, .85), 2.2, False))
    return w


def altura(x, y, onda=1.0, semente=0):
    """O relevo da coxilha: macio, plano perto da origem."""
    p = V((x * .018 + semente * 9.1, y * .018, semente * 3.3)); d = math.hypot(x, y); plano = suave((d - 7) / 26)
    return (noise.noise(p) * 7 + noise.noise(p * 2.7) * 1.6) * onda * plano + noise.noise(V((x * .35, y * .35, 5))) * .05


def campo(cor=(.115, .135, .05), capim=(.20, .20, .075), onda=1.0, semente=0, fios=260000, alto=.12, raio=14, tam=220, centro=(0, 0), molhado=0.0, racha=0.0):
    """Chão de feltro com capim perto da câmera. Devolve chao(x, y), a altura em cada ponto."""
    H = lambda x, y: altura(x, y, onda, semente); mt = feltro(cor, var=.35, grao=7, relevo=.5, molhado=molhado)
    if racha: rachado(mt, racha)
    bm = bmesh.new(); N = 150; g = lambda k: math.copysign(abs(k / N * 2 - 1) ** 2.2, k / N * 2 - 1) * tam; X = [[bm.verts.new((g(i) + centro[0], g(j) + centro[1], H(g(i) + centro[0], g(j) + centro[1]))) for j in range(N + 1)] for i in range(N + 1)]
    for i in range(N):
        for j in range(N): bm.faces.new((X[i][j], X[i + 1][j], X[i + 1][j + 1], X[i][j + 1]))
    malha("chao", bm, mt)
    if fios:
        bm = bmesh.new(); M = 90; X = {}
        for i in range(M + 1):
            for j in range(M + 1):
                x, y = (i / M * 2 - 1) * raio, (j / M * 2 - 1) * raio
                if math.hypot(x, y) < raio: X[i, j] = bm.verts.new((x + centro[0], y + centro[1], H(x + centro[0], y + centro[1]) + .004))
        for (i, j) in list(X):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if all(k in X for k in q): bm.faces.new([X[k] for k in q])
        o = malha("capim", bm, mt); mc = feltro(capim, var=.4, grao=3, relevo=0, molhado=molhado); pelo(o, fios, alto, mc, .0075, 1.1, semente=semente + 4)
    return H


def rachado(m, larg=.03):
    """Terra seca: placas separadas por fendas escuras."""
    n, l = m.node_tree.nodes, m.node_tree.links; b = next(x for x in n if x.type == "BSDF_PRINCIPLED"); cor = b.inputs["Base Color"].links[0].from_socket; co = n.new("ShaderNodeTexCoord"); r = n.new("ShaderNodeTexNoise"); r.inputs["Scale"].default_value = 1.8; r.inputs["Detail"].default_value = 4
    mv = n.new("ShaderNodeMixRGB"); mv.blend_type = "ADD"; mv.inputs[0].default_value = .22; l.new(co.outputs["Object"], r.inputs["Vector"]); l.new(co.outputs["Object"], mv.inputs[1]); l.new(r.outputs["Color"], mv.inputs[2])
    v = n.new("ShaderNodeTexVoronoi"); v.feature = "DISTANCE_TO_EDGE"; v.inputs["Scale"].default_value = 2.1; l.new(mv.outputs[0], v.inputs["Vector"]); mr = n.new("ShaderNodeMapRange"); mr.inputs[1].default_value = larg * .4; mr.inputs[2].default_value = larg * 1.6; l.new(v.outputs["Distance"], mr.inputs[0])
    mx = n.new("ShaderNodeMixRGB"); mx.inputs[1].default_value = (.055, .032, .018, 1); l.new(mr.outputs[0], mx.inputs[0]); l.new(cor, mx.inputs[2]); l.new(mx.outputs[0], b.inputs["Base Color"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .9; bp.inputs["Distance"].default_value = .05; l.new(mr.outputs[0], bp.inputs["Height"]); l.new(b.inputs["Normal"].links[0].from_socket, bp.inputs["Normal"]); l.new(bp.outputs[0], b.inputs["Normal"])


def tufos(H, n, area, cor=(.24, .22, .09), alto=.42, semente=1, longe=(), evita=lambda x, y: False):
    """Touceiras de capim alto espalhadas em area = (x0, x1, y0, y1)."""
    r = random.Random(semente); m = feltro(cor, var=.35, relevo=0)
    for k in range(n):
        x, y = r.uniform(*area[:2]), r.uniform(*area[2:])
        if evita(x, y): continue
        o = bola(.10, m, None, (x, y, H(x, y) - .03), (1, 1, .5), sub=2, semente=k); pelo(o, 420, alto * r.uniform(.6, 1.2), m, .007, .9, semente=k)


def nuvens(n=9, y=170, alto=(38, 75), larg=190, cor=(.8, .55, .45), semente=2, tam=1.0):
    r = random.Random(semente); m = feltro(cor, var=.1, relevo=.6, grao=1.2, brilho=.12)
    for k in range(n):
        x, z = r.uniform(-larg, larg), r.uniform(*alto)
        for j in range(r.randint(4, 7)): bola(r.uniform(3.5, 8) * tam, m, None, (x + (j - 3) * 6.5 * tam + r.uniform(-2, 2), y + r.uniform(-6, 6), z + r.uniform(-1.6, 1.6)), (1.5, .8, .55), sub=3, amassa=.12, semente=k * 9 + j)


class Chuva:
    """Riscos de chuva em volta de um ponto. Chame anda(t) a cada quadro."""
    def __init__(s, centro=(0, 0, 0), n=3000, raio=7, vento=.22, cor=(.55, .65, .78), forca=.32, alto=7.0, grosso=.0013, semente=1, atras=-99):
        r = random.Random(semente); s.alto = alto; s.vento = vento; s.v = 11.0; m = luz_propria(cor, forca, False); m.blend_method = "BLEND"; s.c = V(centro); bm = bmesh.new()
        for _ in range(n):
            x, y, z, L = r.uniform(-raio, raio), r.uniform(-raio, raio), r.uniform(0, alto), r.uniform(.22, .5); d = V((-vento * L, 0, L))
            if y + centro[1] < atras: continue                                   # nada de risco grosso colado na lente
            for up in (0, alto): p = V((x - vento * up, y, z + up)); q = V((grosso, 0, 0)); u = V((0, grosso, 0)); f = [bm.verts.new(a) for a in (p - q, p + q, p + q + d, p - q + d)]; bm.faces.new(f)
        s.o = malha("chuva", bm, m, liso_=False); s.o.visible_shadow = False; s.anda(0)
    def anda(s, t): d = (t * s.v) % s.alto; s.o.location = s.c + V((s.vento * d, 0, -d)); return s


class Flocos:
    """Coisas leves no ar: poeira, geada, fagulha, fiapo de lã."""
    def __init__(s, centro=(0, 0, 1.5), n=120, raio=4, cor=(1, .8, .5), forca=1.2, tam=.008, vel=(.15, 0, .05), semente=1):
        r = random.Random(semente); m = luz_propria(cor, forca, False); s.c, s.v, s.R = V(centro), V(vel), raio; s.L = []
        for _ in range(n): o = bola(tam * r.uniform(.5, 1.4), m, sub=1, amassa=0); s.L.append((o, V([r.uniform(-raio, raio) for _ in range(3)]), r.uniform(0, 6.28)))
    def anda(s, t):
        for o, p, f in s.L: q = p + s.v * t + V((math.sin(t * .9 + f), math.cos(t * .7 + f), math.sin(t * .6 + 2 * f))) * .10; o.location = s.c + V([(a + s.R) % (2 * s.R) - s.R for a in q])
        return s


def lua(pos=(-120, 420, 190), raio=16, cor=(1, .95, .82), forca=1.6): return bola(raio, luz_propria(cor, forca, False), None, pos, sub=4, amassa=0)
