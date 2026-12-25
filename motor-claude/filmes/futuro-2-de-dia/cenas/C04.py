from set import *
DUR = 5.2


def monta():
    ceu("noite", luz=.35); F = Fabrica(bracos=((-.55, .95), (.95, .95), (2.45, .95), (3.95, .95)), caixas=9); p = pai28(False); b = p.bone; painel((-3.4, -4.0, 2.8), (-1.5, -.9, 1.3), 120, 1.6, (1, .90, .78)); painel((3.0, 3.0, 3.0), (-1, 0, 1.4), 110, 1.0, (.5, .75, 1))

    def quadro(t):
        F.anda(t, vel=.55, ini=-4.6, esp=1.15); k = rampa(t, 1.2, 2.4); p.em(-1.42, -.75, 0, 62).corpo_(frente=2 + 5 * k, lado=.4 * math.sin(t * 1.7)); p.mao("d", ("t", -.13, -.30, .16), cotovelo=(.8, .2, -.8)).mao("e", ("t", .10, -.32, .14), cotovelo=(.8, .2, -.8))
        b.location = p.ponto_mao("e") + V((.02, -.05, .02)); b.rotation_euler = (math.radians(24), 0, math.radians(60)); p.olha((2.2, -1.5, 1.45 - .5 * k)).pisca_em(t, 1.6, 3.4, triste=1); camera((-.35, -4.9 + .10 * t, 1.62), (.05, .2, 1.22), 36, abertura=4.5, foco=(-1.4, -.75, 1.5))
    return quadro
