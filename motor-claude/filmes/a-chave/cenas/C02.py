from set import *
DUR = 5.0


def monta():
    e = Escritorio(n=40, lampada_=9, parede=(.26, .19, .25)); p = e.senta(cida()); e.tela.terminal([("tive uma ideia.", "ela")], tam=.074, luz=4); e.relogio.hora(20.4); C = [Cursor(3, 1, k) for k in range(2)]; c = Cursor(5); i = ideia()

    def quadro(t):
        e.papeis.fluxo(22, voa=0); e.tela.escreve(9); u = rampa(t, .3, 2.3); x = V((1.0, -.32, TAMPO)).lerp(V((-.12, -.30, TAMPO)), u); c.lig(1).em(x + V((.22, 0, .05 * abs(math.sin(8 * t)) * (0 < u < 1))), -6 * (0 < u < 1)); i.location = x + V((0, 0, .012)); i.rotation_euler = (0, 0, .15 * (1 - u))
        for j, q in enumerate(C): q.lig(.8).em((.62 + .22 * j, .0, TAMPO))
        p.corpo_(frente=mistura(3, 11, rampa(t, 1.8, 2.6))); p.mao("d", (-.52, -.02, TAMPO + .06)).mao("e", (.12, .02, TAMPO + .055)); p.olha(x + V((.05, 0, .05))).pisca_em(t, 1.1, 3.2, espanto=.5); camera(**CAMERA_PERTO)
    return quadro
