"""O elenco e o lugar do filme: tudo o que se repete de uma cena para a outra mora aqui."""
import math
from mundo import *; from gente import *; from bichos import *; from coisas import *

BOINA, GOLA = (.20, .125, .075), (.36, .31, .26)


def pai(idade=1, **k):
    c = {1: (.05, .035, .03), 2: (.24, .225, .21), 3: (.66, .64, .61)}[idade]; k = {"cabelo": c, "bigode": c, **k}
    return Pessoa({1: 1.75, 2: 1.74, 3: 1.68}[idade], semente=1, **k)


def filho(idade=1, **k):
    a, q = {1: (1.10, dict(crianca=True, cor_roupa=(.12, .16, .21))), 2: (1.55, dict(cor_roupa=(.15, .17, .15))), 3: (1.76, dict(cor_roupa=(.10, .13, .17))),
            4: (1.76, dict(cor_roupa=(.10, .13, .17), barba=(.05, .035, .03)))}[idade]
    return Pessoa(a, **{"roupa": "casaco", "chapeu": "boina", "cor_chapeu": BOINA, "faixa": GOLA, "semente": 2, **q, **k})


def porteira(H, aberta=78, lamp=30):
    P = Porteira(H=H).abre(-aberta); L = Lampiao(lamp); L.em(P.gancho); cerca([(0, 0), (-15, .6)], H); cerca([(2.3, 0), (17, .8)], H); return P, L


CAMINHO = [(.7, 13.0), (1.35, 6), (1.2, 1.6), (1.15, -.4), (1.9, -2.0), (4.2, -3.2), (9, -3.8)]


def trilha(d, C=CAMINHO):
    """Ponto e direção a d metros do começo do caminho."""
    for (a, b), (c, e) in zip(C, C[1:]):
        L = math.hypot(c - a, e - b)
        if d <= L or (c, e) == C[-1]: k = d / L; return a + (c - a) * k, b + (e - b) * k, math.degrees(math.atan2(c - a, -(e - b)))
        d -= L


def fila(ovs, H, t, vel=.95, inicio=8.0, esp=1.25, caminho=CAMINHO):
    """As ovelhas em fila pela porteira. A primeira está a `inicio` metros do começo do caminho em t=0."""
    for k, o in enumerate(ovs):
        d = inicio - k * esp + vel * t + .12 * math.sin(k * 7)
        if d < 0: o.em(0, 60, -20); continue
        x, y, g = trilha(d, caminho); g2 = trilha(d + .5, caminho)[2]; x += .16 * math.sin(k * 5)
        o.em(x, y, H(x, y), g + (g2 - g) * .5).passo(t * vel * 1.15 + k * .37); o.cabeca_(4 + 5 * math.sin(t * 3 + k), 8 * math.sin(k * 3 + t * .8))


def bando(n, semente=0, **k): return [Ovelha(tam=.92 + .035 * (j % 4), semente=j + semente, **k) for j in range(n)]


def conta(p, t, ritmo=1.0, k=1.0):
    """O gesto de contar: o braço estendido e o dedo que baixa a cada ovelha."""
    b = abs(math.sin(math.pi * t * ritmo)) * k; p.mao("d", ("t", -.12, -.50, .50 - .10 * b), cotovelo=(.8, 0, -.8)); return b


def lampiao_na_mao(p, L, d="e", alvo=("t", .36, -.36, .30)): p.mao(d, alvo, cotovelo=(.8, .1, -.6)); L.em(p.ponto_mao(d) + V((0, 0, -.035)))
def luar(forca=1.1): sol((.5, .62, .75), forca, (.50, .64, 1.0), 4)


QUADRO_MOIRAO = dict(pos=(-.75, -2.55, 1.42), alvo=(.42, 0, 1.30), lente=44, abertura=2.8, foco=(.05, -.25, 1.4))      # C03 = C14 = C15 = C20
QUADRO_PORTEIRA = dict(pos=(.62, -6.9, 1.65), alvo=(.58, 0, 1.0), lente=38)                                            # C01 = C11 = C18
