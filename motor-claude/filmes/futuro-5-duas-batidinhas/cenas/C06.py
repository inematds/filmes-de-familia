from set import *
DUR = 5.4


def monta():
    Mesa("tarde", parede=(.42, .34, .27), luz=36, enche=80, contra=80); a, n = avo31(), neta31(True); sn = sorriso(n, 1); sa = sorriso(a, 0); [aro(n.R * .30, n.R * .09, feltro((.95, .42, .04)), n.cabeca, (x * n.R * .58, n.R * .14, n.R * 1.74)) for x in (-1, 1)]; [prato((x, .02, .765), False) for x in (-.46, .46)]; c1, c2 = xicara(), xicara((.35, .20, .40)); c1.location = (-.30, -.2, .765); c2.location = (.62, -.16, .765)

    def quadro(t):
        senta_em(n, -.92, .24, .46, 62).corpo_(frente=8); n.mao("d", (-.50, -.08, .81), cotovelo=(.8, .2, -.7)).mao("e", V((-.40, .22, .81)).lerp(V((-.12, .20, .82)), rampa(t, .4, 1.3)), cotovelo=(.8, .2, -.7)); k = rampa(t, 3.3, 4.6); n.olha((.85, .2, 1.25)).pisca_em(t, 1.9, 4.3, triste=.9 * k); sn(1 - k)
        senta_em(a, .92, .24, .46, -56).corpo_(frente=5); a.mao("d", (.42, .20, .81), cotovelo=(.8, .2, -.7)).mao("e", (.52, -.06, .81), cotovelo=(.8, .2, -.7)); a.olha((-.85, .2, 1.12), tomba=9 * rampa(t, 1.2, 2.2)).pisca_em(t, 1.0, 2.6, 4.0, triste=.4, espanto=.4); sa(.45); camera(**quadro_mesa(t / DUR, .55))
    return quadro
