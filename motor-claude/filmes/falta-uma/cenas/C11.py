from set import *
DUR = 5.0


def monta():
    ceu("nublado"); nuvens(cor=(.55, .57, .60), n=12); H = campo(semente=1, cor=(.12, .115, .06), capim=(.23, .205, .11)); sol((-.5, .3, .9), 1.7, (.92, .95, 1), 25); painel((-3, -6, 3), (0, 0, 1), 90, 4)
    P, L = porteira(H, lamp=22); arvore(-9, 13, H(-9, 13)); arvore(12, 20, H(12, 20), 5.5, semente=4); p, f = pai(2), filho(2); p.em(-.70, -.75, H(-.7, -.75), 66); f.em(-1.50, -1.25, H(-1.45, -1.25), 78); O = bando(4)

    def quadro(t):
        fila(O, H, t, inicio=12.9); n = rampa(t, 3.0, 3.7); b = abs(math.sin(math.pi * t * .8)) * (1 - n); p.mao("d", ("t", -.12 - .15 * n, -.50 + .32 * n, .50 - .10 * b - .52 * n), cotovelo=(.8, 0, -.8)); lampiao_na_mao(p, L); L.lig(1, t)
        p.olha((1.2, .3, .7) if t < 3.2 else (1.2, 7, 1.1)).pisca_em(t, 1.6, 3.2, triste=.8); f.olha((1.2, .2, .6) if t < 3.4 else (-.6, -.8, 1.5)).pisca_em(t, 1.0, 3.4, triste=.6); camera(**{**QUADRO_PORTEIRA, "pos": (.62, -6.9 + .06 * t, 1.65)})
    return quadro
