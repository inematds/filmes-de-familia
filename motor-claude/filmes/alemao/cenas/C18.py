from set import *
DUR = 5.2


def abre_cabine(c):
    """Troca o bloco maciço da altura das portas por laterais finas, porta-malas e painel: a cabine fica oca e quem senta aparece atrás da porta."""
    r = c.raiz; bloco = next(o for o in r.children if (o.location - V((0, .60, .775))).length < 1e-3); m = bloco.data.materials[0]; mostra(bloco, False)
    est, forro = feltro((.20, .16, .13)), feltro((.13, .105, .09))
    for x in (-1, 1):
        caixa((.10, 2.66, .27), m, r, (x * .75, .60, .775), .03)              # porta
        caixa((.02, 2.02, .20), forro, r, (x * .692, .47, .795), .005)        # forro escuro por dentro
        caixa((.50, .13, .32), est, r, (x * .34, .10, .77), .02)              # o banco da frente desce até o assoalho
    caixa((1.56, .46, .27), m, r, (0, 1.70, .772), .06)                       # porta-malas
    caixa((1.56, .28, .26), m, r, (0, -.59, .772), .05)                       # base do para-brisa
    caixa((1.38, .30, .04), forro, r, (0, 1.34, .865), .01)                   # prateleira atrás do banco
    caixa((1.25, .16, .32), est, r, (0, 1.12, .77), .02)                      # o banco de trás desce até o assoalho


def prende_cabelo(p, k=.78):
    """Recolhe o cabelo solto para trás da orelha: o perfil fica livre."""
    o = next(q for q in p.cabeca.children if q.name.startswith("cabelo")); cy = p.R * .10
    for v in o.data.vertices:
        x, y = v.co.x, v.co.y - cy; d, a = math.hypot(x, y), math.atan2(x, y) * k; v.co.x, v.co.y = d * math.sin(a), cy + d * math.cos(a)
    o.data.update()


def monta():
    """O carro da mãe em primeiro plano à direita, virado para +X; o pai acena do portão, ao fundo à esquerda."""
    ceu("nublado"); L = portao(42); H = L.H; luzes("nublado", (-1.1, 0, 1.1))
    cx, cy = 1.98, -3.75; c = Carro((.72, .70, .64), aberto=True).em(cx, cy, H(cx, cy), 90); abre_cabine(c)
    bx, by, bz = c.ponto(-.34, .78, .50)                                      # banco de trás, do lado da câmera
    painel((.1, -6.9, 1.55), (bx, by, 1.05), 32, 1.2, (.84, .90, 1))          # enchimento: sem ele o rosto dela some na sombra do teto
    p, f = alemao38(), teca8(); prende_cabelo(f); px, py = -1.1, .3; f.baixo = -40

    def quadro(t):
        # o pai: uma mão acena, a outra fica escondida atrás das costas
        a = rampa(t, .1, .5) * (1 - rampa(t, 3.0, 3.9)); s = math.sin(2 * math.pi * 1.1 * t) * a; cai = rampa(t, 3.3, 4.6)
        p.em(px, py, H(px, py), 20).corpo_(frente=3 * cai, lado=1.2 * s)
        p.mao("d", ("t", -.45 + .075 * s, -.25 - .03 * cai, .87 - .16 * cai), cotovelo=(.8, .1, -.8))
        p.mao("e", ("t", .08, .27, .12), cotovelo=(.9, .35, -.2))
        p.olha((bx, by, 1.15)).pisca_em(t, 1.3, 3.2, 4.5, sorri=1 - cai, triste=.35 + .65 * cai)

        # a Teca: baixa a cabeça e olha para o colo, com o perfil um pouco aberto para a câmera
        k = rampa(t, .8, 2.7); pisca = max([0] + [1 - abs(t - i) / .14 for i in (1.2, 3.7) if abs(t - i) < .14])
        senta_em(f, bx, by, bz, c.graus); f.corpo_(frente=8 * k)
        f.mao("d", ("t", -.06, -.27, .17), cotovelo=(.5, .3, -.8)).mao("e", ("t", .05, -.28, .17), cotovelo=(.5, .3, -.8))
        f.olha(lado=-34 + 4 * k, cima=3 - 36 * k).rosto(pisca=max(.25 * k, pisca), triste=.5 + .5 * k)

        camera((.5, -7.7 + .025 * t, 1.25), (.5, 0, .80), 36, foco=(.9, -3.55, 1.1), abertura=5.6)
    return quadro
