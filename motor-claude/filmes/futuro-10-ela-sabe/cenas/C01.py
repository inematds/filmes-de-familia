from set import *
DUR = 5.4


def monta():
    Mesa("manha", parede=(.34, .36, .42), luz=18, enche=80, contra=60, toalha=(.55, .56, .60)); nevoa((.74, .72, .70), 14, 80, .72); cidade(y=(20, 60), larg=30, n=26, alto=(10, 24), base=-9, corpo=(.42, .47, .56), cores=((.40, .50, .62),) * 3, forca=.75, acesa=.6); nevoa((.05, .04, .07), 60, 160, .35); m, f = mae36(), filha36(); O = Orbe(16); c = xicara((.70, .70, .72)); c.location = (-.34, -.14, .765); [prato((x, .06, .765)) for x in (-.50, .50)]

    def quadro(t):
        k = rampa(t, 1.0, 2.2); senta_em(m, -.92, .24, .46, 52).corpo_(frente=6); m.mao("d", (-.52, -.12, .81), cotovelo=(.8, .2, -.7)).mao("e", (-.34, .26, .81), cotovelo=(.8, .2, -.7)); m.olha(V((-.4, 0, .8)).lerp(V((0, .1, 1.32)), k)).pisca_em(t, .9, 3.4)
        senta_em(f, .92, .24, .46, -52).corpo_(frente=6); f.mao("d", (.36, .22, .81), cotovelo=(.8, .2, -.7)).mao("e", (.50, -.06, .81), cotovelo=(.8, .2, -.7)); f.olha((-.8, .2, 1.25)).pisca_em(t, 2.1, 4.4); O.em((0, .10, 1.32), t).lig(.35 + .65 * rampa(t, 1.9, 2.8), t); camera(**quadro_mesa(t / DUR, .5))
    return quadro
