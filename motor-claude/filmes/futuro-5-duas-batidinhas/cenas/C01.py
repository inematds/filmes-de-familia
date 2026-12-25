from set import *
DUR = 5.8


def monta():
    Q = Quarto("noite", parede=(.30, .24, .24)); a, n = avo31(), neta31(); sorriso(a, .8); sorriso(n, .8); [aro(n.R * .30, n.R * .09, feltro((.95, .42, .04)), n.cabeca, (x * n.R * .58, n.R * .14, n.R * 1.74)) for x in (-1, 1)]

    def quadro(t):
        deita_na_cama(n, .06, -.06).olha(lado=46 - 26 * rampa(t, .2, 1), cima=-14).rosto(pisca=max(0, rampa(t, 4.6, 5.3), 1 - abs(t - 1.6) / .14)); n.mao("d", None).mao("e", None); k = rampa(t, .3, 1.5); Q.cama.coberta.location.x = -.07 - .20 * (1 - k); a.em(.78, .72, 0, 4).corpo_(frente=33)
        s = V((.89, -.09, .945 + .20 * batidas(t, 2.3))); a.mao("d", V((.50 + .18 * k, .04, .96)).lerp(s, rampa(t, 1.6, 2.2)), cotovelo=(.8, .2, -.5)).mao("e", (1.16, .24, .96), cotovelo=(.8, .2, -.5)); a.olha((1.08, -.1, .80), k=.75).pisca_em(t, 1.9, 4.3); camera(**quadro_quarto(t / DUR))
    return quadro
