from set import *
DUR = 4.8


def monta():
    ceu("noite", estrelas=1.3, luz=1.1); H = campo(semente=1, fios=30000); painel((.4, -3.0, 1.0), (0, 0, 1.4), 24, 1.2, (1, .74, .44)); painel((2.6, 2.0, 2.8), (0, 0, 1.5), 60, 1.2, (.5, .64, 1)); q = V((12.6, 60, 20.6)); estrela(pos=q, raio=.52); p, f = pai41(1), filha41(); z = H(0, 0); sorriso(f, .8)

    def quadro(t):
        k = rampa(t, .3, 1.6); a = V((4.6, -3.4, 5.4)); p.em(-.30, .1, z, 24).corpo_(frente=-3); p.mao("d", None).mao("e", (.08, -.10, z + .96), cotovelo=(.8, .2, -.8)); p.olha(a, k=.9).pisca_em(t, 1.9, 3.9); f.em(.24, -.12, z + .22, 22).corpo_(frente=-3); f.mao("d", None).mao("e", None); f.olha(V((.2, -4, 1.4)).lerp(a, k)).pisca_em(t, .5, 2.9, espanto=.5 * k); camera((.32, -2.6 + .05 * t, 1.22), (.12, 0, 1.52), 38, abertura=0)
    return quadro
