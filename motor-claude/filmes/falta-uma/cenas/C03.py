from set import *
DUR = 5.0


def monta(idade=1):
    """O pai pendura o lampião no moirão. A C14 é esta mesma cena, com o pai mais velho."""
    ceu("noite", estrelas=1, luz=1.1); H = campo(semente=1); luar(1.5); painel((-3, -3, 2.6), (.3, -.3, 1.3), 26, 2.5, (.5, .62, 1))
    P, L = porteira(H, 60, 26); p = pai(idade); p.em(.62, -.62, H(.6, -.6), -52)

    def quadro(t):
        k = rampa(t, .1, 1.5); s = rampa(t, 1.9, 2.8); m = V((.42, -.80, 1.22)).lerp(P.gancho, k); pega = V((.01, -.03, .035))
        if t < 1.7: p.mao("d", m + pega, cotovelo=(.6, .3, -.7)); L.em(m)
        else: p.mao("d", (P.gancho + pega).lerp(V((.40, -.92, .95)), rampa(t, 1.7, 2.7)), cotovelo=(.6, .3, -.7)); L.em(P.gancho)
        p.mao("e", None); L.lig(1, t); p.corpo_(torce=26 * s); p.olha(V((.05, -.25, 1.42)).lerp(V((3.2, 5.0, 1.7)), s)).pisca_em(t, 1.8, 3.9, triste=.5 + .5 * s); camera(**QUADRO_MOIRAO)
    return quadro
