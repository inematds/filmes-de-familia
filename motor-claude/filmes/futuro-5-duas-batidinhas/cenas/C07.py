from set import *
DUR = 5.4


def monta():
    Q = Quarto("noite", parede=(.30, .24, .24), peito=.24); a, n, r = avo31(), neta31(True), Robo(); painel((-.75, -.9, 1.6), (-1.6, 1.1, 1.15), 17, .6, (1, .78, .58)); painel((1.25, -1.5, 1.9), (1.05, 0, .9), 16, .6, (1, .78, .56)); [aro(n.R * .30, n.R * .09, feltro((.95, .42, .04)), n.cabeca, (x * n.R * .58, n.R * .14, n.R * 1.74)) for x in (-1, 1)]

    def quadro(t):
        deita_na_cama(a, -.28, -.04, .68).olha(lado=34, cima=-14).rosto(pisca=1 if t > 1.4 else rampa(t, .7, 1.4), triste=.4); a.mao("d", None).mao("e", (.50, -.20, .95), cotovelo=(.3, -.7, -.3)); k = rampa(t, 1.0, 2.8); Q.cama.coberta.location.x = -.34 + .28 * k
        r.em(.62, .74, .32, 4).corpo_(12).mao("d", V((.44 + .24 * k, .06, 1.02)), polo=(.6, .2, -.3)).mao("e", V((.76 + .24 * k, .08, 1.04)), polo=(.6, .2, -.3)).olha((1.05, 0, .8)).olhos_(t, 1, 3.3); n.em(-1.62, 1.16, 0, 44).corpo_(frente=3); n.mao("d", None).mao("e", ("t", .12, -.20, .40)); n.olha((.9, .1, .8)).pisca_em(t, 2.0, 4.2, triste=1); camera(**quadro_quarto(t / DUR))
    return quadro
