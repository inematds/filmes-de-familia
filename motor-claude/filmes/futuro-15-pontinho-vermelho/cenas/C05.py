from set import *
DUR = 5.0


def monta():
    ceu("noite", estrelas=1.3, luz=1.1); H = campo(semente=1, capim=(.15, .16, .075)); luar(1.5); painel((-2.5, -6, 3), (0, 0, 1.2), 100, 3.5, (.55, .67, 1)); painel((.1, -2.9, 1.0), (0, 0, 1.45), 22, 1.0, (1, .72, .44)); cerca([(-14, 5.5), (14, 6.2)], H); estrela(raio=.34); p, f = pai41(2), astronauta(False); L = Lampiao(46); E = elmo(); E.scale = (.92,) * 3

    def quadro(t):
        k = rampa(t, .7, 2.0); p.em(-.52, 0, H(-.52, 0), 52); p.mao("d", ("t", -.33, -.12, -.02)).mao("e", None); L.em(p.ponto_mao("d") + V((0, 0, -.03))); L.lig(1, t); p.olha((.5, 0, 1.52)).pisca_em(t, 1.6, 3.9, triste=.9); f.em(.55, -.05, H(.55, -.05), -34); f.mao("e", ("t", .24, -.25, .16), cotovelo=(.8, .1, -.8)).mao("d", None); E.location = f.ponto_mao("e") + V((.05, -.14, .02)); E.rotation_euler = (0, 0, math.radians(-20)); f.olha(V((-.5, 0, 1.6)).lerp(PONTO, k * .0)).pisca_em(t, 2.2, 4.2, triste=.5); camera(**{**QUADRO_COXILHA, "pos": (0, -4.7 + .16 * t / DUR, 1.30)})
    return quadro
