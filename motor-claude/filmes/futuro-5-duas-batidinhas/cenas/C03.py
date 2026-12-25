from set import *
DUR = 5.4


def monta():
    Quarto("noite", parede=(.30, .24, .24)); a, n, r = avo31(), neta31(), Robo(); sorriso(a, .8); sn = sorriso(n, 0); [aro(n.R * .30, n.R * .09, feltro((.95, .42, .04)), n.cabeca, (x * n.R * .58, n.R * .14, n.R * 1.74)) for x in (-1, 1)]

    def quadro(t):
        b = batidas(t, 1.3, .8) + batidas(t, 3.4, .7); deita_na_cama(n, .06, -.06).olha(lado=18, cima=-24); n.pisca_em(t, .9, 3.2); n.mao("d", None).mao("e", None); sn(rampa(t, 1.5, 2.4)); q = V((.68, -.08, .97 + .18 * b))
        r.em(.32, .72, .30, 16).corpo_(16); r.mao("e", q, polo=(.6, .2, -.3)).mao("d", None).olha((.75, 0, .85), tomba=6).olhos_(t, 1, 2.9); a.em(1.02, .78, 0, -14).corpo_(frente=30); a.mao("d", q + V((.03, .02, .055)), cotovelo=(.8, .2, -.4)).mao("e", (1.12, .26, 1.0), cotovelo=(.8, .2, -.5)); a.olha((.40, .55, 1.0) if 2.9 < t < 3.5 else (.75, 0, .85), k=.75).pisca_em(t, 2.8, 4.6)
        camera(**{**quadro_quarto(t / DUR), "pos": (.30, -3.0 + .04 * t, 1.62), "alvo": (.58, .2, .98)})
    return quadro
