"""O elenco e o lugar de "O Coração do Alemão": tudo o que se repete de uma cena para a outra mora aqui."""
import math
from mundo import *; from gente import *; from bichos import *; from coisas import *

GRAXA = (.035, .03, .028)
LARANJA = (.80, .135, .012)
CLARA, MARROM = (.72, .44, .34), (.30, .165, .10)
LOIRO, CREME, MARFIM = (.60, .335, .095), (.76, .68, .52), (.78, .73, .62)
AZUL = (.13, .20, .29)
CIMENTO = (.34, .34, .33)


# ====================================================================
# Ajudas
# ====================================================================
class Lugar:
    """O que cada lugar ou conjunto de luzes devolve: L.H, L.carro, L.luz... O que não existe fica None."""
    def __init__(s, H=None, porta=None, bicicleta=None, carro=None, branco=None, luz=None, luz_oficina=None, luz_casa=None, sol=None, portao=None, frente=None, contra=None):
        s.H, s.porta, s.bicicleta, s.carro, s.branco = H, porta, bicicleta, carro, branco
        s.luz, s.luz_oficina, s.luz_casa = luz, luz_oficina, luz_casa
        s.sol, s.portao, s.frente, s.contra = sol, portao, frente, contra


def mostra(o, sim=True):
    """Mostra ou esconde um objeto e tudo o que está preso nele. Pode ser chamada dentro de quadro(t)."""
    for q in (o, *o.children_recursive): q.hide_render = not sim
    return o


def aro(raio, gros, mat, pai=None, pos=(0, 0, 0), rot=(0, 0, 0), lados=36):
    """Anel deitado (eixo z). Com rot=(pi/2, 0, 0) fica em pé, de frente para -Y."""
    P = [(raio + gros * math.cos(2 * math.pi * k / 8), gros * math.sin(2 * math.pi * k / 8)) for k in range(9)]
    o = torno(P, mat, pai, pos, lados=lados, nome="aro"); o.rotation_euler = rot; return o


def casca(perfil, mat, pai=None, pos=(0, 0, 0), sentido=1, gros=.014, n=28, gomos=0, nome="casca"):
    """Folha curva em volta do corpo. perfil = [(rx, ry, cy, z, abertura em graus)]; sentido 1 = costas, -1 = frente."""
    bm = bmesh.new(); aneis = []
    for rx, ry, cy, z, ab in perfil:
        fora, dentro = [], []
        for i in range(n + 1):
            a = math.radians(ab) * (2 * i / n - 1); g = .005 * math.cos(a * gomos) if gomos else 0
            fora.append(bm.verts.new(((rx + g) * math.sin(a), cy + sentido * (ry + g) * math.cos(a), z)))
            dentro.append(bm.verts.new(((rx - gros) * math.sin(a), cy + sentido * (ry - gros) * math.cos(a), z)))
        aneis.append(fora + dentro[::-1])
    m = 2 * (n + 1)
    for a, b in zip(aneis, aneis[1:]):
        for k in range(m): bm.faces.new((a[k], a[(k + 1) % m], b[(k + 1) % m], b[k]))
    for q in (aneis[0], aneis[-1]):
        for i in range(n): bm.faces.new((q[i], q[i + 1], q[m - 2 - i], q[m - 1 - i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return malha(nome, bm, mat, pai, pos)


def raio_na_malha(o, orig, dire):
    """O primeiro ponto da malha de o atingido pelo raio, e a normal ali. (None, None) se não acerta."""
    P = [v.co.copy() for v in o.data.vertices]; perto, ponto, normal = 1e9, None, None
    for f in o.data.polygons:
        ids = list(f.vertices)
        for j in range(1, len(ids) - 1):
            a = P[ids[0]]; e1, e2 = P[ids[j]] - a, P[ids[j + 1]] - a; h = dire.cross(e2); det = e1.dot(h)
            if abs(det) < 1e-12: continue
            w = orig - a; u = w.dot(h) / det
            if u < -1e-6 or u > 1 + 1e-6: continue
            q = w.cross(e1); v = dire.dot(q) / det
            if v < -1e-6 or u + v > 1 + 1e-6: continue
            t = e2.dot(q) / det
            if 0 < t < perto: perto, ponto, normal = t, orig + dire * t, e1.cross(e2).normalized()
    return ponto, normal


def carimbo(o, ang, z):
    """Um eixo pousado na superfície de o, com y para fora. ang: 0 = costas, 90 = lado esquerdo, 180 = frente. z na medida do objeto."""
    a = math.radians(ang); d = V((math.sin(a), math.cos(a), 0)); p, n = raio_na_malha(o, d * 2 + V((0, 0, z)), -d)
    if p is None: p, n = d * .2 + V((0, 0, z)), d
    if n.dot(d) < 0: n = -n
    e = eixo("carimbo", o, p); e.rotation_mode = "QUATERNION"; e.rotation_quaternion = n.to_track_quat("Y", "Z"); return e


def marca_mao(p, ang=0, z=.18, gira=0, tam=1.0, visivel=False):
    """Marca preta de mão na roupa do tronco. ang: 0 = costas, 90 = lado esquerdo dele, -90 = direito. Use mostra(marca, t > ...)."""
    e = carimbo(p.roupa, ang, z); g = eixo("marca", e); g.rotation_euler = (0, math.radians(gira), 0); g.scale = (tam,) * 3; m = feltro(GRAXA, var=.15, relevo=.2)
    L = [bola(.046, m, g, (0, .008, 0), (1, .30, 1.05), sub=3, amassa=.05)]
    for k in range(4): x = -.036 + .024 * k; L.append(entre((x, .009, .040), (x * 1.35, .009, .092 + (.012 if k in (1, 2) else 0)), .0115, m, g))
    L.append(entre((.040, .009, .0), (.075, .009, .034), .012, m, g))
    for q in L: pelo(q, 260, .014, m, .0026, .6)
    return mostra(e, visivel)


def mancha(o, ang, z, tam=.035, semente=1):
    """Borrão de graxa na superfície de o (a roupa ou a saia)."""
    e = carimbo(o, ang, z); m = feltro(GRAXA, var=.2, relevo=.2); r = random.Random(semente)
    for k in range(3): pelo(bola(tam * r.uniform(.5, 1), m, e, (r.uniform(-1, 1) * tam, .006, r.uniform(-1, 1) * tam), (1.2, .28, .8), sub=2, amassa=.1, semente=semente + k), 160, .013, m, .0026, .6)
    return e


def deitado(p, x, y, z=.175, graus=0):
    """Deita de costas. (x, y) = os pés; com graus=0 a cabeça aponta para +X, o rosto para cima e a mão "e" fica do lado da câmera.
    Use no lugar de em()."""
    p.em(x, y, z, graus); M = Matrix(((0, 0, 1), (-1, 0, 0), (0, -1, 0))); p.raiz.rotation_euler = (Matrix.Rotation(math.radians(graus), 3, "Z") @ M).to_euler(); return p


def senta_em(p, x, y, topo, graus=0):
    """Senta a pessoa num assento cuja altura é topo. Vale por em() e senta() juntos."""
    p.em(x, y, topo - .45 * p.k, graus).senta(.45)
    if p.saia: p.saia.sentada(True)
    return p


def na_orelha(p, cel, lado="e"):
    """Celular no ouvido. Chame DEPOIS de olha()."""
    ossos(); x = p.bracos[lado][3]; R = p.R; M = p.cabeca.matrix_world
    p.mao(lado, tuple(M @ V((x * R * 1.55, -R * .30, R * .18))), cotovelo=(.9, -.3, -.8)); ossos(); M = p.cabeca.matrix_world
    cz = V((-x, 0, 0)); cy = V((0, .35, .94)).normalized(); cx = cy.cross(cz); Q = Matrix((cx, cy, cz)).transposed().to_quaternion()
    cel.raiz.location = M @ V((x * R * 1.17, -R * .12, R * .72)); cel.raiz.rotation_mode = "QUATERNION"; cel.raiz.rotation_quaternion = M.to_quaternion() @ Q; return p


# ====================================================================
# Peças do corpo e da roupa
# ====================================================================
def dedos(p, tam=1.0):
    for a, b, m, x in p.bracos.values():
        pele = m.children[0].data.materials[0]
        for k in range(4): dx = -.030 + .020 * k; entre((dx, 0, -.068), (dx * 1.25, -.010, -.118 - (.008 if k in (1, 2) else 0)), .0135, pele, m, .0115)
        m.scale = (tam,) * 3
    return p


def suja_maos(p, pele=CLARA):
    """Mão nua suja de graxa: a pele aparece entre as manchas pretas. Mão toda preta parece luva."""
    g = feltro(pele, var=.10, grao=46, relevo=.22).copy(); n, l = g.node_tree.nodes, g.node_tree.links
    rampa_ = next(x for x in n if x.type == "VALTORGB"); r = rampa_.color_ramp; ruido = rampa_.inputs[0].links[0].from_node
    ruido.inputs["Scale"].default_value = 24; ruido.inputs["Detail"].default_value = 3.5; ruido.inputs["Roughness"].default_value = .62
    ob, soma, co = n.new("ShaderNodeObjectInfo"), n.new("ShaderNodeVectorMath"), n.new("ShaderNodeTexCoord"); vz = n.new("ShaderNodeMath"); vz.operation = "MULTIPLY"; vz.inputs[1].default_value = 37
    l.new(ob.outputs["Random"], vz.inputs[0]); l.new(co.outputs["Object"], soma.inputs[0]); l.new(vz.outputs[0], soma.inputs[1]); l.new(soma.outputs[0], ruido.inputs["Vector"])      # cada dedo com a sua mancha
    r.elements[0].position = .0; r.elements[0].color = (*GRAXA, 1); r.elements[1].position = .70; r.elements[1].color = (*[c * .88 for c in pele], 1)
    e = r.elements.new(.42); e.color = (*GRAXA, 1); e = r.elements.new(.52); e.color = (*[c * .30 for c in pele], 1); e = r.elements.new(.60); e.color = (*[c * .62 for c in pele], 1)
    for a, b, m, x in p.bracos.values():
        for q in m.children: q.data.materials[0] = g
    return p


def sapatos(p, cor):
    """Troca só a cor do pé; a canela fica com a cor de bota."""
    m = feltro(cor, relevo=.2)
    for q, j in p.pernas:
        for o in j.children:
            if o.name.startswith("bola"): o.data.materials[0] = m
    return p


def no_rosto(p, dx, dy, dz):
    """Ponto na pele do rosto, na direção dada a partir do centro da cabeça."""
    n = V((dx, dy, dz)).normalized(); R = p.R; return V((n.x * R * .93, n.y * R * .95, R * .92 + n.z * R * 1.06))


def pinta_bochecha(p): return bola(p.R * .045, feltro((.17, .075, .045), relevo=.1), p.cabeca, no_rosto(p, .56, -.76, -.22), (1, .7, 1), sub=2, amassa=0)


def pinta_nariz(p, visivel=False):
    """A pinta de graxa na ponta do nariz. Fica em p.nariz: mostra(p.nariz, t > 2)."""
    R = p.R; r = R * (.17 if p.crianca else .23)
    p.nariz = bola(r * .66, feltro(GRAXA, var=.12, relevo=.2), p.cabeca, (0, -R * .99 - r * .52, R * .82), (.95, .85, .95), sub=3, amassa=.05); mostra(p.nariz, visivel); return p.nariz


class Saia:
    """Saia de torno presa no quadril. sentada(True) troca pela forma de quem está sentado ou agachado."""
    def __init__(s, p, cor, comp=.44, barra=.35, cintura=.205, pregas=12):
        m = feltro(cor); N = 10; s.r = lambda z: mistura(cintura, barra, limita(-z / comp) ** .8); P = [(cintura * .97, .05)] + [(s.r(-comp * k / N), -comp * k / N) for k in range(N + 1)]
        P += [(barra - .018, -comp + .004), (mistura(cintura, barra, .5) - .02, -comp * .5)]; s.pe = o = torno(P, m, p.corpo, (0, 0, p.quadril), lados=72, esc=(1, .88), amassa=.008, nome="saia")
        for v in o.data.vertices: k = 1 + .045 * limita(-v.co.z / comp) * math.cos(pregas * math.atan2(v.co.y, v.co.x)); v.co.x *= k; v.co.y *= k
        o.data.update(); pelo(o, 16000, .016, m, .0024, .7)
        s.sent = bola(1, m, p.corpo, (0, -.17, p.quadril - .015), (.29, .37, .165), sub=4, amassa=.012, nome="saia_sentada"); pelo(s.sent, 11000, .016, m, .0024, .7); s.sentada(False)
    def sentada(s, sim=True): mostra(s.pe, not sim); mostra(s.sent, sim); return s


def cabelo_longo(p, cor, fim=-.10, onda=0.0, laco=None):
    """Cabelo solto atrás e dos lados, sem tapar o rosto. fim = altura da ponta, medida da base da cabeça."""
    R = p.R; P = []; m = feltro(cor, var=.22, grao=30)
    for k in range(19):
        z = mistura(R * 1.55, fim, k / 18); rr = R * 1.13 * (math.sqrt(max(.05, 1 - ((z - R) / (R * 1.13)) ** 2)) if z > R else 1); q = suave((R * .3 - z) / (R * 1.2)); w = onda * math.sin(z * 48) * limita((R - z) / R)
        P.append((rr * (1 - .10 * q) + w, rr + w, R * .10, z, mistura(112, 68, q)))
    c = casca(P, m, p.cabeca, gros=.026, n=40, gomos=15, nome="cabelo"); pelo(c, 12000, .024, m, .0026, .7)
    if laco:
        ml = feltro(laco, var=.08); y = R * 1.23 + .022; z = R * .55
        for x in (-1, 1):
            b = bola(.052, ml, p.cabeca, (x * .052, y, z + .006), (1.1, .42, .72), sub=3, amassa=.05); b.rotation_euler = (0, math.radians(-x * 14), 0); pelo(b, 500, .010, ml, .0022)
            caixa((.028, .010, .13), ml, p.cabeca, (x * .026, y + .004, z - .075), .004, rot=(0, math.radians(-x * 13), 0))
        bola(.021, ml, p.cabeca, (0, y + .012, z), sub=2)
    return c


def cabelo_crespo(p, cor):
    R = p.R; m = feltro(cor, var=.1); N = 46
    for k in range(N):
        nz = 1 - 2 * (k + .5) / N; r = math.sqrt(1 - nz * nz); a = k * 2.39996; nx, ny = r * math.cos(a), r * math.sin(a)
        if nz < -.15 or ny < -.62 or (ny < -.12 and nz < .60): continue
        b = bola(R * .33, m, p.cabeca, (nx * R * 1.02, R * .10 + ny * R * 1.0, R * 1.02 + nz * R * 1.08), sub=2, amassa=.08, semente=k); pelo(b, 650, .030, m, .0032, 1.0, cacho=.008, semente=k + 1)


def oculos(p):
    R = p.R; m = liso((.10, .075, .045), .3, .8); y, z = -R * 1.03, R * 1.02
    for x in (-1, 1): aro(R * .25, R * .017, m, p.cabeca, (x * R * .36, y, z), (math.pi / 2, 0, 0)); entre((x * R * .61, y, z), (x * R * .97, 0, z + R * .02), R * .015, m, p.cabeca)
    entre((-R * .11, y, z + R * .03), (R * .11, y, z + R * .03), R * .017, m, p.cabeca)


# ====================================================================
# O elenco
# ====================================================================
def pessoa(altura, pele=CLARA, maos=1.0, sujas=False, **k):
    p = Pessoa(altura, pele=pele, **{"chapeu": None, "roupa": "camisa", **k}); p.saia = None; dedos(p, maos)
    if sujas: suja_maos(p, pele)
    return p


def alemao38(nariz=False):
    """p.nariz = a pinta de graxa, escondida até mostra(p.nariz)."""
    p = pessoa(1.86, maos=1.2, sujas=True, cor_roupa=AZUL, calca=AZUL, bota=(.035, .032, .032), cabelo=(.10, .06, .04), corte="nenhum", semente=1)
    p.roupa.scale = (1.14, 1.08, 1); p.ombro = (.225, .545); p.mao("d", None).mao("e", None); m, z = feltro([c * .72 for c in AZUL]), liso((.45, .43, .38), .4, .7)
    for x in (-1, 1): caixa((.085, .028, .085), m, p.tronco, (x * .095, -.150, .40), .010, rot=(0, 0, math.radians(x * 14)))
    entre((0, -.172, .06), (0, -.166, .52), .006, z, p.tronco); torno([(.085, .69), (.125, .70), (.150, .655), (.135, .615)], m, p.tronco, lados=28, amassa=.01)
    pinta_bochecha(p); pinta_nariz(p, nariz); return p


def alemao7():
    p = pessoa(1.18, crianca=True, cor_roupa=(.50, .50, .49), calca=(.055, .08, .15), bota=CLARA, cabelo=LOIRO, corte="curto", semente=2)
    sapatos(p, (.15, .09, .055)); pinta_bochecha(p); return p


def avo40():
    return pessoa(1.76, maos=1.15, sujas=True, cor_roupa=(.13, .13, .135), calca=(.17, .11, .07), cabelo=(.30, .19, .10), bigode=(.22, .125, .065), semente=3)


def avoa37():
    c = (.12, .20, .36); p = pessoa(1.66, cor_roupa=c, calca=c, cabelo=(.20, .115, .065), corte="coque", semente=4); s = p.saia = Saia(p, c, .68, .36); m = feltro((.74, .73, .69), var=.08)
    a = casca([(s.r(z) + .030, (s.r(z) + .030) * .88, 0, z, 52) for z in (.02, -.08, -.18, -.28, -.38, -.48)], m, p.corpo, (0, 0, p.quadril), -1, .012); pelo(a, 4000, .012, m, .0022)
    b = casca([(.212, .166, 0, z, 34) for z in (.0, .12, .24, .36, .42)], m, p.tronco, sentido=-1, gros=.012); pelo(b, 2000, .012, m, .0022)
    torno([(.212, .0), (.222, .01), (.222, .045), (.212, .055)], m, p.tronco, lados=40, esc=(1, .80))
    for x in (-1, 1): entre((x * .10, -.150, .42), (x * .09, -.085, .63), .012, m, p.tronco)
    return p


def vizinho():
    return pessoa(1.72, MARROM, cor_roupa=(.52, .44, .31), calca=(.17, .15, .12), cabelo=(.30, .29, .27), chapeu="gaucho", cor_chapeu=(.62, .47, .22), semente=5)


def mulher_xale():
    p = pessoa(1.58, MARROM, roupa="poncho", cor_roupa=(.21, .12, .07), faixa=(.33, .21, .13), camisa=(.34, .28, .22), calca=(.12, .10, .09), cabelo=(.42, .41, .39), corte="coque", semente=6)
    p.saia = Saia(p, (.15, .125, .12), .68, .35, .23); return p


def cliente():
    return pessoa(1.75, (.64, .40, .29), roupa="casaco", cor_roupa=(.045, .065, .14), faixa=(.58, .57, .54), calca=(.07, .075, .09), cabelo=(.38, .37, .36), semente=7)


def senhor():
    return pessoa(1.70, (.62, .39, .28), cor_roupa=(.53, .45, .33), calca=(.18, .115, .07), cabelo=(.70, .69, .66), semente=8)


def senhora():
    """p.marca = a marca preta de mão nas costas do casaquinho: mostra(p.marca, t > ...)."""
    p = pessoa(1.50, MARROM, roupa="casaco", cor_roupa=(.38, .56, .72), faixa=(.48, .65, .78), calca=(.28, .28, .29), bota=(.10, .08, .07), cabelo=(.76, .75, .72), semente=9)
    cabelo_crespo(p, (.76, .75, .72)); oculos(p); p.saia = Saia(p, (.28, .28, .29), .56, .32, .22); p.marca = marca_mao(p, 0, .30, 10); return p


def teca4(nariz=False):
    c = (.50, .51, .52); p = pessoa(1.02, crianca=True, cor_roupa=(.76, .75, .72), calca=c, bota=(.70, .68, .62), cabelo=LOIRO, semente=10); m = feltro(c)
    b = torno([(.192, -.07), (.204, -.05), (.206, .04), (.204, .12), (.190, .125)], m, p.tronco, lados=40, esc=(1, .80), amassa=.008); pelo(b, 4000, .014, m, .0022)
    f = casca([(.208, .168, 0, z, 36) for z in (.10, .18, .26, .34, .38)], m, p.tronco, sentido=-1, gros=.014); pelo(f, 2000, .012, m, .0022)
    for x in (-1, 1):
        A = [V((x * a, y, z)) for a, y, z in ((.095, -.155, .36), (.095, -.150, .53), (.09, -.075, .645), (.09, .075, .645), (.09, .150, .53), (.07, .160, .11))]
        for q, w in zip(A, A[1:]): entre(q, w, .014, m, p.tronco)
        bola(.016, liso((.50, .40, .22), .35, .7), p.tronco, (x * .095, -.172, .355), (1, .5, 1), sub=2, amassa=0)
    sapatos(p, (.55, .30, .26)); cabelo_longo(p, LOIRO, -.05, .010); pinta_nariz(p, nariz); return p


def teca8(sujas=False, manchado=False, nariz=False):
    """p.nariz = pinta; p.marcas = duas marcas de mão nas costas, abaixo do cabelo, escondidas até mostra(). C26: sujas. C27: sujas, manchado, nariz."""
    p = pessoa(1.30, crianca=True, sujas=sujas, cor_roupa=MARFIM, calca=CREME, bota=(.74, .68, .56), cabelo=LOIRO, semente=11); p.saia = Saia(p, MARFIM, .44, .36, .20)
    torno([(.196, -.01), (.210, .0), (.210, .035), (.196, .045)], feltro(CREME), p.tronco, lados=40, esc=(1, .80)); sapatos(p, (.66, .57, .42))
    cabelo_longo(p, LOIRO, -.34, .006, CREME); pinta_nariz(p, nariz); p.marcas = [marca_mao(p, 28, .20, -18), marca_mao(p, -28, .15, 18)]
    if manchado:
        for k, (a, z) in enumerate(((148, .13), (156, .19), (222, .40))): mancha(p.roupa, a, z, (.034, .022, .026)[k], k + 1)
        for k, (a, z) in enumerate(((216, -.10), (224, -.17), (150, -.33))): mancha(p.saia.pe, a, z, (.050, .032, .036)[k], k + 5)
    return p


def mae35():
    p = pessoa(1.72, cor_roupa=(.56, .56, .57), calca=(.70, .63, .50), bota=(.55, .45, .33), cabelo=(.64, .42, .15), semente=12); cabelo_longo(p, (.64, .42, .15), -.09)
    aro(.118, .006, liso((.72, .55, .25), .25, .9), p.tronco, (0, -.012, .655)); return p


# ====================================================================
# Os objetos
# ====================================================================
def pano(forma="mao", pai=None):
    """O pano laranja. "mao": pende da origem; "chao": caído, origem embaixo no centro; "ombro": dobrado sobre o ombro, origem no alto,
    frente e costas em y; "dobrado": pacotinho, origem no centro."""
    r = eixo("pano", pai); m = feltro(LARANJA, var=.16, grao=44)
    if forma == "dobrado":
        for k in range(3): pelo(caixa((.17 - .008 * k, .12, .016), m, r, (0, .003 * k, -.016 + .016 * k), .007, .003, k), 500, .008, m, .002)
        return r
    bm = bmesh.new(); N = 26; X = {}
    for i in range(N + 1):
        for j in range(N + 1):
            u, v = i / N * 2 - 1, j / N
            if forma == "chao":
                w = v * 2 - 1; q = noise.noise(V((u * 1.7, w * 1.7, 3))); c = V((u * .21 * (1 - .18 * abs(w)) + q * .04, w * .17 + .03 * math.sin(u * 3), .012 + .055 * abs(noise.noise(V((u * 2.4, w * 2.0, 8)))) + .018 * (1 + math.sin(u * 7 + w * 3)) * .5))
            elif forma == "ombro":
                w = (v * 2 - 1) * .27; a = min(abs(w) / .085, math.pi / 2); s = 1 if w > 0 else -1; resto = max(0, abs(w) - .085 * math.pi / 2)
                c = V((u * (.055 + .10 * resto) + .006 * math.sin(w * 30), s * (.085 * math.sin(a) + .010 * math.sin(u * 7) * min(1, resto * 9)), -.085 * (1 - math.cos(a)) - resto))
            else: c = V((u * (.022 + .125 * v ** .7), (.010 + .022 * v) * math.sin(u * 8 + v * 2), .02 - .34 * v - .035 * abs(u) * v))
            X[i, j] = bm.verts.new(c)
    for i in range(N):
        for j in range(N): bm.faces.new((X[i, j], X[i + 1, j], X[i + 1, j + 1], X[i, j + 1]))
    o = malha("pano", bm, m, r); md = o.modifiers.new("grossura", "SOLIDIFY"); md.thickness = .007; md.offset = 0; pelo(o, 2600, .008, m, .002, .6); return r


class Celular:
    """Origem no centro, deitado, tela para cima (+z), comprimento em y. lig(k) acende a tela de 0 a 1."""
    def __init__(s, forca=2.2):
        s.raiz = eixo("celular"); s.forca = forca; caixa((.078, .156, .011), liso((.012, .012, .014), .25), s.raiz, chanfro=.005); s.m = luz_propria((.35, .62, 1), 0, False)
        caixa((.068, .140, .002), s.m, s.raiz, (0, 0, .0062), 0); s.luz = lampada((0, 0, .07), forca, (.35, .60, 1), .05, s.raiz); s.lig(0)
    def em(s, p, rot=(0, 0, 0)): s.raiz.location = V(p); s.raiz.rotation_mode = "XYZ"; s.raiz.rotation_euler = rot; return s
    def lig(s, k): s.m.node_tree.nodes["Emission"].inputs[1].default_value = .015 + 2.6 * k; s.luz.data.energy = s.forca * k; return s


class Lanterna:
    """aponta(mão, alvo) põe a lanterna na mão e o facho no alvo."""
    def __init__(s, forca=260, cor=(1, .86, .62), abre=38):
        s.raiz = eixo("lanterna"); s.raiz.rotation_mode = "QUATERNION"; m = liso((.05, .05, .055), .35, .6)
        torno([(.0, .10), (.021, .10), (.022, -.05), (.038, -.09), (.040, -.12), (.034, -.12)], m, s.raiz, lados=24); s.vidro = torno([(.0, -.116), (.034, -.116)], luz_propria(cor, 14, False), s.raiz, lados=24)
        d = bpy.data.lights.new("facho", "SPOT"); d.energy = forca; d.color = cor; d.spot_size = math.radians(abre); d.spot_blend = .55; d.shadow_soft_size = .03; d.shadow_buffer_clip_start = .03
        s.luz = liga(bpy.data.objects.new("facho", d), s.raiz); s.luz.location = (0, 0, -.135)
    def aponta(s, p, alvo): s.raiz.location = V(p); s.raiz.rotation_quaternion = (V(alvo) - V(p)).to_track_quat("-Z", "Y"); return s


def chave(tam=1.0):
    """Chave de boca. Origem no meio do cabo, comprimento em z, chata em y."""
    r = eixo("chave"); r.scale = (tam,) * 3; m = liso((.50, .51, .53), .28, .9); caixa((.020, .009, .17), m, r, chanfro=.004); aro(.019, .008, m, r, (0, 0, -.100), (math.pi / 2, 0, 0), 24); bola(.022, m, r, (0, 0, .090), (1, .32, .8), sub=2, amassa=0)
    for x in (-1, 1): entre((x * .015, 0, .094), (x * .017, 0, .122), .0075, m, r)
    return r


def notas(n=3, semente=1):
    """Notas amassadas. Origem no centro, compridas em x."""
    r = eixo("notas"); q = random.Random(semente)
    for k in range(n):
        o = caixa((.135, .062, .003), feltro(((.34, .46, .33), (.50, .42, .28), (.34, .42, .50))[k % 3], var=.12, relevo=.15), r, (q.uniform(-.012, .012), q.uniform(-.01, .01), .006 * k), 0, .010, semente + k); o.rotation_euler = (q.uniform(-.1, .1), q.uniform(-.1, .1), q.uniform(-.35, .35))
    return r


def pao(raio=.15):
    """Pão redondo. Origem no centro."""
    r = eixo("pao"); m = feltro((.56, .30, .11), var=.28, grao=16, relevo=.4); bola(raio, m, r, esc=(1, 1, .58), sub=4, amassa=.03); c = feltro((.80, .62, .36), var=.12)
    for k in (-1, 0, 1): x = k * raio * .38; L = raio * (.50 if k else .62); z = raio * (.50 if k else .56); e = bola(1, c, r, (x, 0, z), (raio * .055, L, raio * .055), sub=3, amassa=0); e.rotation_euler = (0, math.radians(k * 16), 0)
    return r


def bicicleta(cor=(.36, .07, .05)):
    """Em pé, ao comprido em x, frente para +X. Origem no chão, no meio."""
    r = eixo("bicicleta"); m, a, b = liso(cor, .35, .2), liso((.48, .48, .48), .3, .9), feltro((.03, .028, .027), relevo=.2)
    for x in (-.50, .50):
        aro(.30, .022, b, r, (x, 0, .322), (math.pi / 2, 0, 0), 48); aro(.272, .009, a, r, (x, 0, .322), (math.pi / 2, 0, 0), 48); entre((x, -.05, .322), (x, .05, .322), .017, a, r)
        for k in range(12): g = math.pi * k / 6; entre((x, 0, .322), (x + .27 * math.cos(g), 0, .322 + .27 * math.sin(g)), .0022, a, r)
    P = dict(eixo=V((-.06, 0, .30)), banco=V((-.20, 0, .74)), alto=V((.34, 0, .74)), baixo=V((.37, 0, .62)))
    for q, w in ((P["eixo"], P["banco"]), (P["banco"], P["alto"]), (P["eixo"], P["baixo"]), (P["alto"], P["baixo"])): entre(q, w, .016, m, r)
    for y in (-.045, .045): entre(P["eixo"] + V((0, y, 0)), (-.50, y, .322), .010, m, r); entre(P["banco"] + V((0, y * .4, -.03)), (-.50, y, .322), .009, m, r); entre(P["baixo"] + V((0, y * .6, 0)), (.50, y, .322), .011, m, r)
    entre(P["banco"], (-.225, 0, .84), .012, a, r); bola(.10, feltro((.10, .055, .035)), r, (-.22, 0, .865), (1.35, .72, .36)); entre(P["alto"], (.325, 0, .88), .012, a, r); entre((.33, -.24, .90), (.33, .24, .90), .011, a, r)
    for y in (-1, 1): entre((.33, y * .24, .90), (.25, y * .27, .89), .017, b, r); entre((-.06, y * .06, .30), (-.06 + y * .12, y * .07, .30 - y * .10), .009, a, r); caixa((.08, .07, .018), b, r, (-.06 + y * .12, y * .11, .30 - y * .10), .005)
    aro(.075, .008, a, r, (-.06, -.045, .30), (math.pi / 2, 0, 0), 28); entre((-.16, -.04, .30), (-.20, -.20, .01), .009, a, r); return r


def bacia():
    """Bacia de metal com água. Origem no fundo."""
    r = eixo("bacia"); torno([(.0, .0), (.15, .0), (.215, .115), (.232, .118), (.230, .128), (.208, .122), (.145, .012), (.0, .012)], liso((.42, .43, .45), .32, .85), r, lados=40); torno([(.0, .075), (.183, .075)], liso((.10, .11, .115), .06), r, lados=40); return r


def sabao(): return caixa((.085, .055, .032), liso((.66, .60, .40), .4), None, (0, 0, 0), .012, .003)


def banquinho(pos=(0, 0, 0), alt=.42, cor=MADEIRA, raio=.18):
    r = eixo("banquinho", None, pos); m = feltro(cor, var=.25, grao=16); torno([(.0, alt - .045), (raio * .95, alt - .045), (raio, alt - .03), (raio, alt - .01), (raio * .95, alt), (.0, alt)], m, r, lados=36, amassa=.004)
    for k in range(4): a = math.pi / 4 + k * math.pi / 2; entre((raio * .55 * math.cos(a), raio * .55 * math.sin(a), alt - .04), (raio * .88 * math.cos(a), raio * .88 * math.sin(a), .015), .019, m, r)
    return r


def caixote(pos=(0, 0, 0), tam=(.56, .44, .34), graus=0):
    """Caixote de ripas; o topo fica em pos.z + tam[2]."""
    r = eixo("caixote", None, pos); r.rotation_euler = (0, 0, math.radians(graus)); w, f, h = tam; c = (.33, .22, .13); caixa((w - .06, f - .06, h - .04), feltro((.05, .035, .025)), r, (0, 0, h / 2), .01)
    for k in range(3):
        z = h * (k + .5) / 3
        for y in (-1, 1): tabua((w, .022, h / 3 - .02), c, r, (0, y * (f / 2 - .012), z), semente=k)
        for x in (-1, 1): tabua((.022, f - .03, h / 3 - .02), c, r, (x * (w / 2 - .012), 0, z), semente=k + 4)
    for k in range(4): tabua((w, f / 4 - .012, .024), c, r, (0, -f / 2 + f * (k + .5) / 4, h - .012), semente=k + 8)
    return r


def lampada_pendurada(x, y, z, forca=70, teto=3.6, cor=(1, .66, .32)):
    """Lâmpada de oficina; z = altura do bulbo. Devolve (raiz, luz)."""
    r = eixo("pendente", None, (x, y, z)); m = liso((.05, .075, .07), .45, .4); entre((0, 0, .16), (0, 0, teto - z), .006, liso((.02, .02, .02), .6), r)
    c = torno([(.025, .17), (.04, .13), (.17, .03), (.175, .02), (.165, .028), (.035, .12)], m, r, lados=32); c.visible_shadow = False
    b = bola(.036, luz_propria(cor, 14, False), r, (0, 0, .02), (1, 1, 1.2), amassa=0); b.visible_shadow = False; return r, lampada((0, 0, -.03), forca, cor, .06, r)


def pneu(pos, raio=.32, deitado_=True):
    m = feltro((.028, .027, .027), relevo=.4); o = torno([(raio * .58, -.08), (raio * .88, -.095), (raio, -.06), (raio, .06), (raio * .88, .095), (raio * .58, .08), (raio * .55, 0), (raio * .58, -.08)], m, None, pos, lados=36, nome="pneu")
    if not deitado_: o.rotation_euler = (0, math.pi / 2, 0)
    return o


class Carro:
    """Carro antigo; frente para -Y com graus=0 (90 = frente para +X). 3,9 m por 1,6 m. capo(graus) abre o capô, com a dobradiça no para-brisa.
    aberto=True deixa ver quem está dentro: senta_em(p, *c.ponto(*Carro.BANCO), c.graus)."""
    BANCO = (.34, .78, .50)

    def __init__(s, cor=(.52, .53, .53), farol=0.0, aberto=False):
        s.raiz = r = eixo("carro"); s.graus = 0; m, cr, pr = feltro(cor, var=.06, relevo=.10), liso((.55, .55, .56), .25, .9), feltro((.022, .021, .021), relevo=.2); vd = liso((.022, .028, .035), .12)
        caixa((1.62, 3.86, .40), m, r, (0, 0, .50), .12); caixa((1.60, 2.66, .27), m, r, (0, .60, .775), .09)
        for x in (-1, 1): caixa((.19, 1.24, .25), m, r, (x * .705, -1.27, .775), .08)
        caixa((1.60, .17, .25), m, r, (0, -1.84, .775), .07); caixa((1.24, 1.08, .06), feltro((.03, .03, .032)), r, (0, -1.24, .70), .01)
        mt = liso((.16, .165, .17), .45, .7); caixa((.50, .62, .15), mt, r, (0, -1.22, .78), .03); caixa((.24, .20, .13), feltro((.05, .05, .055)), r, (-.42, -1.00, .78), .02); bola(.075, feltro((.30, .07, .05)), r, (.40, -1.45, .79), (1, 1, .8)); torno([(.0, .87), (.13, .87), (.14, .855), (.14, .82)], pr, r, (0, -1.20, 0), lados=24)
        for x in (-.15, -.05, .05, .15): entre((x, -1.00, .84), (x * 1.8, -.76, .80), .012, pr, r)
        s.tampa = eixo("capo", r, (0, -.70, .895)); caixa((1.30, 1.12, .045), m, s.tampa, (0, -.56, 0), .02); caixa((1.18, 1.0, .02), feltro([c * .45 for c in cor]), s.tampa, (0, -.56, -.024), .008)
        # cabine: teto, colunas e vidros
        B = [(-.72, -.64, .89), (.72, -.64, .89), (.72, 1.50, .89), (-.72, 1.50, .89)]; T = [(-.60, -.14, 1.42), (.60, -.14, 1.42), (.60, 1.12, 1.42), (-.60, 1.12, 1.42)]; caixa((1.30, 1.40, .085), m, r, (0, .49, 1.445), .04)
        for a, b in zip(B, T): entre(a, b, .035, m, r)
        for x in (-1, 1): entre((x * .725, .42, .89), (x * .61, .46, 1.42), .032, m, r)
        def folha(f, mat):
            bm = bmesh.new(); bm.faces.new([bm.verts.new(q) for q in f]); o = malha("vidro", bm, mat, r, liso_=False); o.visible_shadow = False
        if aberto:
            v = vidro((.75, .85, .92), .07); est = feltro((.20, .16, .13))
            for f in ((B[0], B[1], T[1], T[0]), (B[2], B[3], T[3], T[2]), (B[0], T[0], T[3], B[3]), (B[1], T[1], T[2], B[2])): folha(f, v)
            caixa((1.25, .16, .36), est, r, (0, 1.12, 1.02), .06); [caixa((.50, .13, .34), est, r, (x, .10, 1.02), .05) for x in (-.34, .34)]
        else:
            bm = bmesh.new(); a, b = [bm.verts.new(q) for q in B], [bm.verts.new(q) for q in T]; bm.faces.new(a[::-1]); bm.faces.new(b)
            for k in range(4): bm.faces.new((a[k], a[(k + 1) % 4], b[(k + 1) % 4], b[k]))
            malha("vidros", bm, vd, r, liso_=False)
        # frente, traseira e lados
        for y in (-1.97, 1.97): caixa((1.60, .09, .11), cr, r, (0, y, .44), .035)
        caixa((.80, .03, .13), pr, r, (0, -1.932, .72), .01); [caixa((.78, .02, .010), cr, r, (0, -1.952, .68 + .04 * k), .003) for k in range(3)]
        mf = luz_propria((1, .86, .62), 5 * farol) if farol else liso((.62, .62, .58), .2)
        for x in (-1, 1):
            f = torno([(.0, .02), (.06, .016), (.095, .0)], mf, r, (x * .60, -1.935, .73), lados=28); f.rotation_euler = (math.pi / 2, 0, 0); aro(.10, .011, cr, r, (x * .60, -1.935, .73), (math.pi / 2, 0, 0), 28)
            caixa((.17, .03, .10), luz_propria((1, .04, .02), 2.5) if farol else liso((.32, .025, .02), .3), r, (x * .62, 1.935, .74), .01)
            if farol: lampada((x * .60, -2.15, .70), 16 * farol, (1, .82, .55), .08, r)
            for y in (-.60, .43, 1.35): caixa((.010, .012, .42), pr, r, (x * .808, y, .68), 0)
            for y in (.30, 1.22): caixa((.025, .13, .025), cr, r, (x * .815, y, .80), .008)
            for y in (-1.25, 1.22):
                w = torno([(.0, -.09), (.20, -.09), (.29, -.10), (.315, -.07), (.315, .07), (.29, .10), (.20, .09), (.0, .09)], pr, r, (x * .745, y, .315), lados=32); w.rotation_euler = (0, math.pi / 2, 0)
                c = torno([(.0, .035), (.07, .03), (.15, .012), (.175, .0)], cr, r, (x * .838, y, .315), lados=28); c.rotation_euler = (0, x * math.pi / 2, 0)
        s.capo(0)

    def em(s, x, y, z=0.0, graus=0.0): s.graus = graus; s.raiz.location = (x, y, z); s.raiz.rotation_euler = (0, 0, math.radians(graus)); return s
    def capo(s, g): s.tampa.rotation_euler = (math.radians(-g), 0, 0); return s
    def ponto(s, x, y, z): ossos(); return tuple(s.raiz.matrix_world @ V((x, y, z)))


# ====================================================================
# Peças de lugar
# ====================================================================
def parede_vao(x0, x1, y, alto, vao, mat, gros=.16):
    """Parede de frente para a câmera com um vão = (centro x, largura, altura)."""
    c, w, h = vao; a, b = c - w / 2, c + w / 2
    for t_, p in (((a - x0, gros, alto), ((x0 + a) / 2, y, alto / 2)), ((x1 - b, gros, alto), ((b + x1) / 2, y, alto / 2)), ((w, gros, alto - h), (c, y, (alto + h) / 2))): caixa(t_, mat, None, p, .01)


def ondulado(larg, alto, mat, pos, rot=0):
    """Chapa ondulada em pé, de frente para -Y; pos = o meio da base."""
    bm = bmesh.new(); n = int(larg / .018); L = []
    for k in range(n + 1): x = larg * (k / n - .5); y = .020 * math.sin(2 * math.pi * x / .11); L.append([bm.verts.new((x, y, z)) for z in (0, alto)])
    for a, b in zip(L, L[1:]): bm.faces.new((a[0], b[0], b[1], a[1]))
    o = malha("ondulado", bm, mat, None, pos); o.rotation_euler = (0, 0, math.radians(rot)); return o


def calcada(x0, x1, y0, y1, topo=0.0, cor=(.43, .42, .40), lado=1.3):
    """Placas de cimento com junta; topo = a altura onde se pisa."""
    caixa((x1 - x0, y1 - y0, .08), feltro((.12, .12, .115)), None, ((x0 + x1) / 2, (y0 + y1) / 2, topo - .058), 0); nx, ny = max(1, round((x1 - x0) / lado)), max(1, round((y1 - y0) / lado)); a, b = (x1 - x0) / nx, (y1 - y0) / ny; r = random.Random(5)
    for i in range(nx):
        for j in range(ny): f = r.uniform(.94, 1.05); caixa((a - .018, b - .018, .06), feltro([round(c * f, 2) for c in cor], var=.14, grao=8, relevo=.3), None, (x0 + a * (i + .5), y0 + b * (j + .5), topo - .03), .008)


def capim_faixa(H, x0, x1, y0, y1, fios, alto=.12, cor=(.20, .22, .08), semente=1):
    """Capim só num retângulo do chão."""
    bm = bmesh.new(); nx, ny = max(2, int((x1 - x0) / .3)), max(2, int((y1 - y0) / .3)); m = feltro(cor, var=.35, grao=5, relevo=.3); X = []
    for i in range(nx + 1): X.append([bm.verts.new((x, y, H(x, y) + .006)) for x, y in ((mistura(x0, x1, i / nx), mistura(y0, y1, j / ny)) for j in range(ny + 1))])
    for i in range(nx):
        for j in range(ny): bm.faces.new((X[i][j], X[i + 1][j], X[i + 1][j + 1], X[i][j + 1]))
    o = malha("capim", bm, m); pelo(o, fios, alto, m, .0065, 1.0, semente=semente); return o


def arbusto(x, y, z, tam=.6, cor=(.12, .22, .07), semente=1):
    m = feltro(cor, var=.35, grao=8, relevo=.6); r = random.Random(semente)
    for k in range(4): b = bola(tam * r.uniform(.55, .8), m, None, (x + r.uniform(-.6, .6) * tam, y + r.uniform(-.3, .3) * tam, z + tam * r.uniform(.35, .85)), sub=3, amassa=.08, semente=k + semente); pelo(b, 1500, .07, m, .008, 1, semente=k + 1)


def painel_ferramentas(x, y, z):
    """Quadro de ferramentas na parede; (x, y, z) = o centro."""
    r = eixo("ferramentas", None, (x, y, z)); caixa((2.7, .04, 1.05), feltro((.23, .17, .11), var=.2, grao=12), r, chanfro=.01); a, c = liso((.42, .43, .45), .32, .9), [liso(q, .45) for q in ((.45, .06, .04), (.06, .12, .28), (.55, .35, .05))]
    for k in range(8): L = .17 + .025 * k; px = -1.20 + .125 * k; entre((px, -.04, .40), (px, -.04, .40 - L), .011, a, r); aro(.019, .008, a, r, (px, -.04, .42), (math.pi / 2, 0, 0), 16); bola(.021, a, r, (px, -.04, .39 - L), (1, .4, 1), sub=2, amassa=0)
    for k in range(6): px = -1.18 + .13 * k; entre((px, -.045, -.10), (px, -.045, -.20), .019, c[k % 3], r); entre((px, -.045, -.20), (px, -.045, -.38), .006, a, r)
    for k in range(3): px = .02 + .23 * k; entre((px, -.045, .34), (px, -.045, .06), .014, feltro((.36, .22, .11)), r); caixa((.13, .045, .045), a, r, (px, -.05, .36), .01)
    caixa((.44, .010, .10), a, r, (.98, -.04, .24), .003, rot=(0, math.radians(8), 0)); caixa((.12, .03, .13), feltro((.36, .20, .10)), r, (.72, -.045, .27), .02)
    for k in range(3): aro(.10 - .02 * k, .012, c[k], r, (.05 + .30 * k, -.045, -.22), (math.pi / 2, 0, 0), 28)
    for x_ in (-1, 1): entre((1.05 + x_ * .015, -.045, -.12), (1.05 + x_ * .055, -.045, -.36), .011, c[0], r)
    return r


def bancada(x0, x1, y, topo=.90, fundo=.75, morsa=True):
    """Bancada de madeira. A ponta x1 fica livre para sentar."""
    c = (.27, .18, .105); cx, w = (x0 + x1) / 2, x1 - x0
    for k in range(4): tabua((w, fundo / 4 - .006, .07), c, None, (cx, y - fundo / 2 + fundo * (k + .5) / 4, topo - .035), semente=k)
    for x in (x0 + .10, cx, x1 - .10):
        for s in (-1, 1): tabua((.09, .09, topo - .07), c, None, (x, y + s * (fundo / 2 - .08), (topo - .07) / 2), semente=3)
    tabua((w - .2, fundo - .12, .04), c, None, (cx, y, .24)); m = liso((.10, .16, .20), .45, .5); a = liso((.40, .41, .42), .35, .9)
    if morsa:
        q = eixo("morsa", None, (x0 + .55, y - .16, topo)); caixa((.18, .18, .05), m, q, (0, 0, .025), .01); caixa((.12, .13, .10), m, q, (0, .02, .09), .02); caixa((.17, .045, .10), m, q, (0, .02, .17), .01); caixa((.17, .045, .10), m, q, (0, -.09, .17), .01); entre((0, .02, .11), (0, -.24, .11), .015, a, q); entre((-.09, -.24, .11), (.09, -.24, .11), .008, a, q)
    for k in range(3): torno([(.0, 0), (.05, 0), (.05, .13), (.045, .135), (.0, .135)], liso(((.35, .08, .05), (.10, .20, .25), (.45, .33, .08))[k], .4), None, (x0 + .95 + .13 * k, y + .24, topo), lados=24)
    caixa((.34, .20, .14), liso((.36, .06, .045), .4, .2), None, (x0 + 1.55, y + .20, topo + .07), .02); entre((x0 + 1.43, y + .20, topo + .17), (x0 + 1.67, y + .20, topo + .17), .010, a)
    for k in range(5): o = aro(.024 + .004 * (k % 3), .008, a, None, (x0 + .92 + .085 * k, y - .02 + .05 * (k % 2), topo + .008), lados=20)


def elevador(x, y, alt):
    """Duas colunas azuis e os braços; alt = altura das rodas do carro erguido."""
    m, a = liso((.055, .16, .36), .4, .3), liso((.20, .21, .22), .45, .7)
    for s in (-1, 1):
        cx = x + s * 1.38; caixa((.24, .32, 2.95), m, None, (cx, y, 1.475), .025); caixa((.44, .62, .035), a, None, (cx, y, .0175), .008); caixa((.05, .14, 2.7), a, None, (cx - s * .115, y, 1.45), .008); caixa((.20, .40, .26), m, None, (cx - s * .06, y, alt + .16), .02)
        for d in (-1, 1): entre((cx - s * .10, y + d * .10, alt + .20), (x + s * .62, y + d * .75, alt + .22), .045, m); torno([(.0, .09), (.06, .09), (.06, .0), (.0, .0)], a, None, (x + s * .62, y + d * .75, alt + .20), lados=20)


# ====================================================================
# Os lugares: chame ceu(...) antes de cada um
# ====================================================================
QUINTAL = dict(porta=(0, 1.55), bicicleta=(1.35, .35))                       # onde ficar na porta; o meio da bicicleta


def quintal(porta=0, bici=True):
    """C01, C02, C03. Fachada em y=2.2 com a porta no centro. porta = graus de abertura. Devolve H, porta (eixo) e bicicleta."""
    H = campo(cor=(.33, .225, .14), fios=0, onda=.8, semente=4); br = (.70, .68, .62); mb = feltro(br, var=.1); y = 2.2; caixa((6.6, 3.6, 2.8), mb, None, (.2, y + 1.88, 1.35), .02)
    for k in range(14): f = .95 + .05 * (k % 3); tabua((6.7, .05, .188), [round(c * f, 3) for c in br], None, (.2, y + .04, .10 + .2 * k), semente=k)
    for x in (-3.13, 3.53): tabua((.12, .09, 2.85), br, None, (x, y + .01, 1.40))
    tl = feltro((.27, .12, .08), var=.3, grao=9, relevo=.8)
    for s in (-1, 1): caixa((7.5, 2.55, .13), tl, None, (.2, y + 1.88 + s * 1.10, 3.22), .04, .015, rot=(math.radians(-s * 26), 0, 0))
    esc = (.115, .065, .04); caixa((.98, .03, 2.06), feltro((.025, .018, .014)), None, (0, y - .005, 1.08), .005); F = eixo("folha", None, (-.46, y - .045, 0))
    for k in range(5): tabua((.178, .045, 2.0), esc, F, (.092 + .184 * k, 0, 1.08), semente=k)
    for z in (.45, 1.70): tabua((.88, .03, .11), esc, F, (.46, -.032, z))
    bola(.026, liso((.42, .33, .16), .35, .8), F, (.84, -.055, 1.05), sub=2, amassa=0); F.rotation_euler = (0, 0, math.radians(porta))
    for q, p in (((.10, .10, 2.16), (-.54, y - .03, 1.08)), ((.10, .10, 2.16), (.54, y - .03, 1.08)), ((1.24, .11, .11), (0, y - .03, 2.17))): tabua(q, br, None, p)
    tabua((1.30, .48, .12), (.30, .27, .23), None, (0, y - .27, .03)); jx = 2.15; caixa((.96, .04, .96), liso((.07, .09, .11), .12), None, (jx, y - .005, 1.50), .005)
    for q, dx, dz in (((.06, .06, .96), 0, 0), ((.96, .06, .05), 0, 0), ((1.18, .12, .09), 0, -.52), ((1.18, .09, .09), 0, .52), ((.09, .09, 1.08), -.52, 0), ((.09, .09, 1.08), .52, 0)): tabua(q, br, None, (jx + dx, y - .04, 1.50 + dz))
    mc = feltro((.34, .28, .22), var=.3, grao=14, relevo=.5)
    for a, b in ((-12.5, -3.4), (3.9, 13)):
        n = round((b - a) / 1.5); X = [a + (b - a) * k / n for k in range(n + 1)]; yc = 3.4
        for x in X: entre((x, yc, H(x, yc) - .1), (x, yc, H(x, yc) + 1.12), .055, mc, amassa=.08)
        for u, v in zip(X, X[1:]):
            for h in (.42, .84): entre((u, yc - .05, H(u, yc) + h), (v, yc - .05, H(v, yc) + h + .02), .036, mc)
    arvore(-5.2, 5.4, H(-5.2, 5.4), 4.8, (.13, .19, .06), semente=3); g = (.24, .27, .09)
    for k, (a, b, c, d, n) in enumerate(((-9, -3.2, 1.6, 3.3, 15000), (3.8, 9, 1.6, 3.3, 14000), (-3.0, -.9, 1.72, 2.15, 2600), (.9, 3.4, 1.72, 2.15, 2800), (-10, 10, 3.6, 8, 32000))): capim_faixa(H, a, b, c, d, n, .13, g, k + 1)
    tufos(H, 12, (-7, 7, .9, 3.2), (.27, .27, .10), .22, 6, evita=lambda x, y: abs(x) < 3.2)
    B = None
    if bici: B = bicicleta(); bx, by = QUINTAL["bicicleta"]; B.location = (bx, by, H(bx, by))
    return Lugar(H=H, porta=F, bicicleta=B)


OFICINA = dict(elevador=(1.70, 1.30), erguido=.95, carro_capo=(-2.20, 0.0), capo_alemao=(-.95, 1.12), capo_cliente=(.22, .30),
               bancada=(-3.60, -.60, 2.72), topo=.90, deitado=(.77, .70), portao=(-4.40, -.45))


def oficina(capo=False, erguido=True, luzes_teto=True):
    """Por dentro: x de -4.4 a 4.6, parede do fundo em y=3.3, aberta para a câmera; portão na parede da esquerda (y de -2.6 a 1.7).
    capo=True põe o carro branco no meio, com o capô aberto (C06, C09, C27); nas cenas da bancada e do centro livre deixe False.
    Devolve H, carro (o erguido) e branco."""
    cr, vd = feltro((.62, .55, .41), var=.12, grao=5), feltro((.25, .31, .275), var=.14, grao=5); ch = feltro(CIMENTO, var=.18, grao=6, relevo=.25); y0, y1, h, q = -6.5, 3.3, 3.7, 1.25
    caixa((9.2, y1 - y0 + .2, .10), ch, None, (.1, (y0 + y1) / 2, -.05), 0); md = feltro((.40, .39, .37), var=.15, grao=5)
    caixa((12, 16, .10), md, None, (-10.5, -1, -.06), 0)
    def parede(t, p):                                                         # t = (x, y) da planta
        caixa((*t, q), vd, None, (*p, q / 2), .006); caixa((*t, h - q), cr, None, (*p, (h + q) / 2), .006); caixa((t[0] + .02, t[1] + .02, .05), feltro((.15, .19, .17)), None, (*p, q), .006)
    parede((9.2, .14), (.1, y1 + .07)); parede((.14, y1 - y0), (4.67, (y0 + y1) / 2)); parede((.14, y1 - 1.7), (-4.47, (y1 + 1.7) / 2)); parede((.14, -2.6 - y0), (-4.47, (y0 - 2.6) / 2)); caixa((.14, 4.3, h - 3.0), cr, None, (-4.47, -.45, (h + 3.0) / 2), .006)
    fe = liso((.30, .31, .32), .5, .6); ondulado(1.5, 2.95, fe, (-4.36, 2.45, .02), 90)
    for y in (-2.6, 1.7): caixa((.20, .09, 3.0), fe, None, (-4.46, y, 1.5), .01)
    caixa((.10, 6.0, .10), fe, None, (-4.34, .5, 3.05), .01); caixa((9.2, 5.3, .10), feltro((.20, .19, .17)), None, (.1, .75, h + .05), 0)
    for y in (-1.2, .4, 2.0): caixa((9.1, .14, .18), liso((.16, .18, .19), .5, .4), None, (.1, y, h - .10), .01)
    if luzes_teto:
        for x in (-2.0, 1.7): caixa((1.5, .10, .05), luz_propria((1, .95, .85), 2.4), None, (x, 1.2, h - .24), .01)
    x0, x1, yb = OFICINA["bancada"]; bancada(x0, x1, yb, OFICINA["topo"]); painel_ferramentas(-2.10, y1 - .03, 1.98)
    for k in range(4): pneu((4.10, 2.70, .10 + .19 * k))
    for k in range(2): pneu((4.10, 1.95, .10 + .19 * k))
    pneu((3.45, 3.08, .33), deitado_=False)
    for z in (1.55, 2.10):
        tabua((2.1, .30, .04), (.25, .17, .10), None, (1.75, y1 - .16, z))
        for k in range(6): caixa((.24, .20, .16 + .04 * (k % 3)), feltro(((.36, .24, .14), (.16, .22, .27), (.42, .36, .26))[k % 3]), None, (.90 + .33 * k, y1 - .16, z + .02 + (.16 + .04 * (k % 3)) / 2), .012)
    for k, (x, y, r) in enumerate(((-.35, -.60, .17), (3.4, -1.9, .20))): o = torno([(.0, .003), (r * .6, .003), (r, .002)], liso((.085, .083, .080), .4), None, (x, y, 0), lados=30, esc=(1.2, .8)); o.visible_shadow = False
    for k in range(3): arbusto(-10.5 + .6 * k, -2.2 + 2.0 * k, 0, 1.0, semente=k * 5 + 1)
    A = W = None; ex, ey = OFICINA["elevador"]
    if erguido: elevador(ex, ey, OFICINA["erguido"]); A = Carro((.46, .47, .47)).em(ex, ey, OFICINA["erguido"], 0)
    if capo: W = Carro((.72, .71, .67)).em(*OFICINA["carro_capo"], 0, 90).capo(62)
    return Lugar(H=lambda x, y: 0.0, carro=A, branco=W)


def fachada(x0, x1, y, vao, alto=3.7, forca=45, fundo=4.2):
    """Frente da oficina com o portão de correr aberto e o interior escuro e quente. Devolve a luz de dentro."""
    c, w, h = vao; cr, vd = feltro((.58, .51, .39), var=.13, grao=5), feltro((.25, .31, .275), var=.14, grao=5); parede_vao(x0, x1, y, alto, vao, cr)
    for a, b in ((x0, c - w / 2), (c + w / 2, x1)): caixa((b - a, .04, .95), vd, None, ((a + b) / 2, y - .095, .475), .006)
    caixa((x1 - x0 + .3, .34, .14), feltro((.30, .28, .25)), None, ((x0 + x1) / 2, y - .02, alto + .07), .02); fe, tr = liso((.40, .41, .42), .45, .7), liso((.17, .18, .19), .5, .6); L = w / 2
    for s in (-1, 1): ondulado(L, h - .02, fe, (c + s * (w / 2 + L / 2 - .10), y - .17, .02)); caixa((L, .05, .07), tr, None, (c + s * (w / 2 + L / 2 - .10), y - .20, 1.15), .008); caixa((.07, .22, h), tr, None, (c + s * w / 2, y, h / 2), .008)
    caixa((2 * w, .09, .09), tr, None, (c, y - .17, h + .05), .01); yf = y + fundo; e = feltro((.115, .085, .062), var=.2, grao=6)
    caixa((w + 1.8, fundo, .08), feltro((.17, .16, .15), var=.2, grao=6), None, (c, y + fundo / 2, -.042), 0); caixa((w + 1.8, .10, alto), e, None, (c, yf, alto / 2), 0); caixa((w + 1.8, fundo, .10), e, None, (c, y + fundo / 2 + .05, alto - .06), 0)
    for s in (-1, 1): caixa((.10, fundo, alto), e, None, (c + s * (w / 2 + .85), y + fundo / 2 + .05, alto / 2), 0)
    tabua((w * .85, .55, .07), (.22, .14, .08), None, (c, yf - .40, .88)); tabua((w * .80, .50, .80), (.12, .08, .05), None, (c, yf - .38, .43)); a = liso((.38, .38, .39), .35, .9)
    for k in range(7): x = c + w * (-.34 + .115 * k); entre((x, yf - .09, 2.0), (x, yf - .09, 1.72 - .05 * (k % 3)), .014, a); bola(.026, a, None, (x, yf - .09, 2.02), (1, .4, 1), sub=2, amassa=0)
    for k in range(3): pneu((c + w / 2 + .38, y + 1.7, .10 + .19 * k))
    return lampada_pendurada(c, y + fundo * .55, 2.35, forca, alto - .1)[1]


PORTAO = dict(vao=(0, 3.4, 2.9), y=1.5)


def portao(forca=45):
    """A entrada vista de fora: fachada em y=1.5, vão de x=-1.7 a 1.7, calçada em z=0 até y=-2.6, rua depois (z=-.14). Devolve H e luz (a de dentro)."""
    l = fachada(-7, 7, PORTAO["y"], PORTAO["vao"], forca=forca); calcada(-7.8, 7.8, -2.6, 1.42)
    caixa((30, .16, .16), feltro((.50, .49, .46)), None, (0, -2.68, -.08), .02); caixa((60, 14, .10), feltro((.16, .16, .165), var=.2, grao=9), None, (0, -9.75, -.19), 0); caixa((60, 30, .10), feltro((.22, .25, .11), var=.3, grao=5), None, (0, 16.4, -.12), 0)
    for k, x in enumerate((-9.2, 9.0)): arvore(x, 4.5, -.05, 4.4, (.13, .18, .07), semente=k + 4)
    return Lugar(H=lambda x, y: 0.0 if y > -2.76 else -.14, luz=l)


RUA = dict(portao=(-2.75, 1.7), porta=(2.75, 1.7), meio=(0, .6), y=3.0)       # onde ficam o pai, a mãe e a Teca


def rua(oficina_=45, casa_=60):
    """C12, C14. Oficina simples à esquerda, casa branca à direita, fachadas em y=3; calçada em z=0 de y=-.8 a 3. A porta da casa tem corredor iluminado: dá para entrar.
    Devolve H, luz_oficina e luz_casa."""
    y = RUA["y"]; a = fachada(-8.2, -.75, y, (-2.75, 2.2, 2.5), 3.4, oficina_, 3.2); br, ci, es = feltro((.72, .72, .70), var=.05, grao=5, relevo=.12), feltro((.30, .31, .32), var=.1), liso((.06, .065, .07), .4, .4); px, pw, ph = 2.75, 1.10, 2.25
    parede_vao(.75, 8.4, y, 3.0, (px, pw, ph), br); caixa((5.6, 3.6, 2.3), br, None, (5.4, y + 1.95, 4.15), .02); caixa((7.95, .95, .13), br, None, (4.55, y - .30, 3.02), .02); lz = luz_propria((1, .95, .86), 1.7); fr = luz_propria((1, .97, .92), 1.9)
    caixa((pw + .5, .05, ph + .3), fr, None, (px, y + 1.75, (ph + .3) / 2), 0)
    for s in (-1, 1): caixa((.08, 1.7, ph + .1), br, None, (px + s * (pw / 2 + .05), y + .90, ph / 2), 0); caixa((.07, .22, ph), es, None, (px + s * pw / 2, y - .01, ph / 2), .008)
    caixa((pw + .2, 1.7, .06), br, None, (px, y + .90, ph + .04), 0); caixa((pw + .2, 1.8, .06), feltro((.55, .47, .36)), None, (px, y + .85, -.03), 0); caixa((pw + .14, .22, .07), es, None, (px, y - .01, ph), .008)
    for x, z, w, h in ((5.35, 1.45, 2.5, 1.9), (4.2, 4.2, 2.0, 1.3), (6.8, 4.2, 1.7, 1.3)):
        yy = y - .09 if z < 3 else y + .14; caixa((w, .04, h), lz, None, (x, yy, z), .005)
        for q, dx, dz in (((.05, .06, h), 0, 0), ((.06, .07, h), -w / 2, 0), ((.06, .07, h), w / 2, 0), ((w + .06, .07, .06), 0, -h / 2), ((w + .06, .07, .06), 0, h / 2)): caixa(q, es, None, (x + dx, yy - .02, z + dz), .005)
    caixa((1.5, .60, .07), ci, None, (px, y - .36, .012), .01); b = lampada((px, y + .75, 1.75), casa_, (1, .95, .87), .25); lampada((px, y - .45, 2.45), casa_ * .35, (1, .95, .87), .15)
    for k, x in enumerate((1.45, 7.4)): caixa((.62, .42, .42), ci, None, (x, y - .42, .21), .02); arbusto(x, y - .42, .36, .30, (.13, .23, .09), k + 2)
    calcada(-9.1, 9.1, -.8, y - .08); caixa((40, .16, .16), feltro((.50, .49, .46)), None, (0, -.88, -.08), .02); caixa((60, 12, .10), feltro((.17, .17, .175), var=.2, grao=9), None, (0, -6.95, -.19), 0); caixa((70, 34, .10), feltro((.18, .21, .10), var=.3, grao=5), None, (0, 20.2, -.12), 0)
    arvore(-.05, 8.5, -.06, 4.6, (.11, .15, .07), semente=6); return Lugar(H=lambda x, y: 0.0 if y > -.96 else -.14, luz_oficina=a, luz_casa=b)


QUARTO = dict(banco=(0, 0), alt=.44)


def quarto(luz=True):
    """C13. Parede do fundo em y=2.8, janela enorme à esquerda, cama à direita, banquinho creme em (0, 0) com assento a 0,44 m. Já traz as luzes."""
    br = feltro((.66, .65, .62), var=.05, grao=5, relevo=.12); y = 2.8; x0, x1, z0, z1 = -2.7, -.15, .30, 2.50
    for t_, p in (((x0 + 3.6, .12, 3), ((x0 - 3.6) / 2, y, 1.5)), ((3.6 - x1, .12, 3), ((3.6 + x1) / 2, y, 1.5)), ((x1 - x0, .12, z0), ((x0 + x1) / 2, y, z0 / 2)), ((x1 - x0, .12, 3 - z1), ((x0 + x1) / 2, y, (3 + z1) / 2))): caixa(t_, br, None, p, .005)
    for s in (-1, 1): caixa((.12, 7, 3), br, None, (s * 3.6, -.7, 1.5), .005)
    caixa((7.2, 7, .10), br, None, (0, -.7, 3.05), 0); caixa((7.2, 7, .08), feltro((.50, .39, .27), var=.12, grao=6), None, (0, -.7, -.04), 0); tp = feltro((.68, .62, .51), var=.08); t = torno([(.0, .012), (1.15, .012), (1.2, .0)], tp, None, lados=48, esc=(1.2, .9)); pelo(t, 14000, .025, tp, .003, .8)
    mw = feltro((.74, .73, .70), var=.04)
    for x in (x0, (x0 + x1) / 2, x1): caixa((.07, .09, z1 - z0), mw, None, (x, y - .03, (z0 + z1) / 2), .008)
    for z in (z0, z1): caixa((x1 - x0 + .1, .12, .07), mw, None, ((x0 + x1) / 2, y - .04, z), .008)
    mc = feltro(CREME, var=.08); entre((x0 - .45, y - .16, 2.66), (x1 + .45, y - .16, 2.66), .018, liso((.55, .45, .28), .35, .7))
    for cx in (x0 - .12, x1 + .12):
        bm = bmesh.new(); L = []
        for k in range(61): u = k / 60 - .5; L.append([bm.verts.new((cx + u * .62 * (1 + .12 * q), y - .16 + .045 * math.sin(u * 40), mistura(2.64, .03, q))) for q in (0, .33, .66, 1)])
        for a, b in zip(L, L[1:]): [bm.faces.new((a[j], b[j], b[j + 1], a[j + 1])) for j in range(3)]
        malha("cortina", bm, mc)
    caixa((24, 14, .10), feltro((.20, .32, .10), var=.3, grao=6), None, (-2, y + 7.2, -.10), 0)
    for k in range(7): arbusto(-7.5 + 1.7 * k, y + 4.2 + .7 * (k % 2), -.05, 1.15, ((.14, .27, .08), (.20, .34, .11))[k % 2], k * 3 + 1)
    arvore(-3.6, y + 7, -.05, 4.4, (.17, .28, .09), semente=8); lc = feltro((.74, .73, .70), var=.05); cx = 1.95
    caixa((1.75, 2.0, .26), feltro((.60, .54, .44)), None, (cx, 1.70, .20), .03); q = caixa((1.70, 1.95, .24), lc, None, (cx, 1.70, .43), .09, .012); pelo(q, 5000, .014, lc, .0024); caixa((1.85, .10, 1.10), mc, None, (cx, 2.68, .60), .05)
    for x in (-.42, .42): caixa((.66, .42, .20), lc, None, (cx + x, 2.32, .63), .09, .012, 2)
    m = caixa((1.78, .70, .07), mc, None, (cx, 1.05, .56), .03, .01); pelo(m, 2500, .02, mc, .0026); banquinho((*QUARTO["banco"], 0), QUARTO["alt"], CREME, .21)
    if luz: painel((-2.9, -1.0, 2.1), (0, 0, 1.0), 150, 2.4, (1, .97, .90)); painel((1.2, -4.0, 2.2), (0, 0, 1.0), 85, 2.8, (.86, .92, 1)); painel((-1.3, 2.4, 2.2), (0, 0, 1.1), 75, 1.6, (1, .97, .88))
    return Lugar(H=lambda x, y: 0.0)


ESTRADA = dict(carro=(2.40, 3.35), homem=(-.15, 2.70), alemao=(-4.20, 1.70))    # o Alemão entra pela esquerda e anda para +X


def estrada(farol=.6, carro=True):
    """C07. Asfalto ao longo de x, de y=-2.6 a 2.6; acostamento até 4.3 com o carro virado para -X. Devolve H e carro."""
    W = 2.6; T = lambda x, y: -.03 + altura(x, y, 1.5, 2) * suave((abs(y) - 4.6) / 10); mt = feltro((.07, .085, .04), var=.35, grao=7, relevo=.5, molhado=.4)
    bm = bmesh.new(); N = 150; g = lambda k: math.copysign(abs(k / N * 2 - 1) ** 2.2, k / N * 2 - 1) * 180; X = [[bm.verts.new((g(i), g(j), T(g(i), g(j)))) for j in range(N + 1)] for i in range(N + 1)]
    for i in range(N):
        for j in range(N): bm.faces.new((X[i][j], X[i + 1][j], X[i + 1][j + 1], X[i][j + 1]))
    malha("chao", bm, mt)
    def faixa(x0, x1, y0, y1, mat, z):
        b = bmesh.new(); n = max(1, int((x1 - x0) / 2)); L = [[b.verts.new((mistura(x0, x1, k / n), y, z)) for y in (y0, y1)] for k in range(n + 1)]
        for p, q in zip(L, L[1:]): b.faces.new((p[0], q[0], q[1], p[1]))
        malha("faixa", b, mat)
    faixa(-80, 80, -W, W, feltro((.050, .052, .058), var=.2, grao=16, relevo=.3, molhado=.85), 0); faixa(-80, 80, W, 4.3, feltro((.105, .085, .062), var=.35, grao=7, relevo=.5, molhado=.5), -.012)
    am, bc = feltro((.62, .42, .06), var=.12, grao=12, molhado=.5), feltro((.55, .55, .53), var=.12, grao=12, molhado=.5)
    for k in range(-9, 10): faixa(k * 3.4 - .9, k * 3.4 + .9, -.06, .06, am, .006)
    for s in (-1, 1): faixa(-60, 60, s * (W - .16) - .05, s * (W - .16) + .05, bc, .006)
    capim_faixa(T, -10, 10, 4.35, 8.5, 34000, .20, (.13, .15, .065), 1); capim_faixa(T, -8, 8, -3.6, -W - .08, 14000, .10, (.13, .15, .065), 2); tufos(T, 18, (-11, 11, 4.7, 9), (.14, .15, .07), .34, 7)
    cerca([(-18, 9.2), (18, 9.2)], T); H = lambda x, y: 0.0 if abs(y) <= W else -.012 if W < y <= 4.3 else T(x, y); c = None
    if carro: x, y = ESTRADA["carro"]; c = Carro((.30, .31, .32), farol=farol).em(x, y, H(x, y), -90)
    return Lugar(H=H, carro=c)


# ====================================================================
# Luzes que se repetem
# ====================================================================
def luzes(hora="tarde", alvo=(0, 0, 1.1)):
    """Lugares de fora: sol, painel frio na frente e contraluz. hora: "manha", "tarde", "dourado", "nublado", "anoitecer" ou "noite".
    Céus que combinam: manha, manha, tardinha, nublado, madrugada, noite."""
    x, y, z = alvo
    S, F, C = {
        "manha": (((.75, -.45, .60), 2.4, (1, .90, .74), 2), (95, (.72, .84, 1)), (45, (1, .90, .74))),
        "tarde": (((-.60, -.50, .70), 2.3, (1, .92, .80), 2), (95, (.75, .85, 1)), (45, (1, .88, .70))),
        "dourado": (((-.70, -.28, .34), 2.7, (1, .64, .30), 3), (75, (.66, .76, 1)), (70, (1, .62, .28))),
        "nublado": (((-.30, -.50, .80), 1.0, (.82, .89, 1), 12), (90, (.78, .87, 1)), (35, (.75, .85, 1))),
        "anoitecer": (((-.60, -.40, .35), .55, (.62, .66, 1), 8), (55, (.60, .70, 1)), (45, (.62, .72, 1))),
        "noite": (((.50, .62, .75), .9, (.50, .64, 1), 4), (38, (.55, .67, 1)), (55, (.50, .66, 1)))}[hora]
    s = sol(*S); f = painel((x - 1.8, y - 4.2, z + 1.9), alvo, F[0], 2.8, F[1]); c = painel((x + 2.0, y + 1.05, z + 1.7), alvo, C[0], 1.0, C[1])
    return Lugar(sol=s, frente=f, contra=c)


def luz_oficina(hora="dia", alvo=(0, 0, 1.2)):
    """Dentro da oficina: a luz entra pelo portão, à esquerda. hora: "manha", "dia", "dourado" ou "noite".
    Na noite, a luz da história (lâmpada ou celular) é da cena; use oficina(luzes_teto=False)."""
    x, y, z = alvo
    S, P, F, C = {
        "manha": ((2.2, (1, .92, .78)), (330, (1, .94, .84)), (120, (.78, .87, 1)), (55, (.80, .90, 1))),
        "dia": ((1.9, (1, .95, .86)), (330, (.96, .97, 1)), (125, (.80, .88, 1)), (55, (.82, .90, 1))),
        "dourado": ((2.6, (1, .62, .28)), (300, (1, .70, .38)), (100, (.74, .80, 1)), (65, (1, .66, .34))),
        "noite": ((0, (1, 1, 1)), (28, (.40, .56, 1)), (32, (.50, .64, 1)), (45, (.42, .60, 1)))}[hora]
    s = sol((-.90, -.14, .40), S[0], S[1], 2.5) if S[0] else None
    p = painel((-4.55, -.40, 2.2), (x, y, z), P[0], 2.6, P[1]); f = painel((x + .8, y - 4.4, z + 1.6), alvo, F[0], 2.8, F[1])
    c = painel((x + 1.4, min(y + 2.0, 3.1), z + 1.8), alvo, C[0], 1.0, C[1])
    return Lugar(sol=s, portao=p, frente=f, contra=c)


# ====================================================================
# Câmeras das cenas-espelho: camera(**QUADRO_...)
# ====================================================================
QUADRO_DEITADO = dict(pos=(1.70, -2.55, .56), alvo=(1.70, .70, .58), lente=38, abertura=3.5, foco=(2.45, .70, .25))        # C04 = C19: deitado(p, *OFICINA["deitado"])
QUADRO_CAPO = dict(pos=(-.55, -4.10, 1.62), alvo=(-.50, .80, 1.22), lente=40, abertura=3.5, foco=(-.80, .90, 1.5))         # C06 = C27: oficina(capo=True)
QUADRO_NARIZ = dict(pos=(-.45, .30, 1.60), alvo=(-.45, 2.60, 1.50), lente=52, abertura=2.8, foco=(-.45, 2.55, 1.5))        # C11 = C26: Teca na ponta da bancada (x=-.75, y=2.6), virada para +X
QUADRO_ABRACO = dict(pos=(0, -4.20, 1.12), alvo=(0, 0, .92), lente=42, abertura=3.2, foco=(0, 0, 1.1))                     # C15 = C25: os dois em y=0, diante do portão
