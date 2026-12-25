from set import *
DUR = 1.0


def monta():
    H = marte("marte_noite", forca=1.6); painel((-1.2, -3.6, 2.0), (-.6, 0, 1.4), 60, 1.4, (1, .80, .66)); painel((2.5, 2, 3), (-.5, 0, 1.3), 110, 1.4, (1, .50, .30)); f = astronauta(); K = Casa((4.6, 8, H(4.6, 8)), 2.3, 170); K.lig(1); estrela((.24, .55, 1), V((-9, 40, 19)), .5, 20); R = Robo()

    def quadro(t): f.em(-.75, 0, H(-.75, 0), 18); f.mao("d", None).mao("e", None); f.olha((-1.0, -3, 2.3)).rosto(); R.em(.25, .5, H(.25, .5), -6).olha((-.75, 0, 1.4)); camera((.05, -2.9, 1.35), (.15, 0, 1.42), 36)
    return quadro
