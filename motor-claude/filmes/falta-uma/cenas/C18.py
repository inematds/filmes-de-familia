from set import *
DUR = 6.4


def monta():
    ceu("noite", estrelas=1, luz=1.15); H = campo(semente=1, capim=(.15, .16, .075)); luar(1.7); painel((-3, -6, 3), (0, 0, 1), 75, 4, (.55, .67, 1)); painel((2.6, 3.5, 2.6), (1.15, .4, 1.2), 90, 1.2, (.55, .7, 1))
    P, L = porteira(H, lamp=62); arvore(-9, 13, H(-9, 13)); p, f = pai(3), filho(4); M = mala(); p.em(-.70, -.75, H(-.7, -.75), 66); O = bando(4)

    def quadro(t):
        fila(O, H, t, inicio=16.4, esp=1.3); x, y = 1.2, 4.7 - .98 * min(t, 4.2); f.em(x, y, H(x, y), mistura(0, -38, rampa(t, 3.9, 4.7))).passo(t * .95, 1 - rampa(t, 3.8, 4.3)); f.mao("e", None).mao("d", ("t", -.31, 0, -.06)); M.location = f.ponto_mao("d"); M.rotation_euler = (0, 0, math.pi / 2 - .5)
        n = rampa(t, 3.6, 4.0); b = abs(math.sin(math.pi * t * .8)) * (1 - n); fim = rampa(t, 5.0, 6.1); p.mao("d", ("t", -.12, -.50 + .12 * fim, .50 - .10 * b + .04 * n - .22 * fim), cotovelo=(.8, 0, -.8)); lampiao_na_mao(p, L); L.lig(1, t)      # o dedo para no ar
        p.olha((1.2, .1, .75) if t < 3.3 else (1.2, .5, 1.5)).pisca_em(t, 3.3, 4.7, 5.0, triste=.6 + .4 * n, espanto=n); f.olha((-.7, -.75, 1.45)).pisca_em(t, 4.9, triste=1)
        camera(**{**QUADRO_PORTEIRA, "pos": (.62 - .02 * t, -6.9 + .26 * t, 1.65), "alvo": (.58 - .04 * t, 0, 1.0 + .02 * t)})
    return quadro
