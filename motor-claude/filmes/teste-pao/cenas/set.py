"""O elenco e o lugar de "O primeiro pão": tudo o que se repete de uma cena para a outra mora aqui."""
import math
from mundo import *; from gente import *; from bichos import *; from coisas import *

# ---------- cores ----------
MORENA = (.42, .235, .145)
PRETO, GRISALHO, BRANCO = (.022, .017, .016), (.30, .285, .27), (.80, .78, .74)
AZUL_LENCO, CRU, FARINHA = (.040, .070, .19), (.62, .55, .43), (.90, .87, .81)
VERDE, CINZA_VESTIDO, MARROM, BEGE = (.20, .255, .20), (.23, .23, .24), (.20, .115, .070), (.50, .415, .30)
BARRO, PALHA, CASCA, MIOLO = (.40, .185, .10), (.52, .37, .17), (.62, .32, .10), (.86, .68, .42)


# ---------- peças de roupa e de rosto ----------
def _pele(cor=MORENA): return feltro(cor, var=.08, relevo=.22, grao=46)


def pano(perfil, mat, pai, meio=-90, abre=60, esc=(1, 1), grosso=.008, amassa=.006, lados=28, semente=0):
    """Um pedaço de torno: só o arco de meio-abre a meio+abre graus (-90 = frente). Avental, xale."""
    bm = bmesh.new(); A = [math.radians(meio - abre + 2 * abre * k / lados) for k in range(lados + 1)]
    X = [[bm.verts.new((r * esc[0] * math.cos(a), r * esc[1] * math.sin(a), z)) for a in A] for r, z in perfil]
    for a, b in zip(X, X[1:]):
        for k in range(lados): bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if amassa: irregular(bm, amassa, 5, semente)
    o = malha("pano", bm, mat, pai); md = o.modifiers.new("grosso", "SOLIDIFY"); md.thickness = grosso; md.offset = 0; return o


TOUCA_C = (0, .15, 1.09)                                                       # centro da touca, em raios da cabeça


def touca(p, mat, raios=(1.07, 1.07, 1.09), testa=1.58, cai=.52, semente=0):
    """Casca sobre a cabeça, cortada num plano que desce da testa até a nuca: deixa o rosto e as orelhas livres."""
    R = p.R; c = V(TOUCA_C) * R; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1)
    for v in bm.verts: v.co = V([v.co[i] * raios[i] * R for i in range(3)])
    irregular(bm, .015 * R, 1.6 / R, semente)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-5, plane_co=V((0, -.8 * R, testa * R)) - c, plane_no=V((0, cai, 1)).normalized(), clear_inner=True)
    o = malha("touca", bm, mat, p.cabeca, c); md = o.modifiers.new("grosso", "SOLIDIFY"); md.thickness = .05 * R; md.offset = 0; return o


def lenco_cabeca(p, cabelo):
    """Lenço azul-escuro amarrado na nuca, com um fio de cabelo aparecendo na testa e o coque baixo."""
    R = p.R; mc, ml = feltro(cabelo), feltro(AZUL_LENCO, var=.14)
    h = touca(p, mc, (1.08, 1.08, 1.09), 1.47, semente=3); pelo(h, 5000, R * .06, mc, .0024, .6)
    l = touca(p, ml, (1.16, 1.14, 1.17), 1.57, semente=4); pelo(l, 6000, .007, ml, .002, .5)
    q = bola(R * .36, mc, p.cabeca, (0, R * 1.08, R * .48), semente=7); pelo(q, 900, .02, mc, .003, .7)
    bola(R * .15, ml, p.cabeca, (0, R * 1.24, R * .86), (1.3, .8, .9), semente=5)
    for x in (-1, 1): b = capsula(R * .11, R * .42, ml, p.cabeca, R * .15); aponta(b, V((x * R * .06, R * 1.24, R * .84)), V((x * R * .30, R * 1.36, R * .44)))


def na_face(R, x, z, fora=.012):
    """Ponto na pele do rosto. x e z em raios da cabeça; x positivo é o lado esquerdo da pessoa."""
    y = -.95 * math.sqrt(max(0, 1 - (x / .93) ** 2 - ((z - .92) / 1.06) ** 2)); return V((x * R, (y - fora) * R, z * R))


def rugas(p, fundas=True):
    """Rugas costuradas: sempre o vinco do nariz à boca; fundas = também olheiras, pés de galinha e queixo."""
    R = p.R; m = feltro([c * (.50 if fundas else .68) for c in MORENA], var=.05, relevo=.1); L = [[(.27, .70), (.37, .56), (.35, .42)]]
    if fundas: L += [[(.20, .80), (.37, .755), (.55, .81)], [(.62, 1.05), (.75, 1.13)], [(.63, .98), (.77, .98)], [(.62, .91), (.74, .84)], [(.52, .62), (.56, .48), (.50, .36)]]
    for T in L:
        for x in (-1, 1):
            for a, b in zip(T, T[1:]): entre(na_face(R, x * a[0], a[1]), na_face(R, x * b[0], b[1]), R * (.026 if fundas else .018), m, p.cabeca, amassa=0)


def pinta(p): bola(p.R * .055, feltro((.035, .018, .014), var=.05, relevo=.1), p.cabeca, na_face(p.R, .50, .66, .0), (1, .6, 1), sub=2, amassa=0)


def dois_coques(p):
    R = p.R; m = feltro(PRETO); h = touca(p, m, semente=6); pelo(h, 7000, R * .07, m, .0024, .5)
    for x in (-1, 1): q = bola(R * .42, m, p.cabeca, (x * R * .66, R * .14, R * 2.02), semente=7 + x, amassa=.05); pelo(q, 2200, R * .10, m, .0026, .7)


def cachos(p):
    """Cabelo cacheado: rolinhos de lã sobre a touca."""
    R = p.R; m = feltro(PRETO); touca(p, m, testa=1.62, semente=6); bm = bmesh.new(); r = random.Random(5); n = 84
    for k in range(n):
        z = 1 - 2 * (k + .5) / n; a = k * 2.39996; s = math.sqrt(1 - z * z); q = V((s * math.cos(a) * 1.05, s * math.sin(a) * 1.05, z * 1.08)) + V(TOUCA_C)
        if q.z < 1.66 - .52 * (q.y + .8): continue
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=R * r.uniform(.17, .24), matrix=Matrix.Translation(q * R))
    o = malha("cachos", bm, m, p.cabeca); pelo(o, 9000, R * .11, m, .0028, 1, cacho=.006, semente=3)


def abano(p):
    """Orelhas de abano, por cima das do estúdio."""
    R = p.R; dentro = feltro([c * .72 for c in MORENA], var=.05, relevo=.1)
    for x in (-1, 1):
        bola(R * .29, _pele(), p.cabeca, (x * R * 1.08, R * .03, R * .90), (.95, .34, 1.12), semente=5)
        bola(R * .17, dentro, p.cabeca, (x * R * 1.13, -R * .055, R * .90), (.80, .22, 1.10), sub=2, semente=5)


def saia(p, cor, sentada=False):
    """Saia do vestido. De pé, um cone; sentada, o colo e a barra caindo dos joelhos. Escolha ao criar a pessoa."""
    m = feltro(cor)
    for q, _ in p.pernas: q.scale = (.78, .78, 1); q.location.x *= .75
    if sentada:
        a = caixa((.44, .54, .25), m, p.corpo, (0, -.17, .775), .10, .01, 2); b = caixa((.45, .13, .36), m, p.corpo, (0, -.41, .60), .055, .01, 3); pecas = (a, b)
    else:
        pecas = (torno([(.19, .92), (.205, .84), (.255, .72), (.29, .56), (.31, .40), (.318, .30), (.300, .30), (.275, .55)], m, p.corpo, lados=40, esc=(1, .80), amassa=.014, semente=p.semente, nome="saia"),)
    for o in pecas: pelo(o, 9000 // len(pecas), .016, m, .0024, .7)


def avental(p):
    """Avental cru com farinha, para quem está de pé: peitilho no tronco, pano na saia."""
    m, f = feltro(CRU, var=.10), feltro(FARINHA, var=.04, relevo=.5)
    pano([(.212, .47), (.216, .40), (.203, .20), (.201, .08)], m, p.tronco, abre=42, esc=(1, .76), semente=1)
    pano([(.204, .92), (.222, .84), (.270, .72), (.305, .56), (.322, .43)], m, p.corpo, abre=56, esc=(1, .80), semente=2)
    torno([(.188, .08), (.210, .085), (.210, .125), (.188, .13)], m, p.tronco, lados=36, esc=(1, .76))
    for x in (-1, 1): entre((x * .125, -.142, .46), (x * .095, -.085, .635), .013, m, p.tronco)
    for x, z, r in ((-.06, .33, .030), (.05, .25, .022), (.08, .38, .016)): bola(r, f, p.tronco, (x, -.163 + abs(x) * .12, z), (1.2, .14, .85), sub=2, amassa=.12, semente=int(z * 100))
    for x, z, y in ((-.09, .66, -.226), (.07, .60, -.236), (-.01, .52, -.252)): bola(.034, f, p.corpo, (x, y, z), (1.2, .14, .85), sub=2, amassa=.12, semente=int(z * 100))


def xale(p):
    """Xale cinza nos ombros, aberto na frente."""
    m = feltro((.33, .33, .35), var=.14); o = pano([(.105, .70), (.175, .655), (.255, .575), (.282, .46), (.292, .34), (.288, .26)], m, p.tronco, 90, 152, (1, .80), .016, .014, 44, 3)
    pelo(o, 9000, .020, m, .0024, .8); pelo(o, 1600, .055, m, .0032, .5, semente=4, onde=lambda q: q.z < .30)


# ---------- o elenco ----------
def avo(idade=1, sentada=None, **k):
    """1 = 60 anos (de pé, avental). 2 = 82 anos (menor, curvada, xale; nasce sentada).
    Aos 82, some sempre uns 10 a 14 graus: p.corpo_(frente=12)."""
    sentada = (idade == 2) if sentada is None else sentada; c = {1: GRISALHO, 2: BRANCO}[idade]
    p = Pessoa({1: 1.55, 2: 1.46}[idade], **{"pele": MORENA, "roupa": "vestido", "cor_roupa": CINZA_VESTIDO, "calca": (.10, .085, .08), "cabelo": c, "chapeu": None, "semente": 1, **k})
    saia(p, CINZA_VESTIDO, sentada); lenco_cabeca(p, c); rugas(p, idade == 2)
    if idade == 1 and not sentada: avental(p)
    if idade == 2: p.pescoco.location = (0, -.055, .635); xale(p)
    return p


def neta(idade=1, sentada=False, **k):
    """1 = 8 anos (casaco marrom sobre o vestido). 2 = 30 anos (vestido e avental). A pinta fica na bochecha esquerda dela."""
    q = {1: dict(crianca=True, roupa="casaco", cor_roupa=MARROM, faixa=(.27, .165, .105)), 2: dict(roupa="vestido", cor_roupa=VERDE)}[idade]
    p = Pessoa({1: 1.25, 2: 1.68}[idade], **{"pele": MORENA, "calca": (.12, .095, .08), "cabelo": PRETO, "chapeu": None, "semente": 2, **q, **k})
    saia(p, VERDE, sentada); dois_coques(p); pinta(p)
    if idade == 2 and not sentada: avental(p)
    return p


def neto(idade=1, **k):
    """1 = 5 anos. 2 = 27 anos, de barba curta."""
    q = {1: dict(crianca=True), 2: dict(barba=PRETO)}[idade]
    p = Pessoa({1: 1.05, 2: 1.76}[idade], **{"pele": MORENA, "roupa": "blusa", "cor_roupa": BEGE, "calca": (.16, .095, .060), "cabelo": PRETO, "chapeu": None, "semente": 3, **q, **k})
    cachos(p); abano(p); return p


def vizinho(**k):
    """50 anos, chapéu de palha. Só na C02, de costas."""
    return Pessoa(1.72, **{"pele": MORENA, "roupa": "casaco", "cor_roupa": (.25, .26, .27), "faixa": (.29, .30, .31), "calca": (.12, .11, .10), "cabelo": GRISALHO, "bigode": GRISALHO, "chapeu": "gaucho", "cor_chapeu": PALHA, "semente": 4, **k})


# ---------- objetos ----------
def pao(tam=1.0, pai=None, pos=(0, 0, 0), semente=1):
    """Pão dourado inteiro, comprido em x. Origem = a base; mede 0,23 x 0,17 x 0,12 m."""
    r = eixo("pao", pai, pos); r.scale = (tam,) * 3; bola(.085, feltro(CASCA, var=.28, grao=22, relevo=.3), r, (0, 0, .058), (1.35, 1, .72), sub=4, amassa=.03, semente=semente); m = feltro(MIOLO, var=.12)
    for x in (-.05, 0, .05): z = .058 + .0612 * math.sqrt(1 - (x / .115) ** 2 - .10); entre((x - .012, -.027, z), (x + .012, .027, z), .0075, m, r)
    return r


def meio_pao(lado=1, tam=1.0, pai=None, pos=(0, 0, 0), semente=1):
    """Metade do mesmo pão. lado = 1: metade de x positivo; -1: a outra. Juntas, na mesma origem, fazem o pão inteiro."""
    r = eixo("meio_pao", pai, pos); r.scale = (tam,) * 3; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=.085)
    for v in bm.verts: v.co = V((v.co.x * 1.35, v.co.y, v.co.z * .72))
    irregular(bm, .005, 19, semente); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-6, plane_co=(0, 0, 0), plane_no=(lado, 0, 0), clear_inner=True)
    malha("casca", bm, feltro(CASCA, var=.28, grao=22, relevo=.3), r, (0, 0, .058)); bola(.081, feltro(MIOLO, var=.14, grao=60, relevo=.6), r, (lado * .003, 0, .058), (.10, 1, .72), sub=3, amassa=.02); return r


def prato(pos=(0, 0, 0), pai=None):
    """Prato de barro, raio 0,12. Origem = a base; a comida pousa em z + 0,012."""
    r = eixo("prato", pai, pos); torno([(.0, 0), (.065, 0), (.112, .020), (.120, .027), (.113, .030), (.064, .011), (.0, .011)], liso(BARRO, .5), r, lados=40)
    torno([(.106, .0275), (.113, .0315), (.119, .0295)], liso((.62, .36, .20), .5), r, lados=40); return r


def tabuleiro(paes=6):
    """Tabuleiro de ferro, 0,48 (x) por 0,36 (y), com pães em cima. Origem = o centro do fundo."""
    r = eixo("tabuleiro"); m = liso((.07, .065, .06), .45, .6); caixa((.48, .36, .012), m, r, (0, 0, .006), .004)
    for y in (-.18, .18): caixa((.49, .012, .035), m, r, (0, y, .018), .004)
    for x in (-.24, .24): caixa((.012, .36, .035), m, r, (x, 0, .018), .004)
    for k in range(paes): o = pao(.72, r, (-.155 + .155 * (k % 3), -.085 + .17 * (k // 3), .012), k + 1); o.rotation_euler = (0, 0, math.pi / 2 + .12 * math.sin(k * 5))
    return r


ALCA = .38                                                                     # da base do balaio até o alto da alça


def balaio(paes=0):
    """Balaio de palha. Origem = o alto da alça; no chão, ponha z = H + ALCA. paes = 0 deixa só o pano do fundo."""
    r = eixo("balaio"); m, e = feltro(PALHA, var=.3, grao=30, relevo=.7), feltro((.36, .24, .10), var=.3, grao=30, relevo=.7); z0 = -ALCA
    torno([(.0, z0), (.145, z0), (.180, z0 + .08), (.195, z0 + .17), (.182, z0 + .17), (.166, z0 + .08), (.132, z0 + .015), (.0, z0 + .015)], m, r, lados=36)
    for k in range(5): z = z0 + .02 + .033 * k; q = .150 + .042 * math.sqrt(k / 4); torno([(q - .006, z - .010), (q + .008, z), (q - .006, z + .010)], e if k % 2 else m, r, lados=36)
    torno([(.180, z0 + .160), (.204, z0 + .165), (.204, z0 + .183), (.180, z0 + .186)], e, r, lados=36)
    for k in range(18): a = 2 * math.pi * k / 18; entre((.150 * math.cos(a), .150 * math.sin(a), z0 + .01), (.200 * math.cos(a), .200 * math.sin(a), z0 + .165), .006, e, r)
    P = [V((.19 * math.cos(a), 0, z0 + .17 + (ALCA - .17) * math.sin(a))) for a in (math.pi * k / 12 for k in range(13))]
    for a, b in zip(P, P[1:]): entre(a, b, .012, e, r)
    bola(.15, feltro(CRU, var=.1), r, (0, 0, z0 + (.10 if paes else .03)), (1, 1, .16), amassa=.08)
    for k in range(paes): a = 2.4 * k; q = .085 if k else 0; o = pao(.72, r, (q * math.cos(a), q * math.sin(a), z0 + .115 + (.045 if k == 0 else 0)), k + 1); o.rotation_euler = (.25 * math.sin(a), .25 * math.cos(a), a)
    return r


def banco(pos, comp=1.5, alto=.50):
    r = eixo("banco", None, pos); tabua((comp, .32, .05), MADEIRA, r, (0, 0, alto - .025), semente=3)
    for x in (-comp / 2 + .14, comp / 2 - .14): tabua((.06, .28, alto - .05), MADEIRA, r, (x, 0, (alto - .05) / 2), semente=5)
    return r


class Forno:
    """Fogão a lenha com forno de barro. A boca do forno tem 0,64 de largura e vai de z = 0,62 a 0,98.
    ponto(d, z) = ponto do mundo a d metros para fora da boca, no caminho do tabuleiro (d negativo = dentro)."""
    def __init__(s, pos, graus=75, forca=38):
        s.forca = forca; s.graus = graus; s.pos = V(pos); r = s.raiz = eixo("forno", None, pos); r.rotation_euler = (0, 0, math.radians(graus)); m = feltro((.40, .25, .165), var=.2, grao=7); escuro = liso((.012, .010, .010), .85)
        caixa((1.2, .95, .62), m, r, (0, 0, .31), .04, .012)
        for x in (-.46, .46): caixa((.28, .95, .38), m, r, (x, 0, .80), .03, .008)
        caixa((.68, .12, .38), escuro, r, (0, .40, .80), .01); caixa((1.2, .95, .12), m, r, (0, 0, 1.04), .03, .008); caixa((1.26, 1.0, .05), liso((.03, .03, .032), .5, .5), r, (0, 0, 1.12), .015)
        caixa((.42, .05, .30), escuro, r, (0, -.465, .29), .02); entre((.36, .26, 1.1), (.36, .26, 2.75), .09, liso((.04, .04, .042), .5, .5), r); chaleira((-.32, .10, 1.145), r)
        s.brasa = luz_propria((1, .27, .04), 8, False)
        for k in range(9): bola(.05, s.brasa, r, (-.26 + .065 * k, .29 + .02 * (k % 2), .655), (1, .8, .9 + .7 * (k % 3)), sub=2, amassa=.1, semente=k)
        for k in range(5): bola(.05, s.brasa, r, (-.14 + .07 * k, -.485, .21 + .03 * (k % 2)), (.8, .4, 1.2 + .5 * (k % 3)), sub=2, amassa=.1, semente=k + 20)
        s.luz = lampada((0, -.66, .74), forca, (1, .40, .12), .18, r); s.dentro = lampada((0, .05, .90), forca * .25, (1, .36, .09), .10, r); s.acende(1)

    def ponto(s, d=0.0, z=.64): g = math.radians(s.graus); return V((s.pos.x + math.sin(g) * (.475 + d), s.pos.y - math.cos(g) * (.475 + d), s.pos.z + z))

    def acende(s, k=1.0, t=0.0):
        f = k * (1 + .14 * treme(t, 3) + .07 * treme(t, 8, passo=12)); s.luz.data.energy = s.forca * f; s.dentro.data.energy = s.forca * .25 * f
        s.brasa.node_tree.nodes["Emission"].inputs[1].default_value = 8 * f; return s


# ---------- a cozinha (C01, C03, C04) ----------
TAMPO, BANCO = .765, .50                                                       # alturas da mesa e do banco
LUGAR_MENINA, LUGAR_MENINO = (.08, .62), (.62, .62)                            # C04: a avó no da menina, o neto no dele
SERVE = (-.55, .64, 48)                                                        # x, y, graus de quem serve
FORNEIRA = (-1.0, 1.01, -65)                                                   # ao lado da boca do forno, de perfil para a câmera
LAMPIAO = (-.30, 0, TAMPO + .30)                                               # entre quem serve e a menina: não tapa rosto nem prato
PRATOS = {"menina": (-.05, .26, TAMPO), "menino": (.50, .26, TAMPO), "avo": (-.30, -.24, TAMPO)}


class Cozinha:
    """Chame ceu(...) antes: é ele que aparece na janela. Depois:
        K = Cozinha(forno=1, pratos=("menina", "menino", "avo"))    # C03: forno=0; C04: pratos=("menina",)
        K.vive(t)                                                    # em quadro(t): chama do lampião e fogo do forno
    K.L = lampião, K.forno = Forno, K.pratos[nome] = prato.
    De SERVE, inclinada uns 22 graus, a mão alcança o prato da menina, não o do menino."""
    def __init__(s, forno=1.0, lamp=20, enche=65, contra=22, pratos=()):
        nevoa((.05, .03, .02), 50, 90, .1); s.k = forno; sala(5.4, 4.6, 2.7, parede=(.36, .235, .155), piso=(.15, .10, .07), janela=(0, 1.5))
        s.forno = Forno((-1.95, .95, 0)).acende(forno); s.mesa = mesa((0, 0, 0), (1.7, .8, .74)); s.banco = banco((.42, .68, 0))
        s.L = Lampiao(lamp).em(LAMPIAO); s.pratos = {n: prato(PRATOS[n]) for n in pratos}
        s.frente = painel((1.0, -3.6, 2.3), (0, .5, 1.0), enche, 2.4, (.62, .70, 1)); s.contra = painel((0, 2.12, 1.75), (0, .55, 1.1), contra, 1.0, (.42, .58, 1))

    def vive(s, t, lamp=1.0, forno=None): s.L.lig(lamp, t); s.forno.acende(s.k if forno is None else forno, t); return s


def senta_no_banco(p, lugar, graus=0.0):
    """Senta qualquer altura de gente no banco, no lugar (x, y). Chame a cada quadro, antes de corpo_ e mao."""
    p.em(lugar[0], lugar[1], 0, graus); return p.senta((BANCO + .07) / p.k - .06)


# ---------- o portão (C02) ----------
MARCA_AVO, MARCA_NETA, MARCA_NETO, MARCA_VIZINHO = (.02, -.15, 30), (-.52, -.12, 22), (-.95, -.05, 24), (.78, -1.15, 145)
OLHO_PORTAO = V((-.10, -4.2, 1.25))                                            # de onde o lugar foi pensado para ser visto


def na_rua(x, y): return abs(x + .5 + .22 * y) < 1.6 + .12 * math.sin(y * 1.7)


def avista(H, olho, pontos, alto=1.5):
    """Escolhe, entre os pontos (x, y), o que a coxilha menos esconde de quem olha de `olho`."""
    def folga(q):
        z = H(*q) + alto; return min(mistura(olho.z, z, k / 40) - H(mistura(olho.x, q[0], k / 40), mistura(olho.y, q[1], k / 40)) for k in range(1, 40))
    return max(pontos, key=folga)


def relva(H, area, evita, cor=(.40, .44, .43), n=110000, alto=.075, passo=.25, semente=4):
    """Capim baixo com geada, só fora da rua."""
    x0, x1, y0, y1 = area; nx, ny = int((x1 - x0) / passo), int((y1 - y0) / passo); m = feltro(cor, var=.3, grao=6, relevo=.3); bm = bmesh.new(); X = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            x, y = x0 + i * passo, y0 + j * passo
            if not evita(x, y): X[i, j] = bm.verts.new((x, y, H(x, y) + .006))
    for i, j in list(X):
        q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
        if all(c in X for c in q): bm.faces.new([X[c] for c in q])
    o = malha("relva", bm, m); pelo(o, n, alto, m, .006, 1.0, semente=semente); return o


class Portao:
    """Chame ceu("madrugada") antes. P = Portao(); P.H(x, y) = chão; P.abre(graus) gira a folha; P.L = lampião da neta.
    O portão vai de x = 0,30 a 1,35 em y = -0,70, com 0,85 m de altura: o pão passa por cima, perto de z = 1,05."""
    def __init__(s, lamp=30, enche=45, contra=60):
        H = s.H = campo(cor=(.25, .22, .20), onda=.8, semente=2, fios=0); relva(H, (-9, 9, -2.8, 15), na_rua)
        tufos(H, 60, (-9, 9, 1.5, 16), (.38, .41, .38), .30, 6, evita=lambda x, y: na_rua(x - .3, y) or na_rua(x + .3, y))
        y = -.70; m = feltro(CINZA, var=.3, grao=14, relevo=.5)
        for x in (.30, 1.35): entre((x, y, H(x, y) - .1), (x + .01, y, H(x, y) + 1.02), .065, m, raio2=.058, amassa=.06)
        s.folha = eixo("folha", None, (1.28, y, H(1.28, y)))
        for k in range(7): tabua((.095, .028, .74 + .02 * (k % 2)), CINZA, s.folha, (-.06 - .138 * k, 0, .46), (0, math.radians((-1) ** k * .8), 0), k)
        for z in (.26, .68): tabua((.92, .03, .08), CINZA, s.folha, (-.47, .03, z), semente=9)
        for k in range(26): x = 1.52 + .17 * k; tabua((.10, .028, .80 + .03 * (k % 3)), CINZA, None, (x, y, H(x, y) + .44), (0, math.radians(1.5 * math.sin(k * 3)), 0), k)
        for z in (.28, .68): entre((1.35, y + .03, H(1.35, y) + z), (5.9, y + .03, H(5.9, y) + z), .026, m)
        o = OLHO_PORTAO; q = avista(H, o, [(o.x - a * d, o.y + d) for d in range(40, 69, 4) for a in (.25, .28, .31)])
        s.casa, s.janela = casa((q[0], q[1], H(*q) - .05), 15, 1.3); arvore(q[0] - 5.5, q[1] + 3, H(q[0] - 5.5, q[1] + 3), 5.0)
        s.L = Lampiao(lamp, tam=.8); s.frente = painel((-1.8, -5.0, 2.6), (-.3, 0, 1.0), enche, 3.0, (.58, .70, 1)); s.contra = painel((-2.6, 3.2, 2.7), (-.3, -.1, 1.1), contra, 1.6, (.60, .72, 1))
        s.sol = sol((-.35, .90, .28), .7, (.68, .76, 1), 5)

    def abre(s, g): s.folha.rotation_euler = (0, 0, math.radians(g)); return s


def lampiao_na_mao(p, L, d="d", alvo=("t", -.30, -.38, .26)):
    """Lampião erguido à frente. Para a mão esquerda, passe d="e" e x positivo no alvo."""
    p.mao(d, alvo, cotovelo=(.8, .1, -.6)); L.em(p.ponto_mao(d) + V((0, 0, -.07))); return L


# ---------- câmeras das cenas-espelho ----------
QUADRO_MESA = dict(pos=(0, -2.55, 1.50), alvo=(0, .35, 1.08), lente=36, abertura=4.0, foco=(0, .45, 1.05))            # C03 = começo da C04
QUADRO_MESA_FIM = dict(pos=(.02, -2.05, 1.42), alvo=(.03, .35, 1.03), lente=36, abertura=3.2, foco=(0, .36, .95))    # onde a C04 para: as mãos da avó no pão


def quadro_mesa(k=0.0):
    """camera(**quadro_mesa(k)): k = 0 é a C03; k de 0 a 1 é a aproximação da C04, sem volta."""
    a, b = QUADRO_MESA, QUADRO_MESA_FIM; k = limita(k)
    return {n: tuple(mistura(x, y, k) for x, y in zip(a[n], b[n])) if isinstance(a[n], tuple) else mistura(a[n], b[n], k) for n in a}
