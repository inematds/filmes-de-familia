from set import *
DUR = 5.4


def monta():
    ceu("noite", luz=.12); F = Fabrica(bracos=((-3.6, .95), (-1.8, .95), (0, .95), (1.8, .95), (3.6, .95)), caixas=10); p = pai28(); [setattr(b.luz.data, "energy", 7) for b in F.long]; mp = feltro((.10, .11, .13), var=.2, grao=5, relevo=.3); caixa((6.5, .12, 6), mp, None, (5.90, -.85, 3), .01); caixa((.95, .05, 2.10), luz_propria((1, .66, .34), 1.5), None, (3.30, -.92, 1.05), .01); [caixa(q, feltro((.60, .40, .05), relevo=.2), None, w, .015) for q, w in (((.09, .10, 2.18), (2.79, -.94, 1.09)), ((.09, .10, 2.18), (3.81, -.94, 1.09)), ((1.11, .10, .09), (3.30, -.94, 2.16)))]; painel((3.9, -1.5, 1.3), (0, -1.6, .9), 130, .9, (1, .66, .32)); painel((0, -7, 4), (0, 0, 1), 60, 3, (.4, .6, 1))

    def quadro(t):
        F.anda(t, vel=.55, ini=-5.6, esp=1.15); [F.luz(3 - j, 1 - (t > .7 + .55 * j)) for j in range(4)]; x = -.9 + .70 * t; p.em(x, -1.55, 0, 88).passo(t * .92).corpo_(frente=6); p.mao("d", None).mao("e", None); p.olha(cima=-14).pisca_em(t, 2.0, triste=1); camera((.4, -7.4 + .10 * t, 2.3), (.5, 1.6, 1.55), 34)
    return quadro
