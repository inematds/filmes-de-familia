from set import *
DUR = 5.2


def monta():
    Mesa("noite", janela=(-1.35, 1.62), pendura=False, enche=13, contra=22); a, n = avo46(1), neto46(1); B = Bolo(7, forca=30, pos=(.08, .12, .765)); sorriso(a, .7); sorriso(n, 1)

    def quadro(t):
        k = rampa(t, .8, 1.8); senta_em(a, -.26, .74, .46, 10).corpo_(frente=6); a.mao("d", (-.46, .22, .81), cotovelo=(.8, .2, -.7)).mao("e", V((-.02, .34, .82)).lerp(V((.30, .60, 1.02)), k), cotovelo=(.8, .3, -.6)); a.olha(V((.1, .1, .95)).lerp(V((.46, .50, 1.15)), k), k=.8).pisca_em(t, 1.5, 3.8); senta_em(n, .46, .68, .62, -12).corpo_(frente=8); n.mao("d", (.30, .28, .81), cotovelo=(.8, .2, -.7)).mao("e", (.58, .28, .81), cotovelo=(.8, .2, -.7)); n.olha(V((.1, .1, .95)).lerp(V((-.2, .55, 1.36)), rampa(t, 2.2, 3.0)), k=.8).pisca_em(t, 2.3, 4.4); B.lig(1, t); camera(**quadro_mesa(t / DUR, .55))
    return quadro
