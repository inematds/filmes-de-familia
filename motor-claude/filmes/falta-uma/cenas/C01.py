from set import *
DUR = 5.6


def monta():
    ceu("tardinha"); nuvens(cor=(.75, .42, .32)); H = campo(semente=1); sol((-.75, .55, .34), 3.6, (1, .55, .28), 3); painel((-3, -6, 3), (0, 0, 1), 130, 4, (1, .75, .6))
    P, L = porteira(H); arvore(-9, 13, H(-9, 13)); arvore(12, 20, H(12, 20), 5.5, semente=4)
    p, f = pai(1), filho(1); p.em(-.70, -.75, H(-.7, -.75), 66); f.em(-1.45, -1.25, H(-1.45, -1.25), 78)
    O = bando(11); O.insert(3, Ovelha(cordeiro=True, semente=30)); O.insert(7, Ovelha(cordeiro=True, semente=31))

    def quadro(t):
        fila(O, H, t, inicio=14.2); conta(p, t, .8); lampiao_na_mao(p, L); L.lig(1, t)
        p.olha((1.2, .3, .7)).pisca_em(t, 2.1, 4.4); f.olha((1.2, .2, .6), k=.9).pisca_em(t, 1.3, 3.6, sorri=1); f.corpo_(lado=2 * math.sin(t * 1.6))
        camera(**{**QUADRO_PORTEIRA, "pos": (.62, -6.9 + .06 * t, 1.65)})
    return quadro
