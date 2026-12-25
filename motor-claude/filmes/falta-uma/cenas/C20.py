from set import *
DUR = 6.0


def monta():
    ceu("noite", estrelas=1, luz=1.2); H = campo(semente=1); luar(2.0); painel((-3, -3, 2.6), (.3, -.3, 1.3), 42, 2.5, (.5, .62, 1)); P, L = porteira(H, 60, 26); p = pai(3); p.em(.62, -.62, H(.6, -.6), -52); f = filho(4, chapeu=None); f.em(.84, .92, H(.8, .9), -22)

    def quadro(t):
        k, s = rampa(t, .3, 1.2), rampa(t, 2.5, 3.6); L.em(P.gancho); L.lig(1 - rampa(t, 1.5, 2.3), t); p.mao("d", V((.42, -.86, 1.02)).lerp(P.gancho + V((.11, -.05, -.16)), k * (1 - s)), cotovelo=(.6, .3, -.7)).mao("e", None); p.corpo_(torce=-16 * s)
        p.olha(V((.05, -.25, 1.38)).lerp(V((.42, .5, 1.62)), s)).pisca_em(t, 2.4, 4.6, sorri=s, triste=.5); f.olha((.62, -.6, 1.5)).pisca_em(t, 1.4, 3.8, 5.2, sorri=1, triste=.3); camera(**QUADRO_MOIRAO)
    return quadro
