from set import *
DUR = 5.4


def monta():
    ceu("cidade", estrelas=.4, luz=.8); cidade(y=(24, 90), larg=60, n=60, alto=(12, 34), livre=5); C = Voadores(18, y=(16, 50), z=(3, 15), larg=36); caixa((60, 3.4, .3), feltro((.20, .21, .27), relevo=.2), None, (0, .5, -.15), .05); [caixa((60, .05, .05), luz_propria(AZUL_LUZ, 3), None, (0, y, .03), .01) for y in (-1.15, 2.15)]
    L = [pai36(), mae36(), neto46(3), avo31()]; O = [Orbe(7, tam=.9) for _ in L]; painel((-3, -6, 3.4), (0, 0, 1.2), 190, 3, (.66, .70, 1)); painel((4, 4, 3), (0, 0, 1.4), 110, 1.6, (1, .5, .75))

    def quadro(t):
        C.anda(t)
        for k, (p, o) in enumerate(zip(L, O)): x = 1.75 - 1.22 * k + .42 * t - .9; p.em(x, .1 * (k % 2), 0, 80).passo(t * .62 + k * .27, .8); p.corpo_(frente=4); p.mao("d", None).mao("e", None); z = 1.52 * p.k; q = V((x + .46, .1 * (k % 2) - .06, z)); p.olha(q, k=.9).pisca_em(t, 1 + k * .6, 3.2 + k * .4); o.em(q, t, k).lig(.9, t + k)
        camera((.2 + .04 * t, -5.0, 1.55), (.25, 1, 1.75), 32)
    return quadro
