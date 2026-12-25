from set import *
DUR = 5.8


def monta():
    ceu("noite", estrelas=1.3, luz=1.1); H = campo(semente=1, capim=(.15, .16, .075)); luar(1.5); painel((-2.5, -6, 3), (0, 0, 1.2), 105, 3.5, (.55, .67, 1)); cerca([(-14, 5.5), (14, 6.2)], H); estrela(raio=.34); p, f = pai41(1), filha41(); L = Lampiao(46); L.em((-1.25, .25, H(-1.25, .25) + .34))

    def quadro(t):
        k = rampa(t, .6, 2.0); p.em(-.42, 0, H(-.42, 0), 128).corpo_(frente=2); p.mao("d", V((-.42, .30, 1.0)).lerp(V((.02, .42, H(0, 0) + 1.72)), k), cotovelo=(.5, .3, -.9)).mao("e", None); p.olha(V((1, 3, 1.4)).lerp(PONTO, k)).pisca_em(t, 2.4); f.em(.52, -.06, H(.52, -.06), 150); f.mao("d", None).mao("e", None); f.olha((-.2, .3, 1.7) if t < 1.5 else V((-.2, .3, 1.7)).lerp(PONTO, rampa(t, 1.5, 2.8))).pisca_em(t, 1.6, 4.2); L.lig(1, t); camera(**{**QUADRO_COXILHA, "pos": (0, -4.7 + .16 * t / DUR, 1.30)})
    return quadro
