from set import *
DUR = 4.6


def monta():
    ceu("tardinha", luz=.85); H = campo(semente=6, onda=.7, cor=(.17, .16, .07), fios=0); A, B = [(0, -4), (0, .6), (-1.2, 3.4), (-4.2, 8), (-9, 15)], [(0, .6), (1.3, 3.4), (3.6, 8), (5.5, 15)]; faixa(A, H, 1.1); faixa(B, H, 1.1, sobe=.03); perto = lambda x, y: abs(x) < .8 and y < 1.5 or abs(x + (y - .6) * .52) < 1.0 and y > .5 or abs(x - (y - .6) * .42) < 1.0 and y > .5
    tufos(H, 150, (-9, 9, -2.5, 13), alto=.26, evita=perto); arvore(6.6, 13, H(6.6, 13), 4.6, copa=(.55, .16, .20)); sol((.5, .8, .28), 3.4, (1, .60, .32), 2); painel((-2, -6, 3), (0, 1, 1), 70, 3, (.7, .75, 1)); [bola(.045, feltro(c), None, (x, y, H(x, y) + .22), sub=2) for x, y, c in ((1.5 + .37 * k, 1.8 + .9 * k + .5 * (k % 3), ((.85, .55, .06), (.75, .15, .2), (.85, .8, .75))[k % 3]) for k in range(9))]
    m = mae36(); O = Orbe(26, tam=2.0)

    def quadro(t):
        d = 1.0 * t; y = -.9 + d; x = -max(0, y - .6) * .50; g = 180 - 26 * rampa(y, .2, 1.2); m.em(x, y, H(x, y) + .03, g).passo(t * 1.05); m.mao("d", None).mao("e", None); y2 = y + 1.15; q = V((-max(0, y2 - .6) * .50, y2, H(x, y2) + 1.35)); m.olha(q); O.em(q, t).lig(1, t); camera((.25, -4.6 + .12 * t, 2.15), (.05, 3, .95), 32)
    return quadro
