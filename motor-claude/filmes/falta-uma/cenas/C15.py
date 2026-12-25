from set import *
DUR = 4.4


def monta():
    ceu("madrugada", estrelas=.4, luz=1.0); H = campo(semente=1, cor=(.36, .40, .44), capim=(.62, .68, .74)); luar(1.6); painel((-3, -3, 2.6), (.3, -.3, 1.3), 30, 2.5, (.55, .68, 1)); P, L = porteira(H, 60, 26); p = pai(2); p.em(.62, -.62, H(.6, -.6), -52)
    gelo = feltro((.80, .85, .90), var=.05, relevo=.6); pelo(bola(.10, gelo, None, (.02, 0, H(0, 0) + 1.71), (1, 1, .35)), 900, .012, gelo, .003); fl = Flocos((.4, -.2, 1.5), 150, 2.4, (.85, .92, 1), .7, .006, (.12, 0, -.10))

    def quadro(t):
        L.em(P.gancho); L.lig(rampa(t, 1.0, 1.7), t); s = rampa(t, 2.0, 2.9); p.mao("d", (P.gancho + V((.11, -.05, -.16))).lerp(V((.42, -.86, 1.02)), s), cotovelo=(.6, .3, -.7)); p.mao("e", (P.gancho + V((.13, -.13, -.30))).lerp(V((.52, -1.0, 1.0)), s), cotovelo=(.6, .3, -.9))
        p.corpo_(torce=20 * s); p.olha(V((.05, -.25, 1.35)).lerp(V((3.0, 5.0, 1.7)), s)).pisca_em(t, .7, 3.2, triste=.8); fl.anda(t); camera(**QUADRO_MOIRAO)
    return quadro
