from set import *
DUR = 5.4


def monta():
    H = marte("marte_poente", semente=6); bola(3.4, luz_propria((.70, .88, 1), 8, False), None, (-14, 180, 18.5), sub=4, amassa=0); [bola(r_, luz_propria(c_, 1, False), None, (-14, y_, 18.5), (1, .05, 1), sub=5, amassa=0) for r_, y_, c_ in ((7.5, 190, (.40, .62, .92)), (13, 192, (.31, .49, .77)), (20, 194, (.27, .41, .66)))]; sol((-.12, 1, .12), 1.8, (.55, .76, 1), 3); painel((3.2, -5, 3), (0, 0, 1), 95, 3, (1, .72, .52)); K = [Casa((x, y, H(x, y)), r, 130) for x, y, r in ((4.6, 6.5, 2.1), (8.6, 11.5, 2.6), (-7.5, 14, 2.3))]; [k.lig(1) for k in K]; f = astronauta(); R = Robo(); Fl = Flocos((0, 0, 1.4), 70, 4, (1, .62, .35), .5, .008, (.5, 0, .03))

    def quadro(t): Fl.anda(t); x = -1.9 + .52 * t; v = rampa(t, 2.6, 3.8); f.em(x, 0, H(x, 0) + .03 * abs(math.sin(t * 3.0)), 84).passo(t * .62, .9).corpo_(frente=6); f.mao("d", None).mao("e", None); f.olha(lado=12 - 10 * v, cima=4).pisca_em(t, 1.6, 3.8); R.em(x - 1.15, .35, H(x - 1.15, .35) + .02, 84).olha((x, 0, 1.5)).olhos_(t, 1, 2.4); camera((.25, -5.0 + .06 * t, 1.38), (.25, 2, 1.42), 33)
    return quadro
