from set import *
DUR = 5.0


def monta():
    ceu("noite", luz=.35); F = Fabrica(caixas=7); p = pai28(); c = caixote(semente=9); painel((-2.2, -4.2, 3.4), (0, .4, 1.2), 150, 2.4, (.92, .95, 1)); painel((2.6, 3.0, 3.0), (0, .7, 1.4), 120, 1.0, (.5, .75, 1))

    def quadro(t):
        F.anda(t, ini=-4.2, esp=1.45); k = rampa(t, .5, 1.6); solta = rampa(t, 1.9, 2.4); z = mistura(1.10, .83, k); x = .42 * max(0, t - 1.7); y = mistura(.22, -.02, k)
        p.em(0, .78, 0, 0).corpo_(frente=mistura(4, 20, k) - 8 * solta); c.location = (x, y, z)
        for d, s in (("d", -1), ("e", 1)): p.mao(d, V((s * .225, y + .03, z + .14)) if solta < .5 else V((s * mistura(.225, .30, solta), .34, 1.0)), cotovelo=(.9, .3, -.5))
        p.olha((x, 0, .95), k=.7).pisca_em(t, 1.8, 3.9, triste=.3); camera((.35 - .05 * t, -4.3, 1.75), (0, .5, 1.28), 38, abertura=4, foco=(0, .6, 1.4))
    return quadro
