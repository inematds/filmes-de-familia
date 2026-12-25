from set import *
DUR = 5.0


def monta():
    Mesa("noite", janela=(-1.3, 1.62), luz=46, enche=28); p, m = pai28(False), mae28(); b = p.bone; [prato((x, y, .765)) for x, y in ((-.02, .14), (-.52, .05), (.52, .05))]; b.scale = (.86,) * 3; b.location = (.20, -.26, .79); b.rotation_euler = (0, 0, math.radians(-25))

    def quadro(t):
        k = rampa(t, .7, 1.9); senta_em(p, 0, .84, .46).corpo_(frente=13 + .5 * math.sin(t * 1.7)); p.mao("d", (-.24, .30, .80), cotovelo=(.9, .2, -.6)).mao("e", (.24, .30, .80), cotovelo=(.9, .2, -.6)); p.olha((.25, -.2, .8), k=.8).pisca_em(t, 1.4, 3.8, triste=1)
        m.em(.56, 1.20, 0, -28).corpo_(frente=9 * k); m.mao("d", V((.52, .95, 1.0)).lerp(V((.21, .74, 1.12)), k), cotovelo=(.8, .3, -.6)).mao("e", None); m.olha((0, .8, 1.25)).pisca_em(t, 2.6, triste=1); camera(**quadro_mesa(t / DUR, .35))
    return quadro
