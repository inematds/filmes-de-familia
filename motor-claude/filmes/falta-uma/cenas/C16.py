from set import *
DUR = 5.0


def monta():
    ceu("noite", estrelas=.8, luz=.45); nevoa((.03, .035, .06), 60, 200, .4); sala(5.6, 3.6, 2.7, janela=(.62, 1.52)); m = feltro(CINZA); arame = liso((.2, .2, .2), .5, .6)
    caixa((60, 60, .1), feltro((.05, .06, .035)), None, (0, 34, -.55), 0); L = Lampiao(60, tam=1.25); L.em((2.72, 7.5, 1.72)); entre((2.80, 7.7, -.5), (2.80, 7.7, 1.95), .11, m)      # lá fora: a porteira e a luz
    for k in (-3, -2, -1, 1, 2): entre((2.8 + 2.3 * k, 7.7, -.5), (2.8 + 2.3 * k, 7.7, 1.2), .08, m)
    for h in (.3, .65, 1.0): entre((-7, 7.7, h), (7, 7.7, h), .012, arame)
    p = pai(3, chapeu=None); p.em(-.42, .62, 0, 142); cadeira((-.42, .60, 0), 142); mesa((1.75, .9, 0), (.9, .7, .72)); torno([(.0, 0), (.045, 0), (.05, .1), (.045, .1), (.04, .01), (.0, .01)], liso((.5, .47, .42), .4), None, (1.55, .75, .75), lados=20)
    painel((-3.0, -1.8, 1.7), (-.4, .6, .9), 120, 1.4, (1, .55, .28)); painel((.62, 1.7, 1.6), (-.4, .6, 1.2), 34, .9, (.55, .68, 1)); painel((2.6, -3, 2.4), (0, .5, 1), 45, 2, (.6, .7, 1)); luar(.6)

    def quadro(t):
        p.senta(.48); p.tronco.rotation_euler = (math.radians(7), 0, 0); p.mao("d", ("t", -.12, -.32, .02)).mao("e", ("t", .14, -.32, .02)); p.olha((2.7, 7.6, 1.45), k=.35 + .65 * rampa(t, .4, 1.6)).pisca_em(t, 2.4, 4.2, triste=1); L.lig(1, t); camera((-1.05 + .05 * t, -2.35 + .10 * t, 1.42), (.22, 1.4, 1.22), 38)
    return quadro
