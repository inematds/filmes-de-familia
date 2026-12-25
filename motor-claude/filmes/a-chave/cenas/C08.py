from set import *
DUR = 5.4


def monta():
    E = Escada(); a, b = cida(), teo(); d, u = degrau(6), degrau(1); a.em(d.x, .42, d.z, -36); b.em(u.x, .45, u.z, 34); ch = chave(1.6)

    def quadro(t):
        E.luz([1] * 6); a.corpo_(frente=3 + respira(t)); a.mao("d", (d.x - .22, -.02, d.z + .92)).mao("e", None); ch.location = a.ponto_mao("d") + V((0, -.05, 0)); a.olha(degrau(1) + V((0, -.8, 1.2))).pisca_em(t, 1.5, 3.9, sorri=1); b.corpo_(frente=-2 + respira(t, 1)); b.mao("d", None).mao("e", None); b.olha(degrau(1).lerp(degrau(6), rampa(t, .6, 2.6)) + V((.4, -.8, 1.5))).pisca_em(t, 1.0, 3.1, espanto=.5); olha_escada(rampa(t, 0, 5.4) * .4)
    return quadro
