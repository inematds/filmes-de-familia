from set import *
DUR = 5.4


def monta():
    """Teca para diante da casa da mãe, limpa a pinta do nariz, olha a mão e entra na luz da porta."""
    ceu("madrugada", luz=.9); L = rua(30, 60); H = L.H; luzes("anoitecer", (2.2, 1.6, 1.15))
    painel((3.7, -.7, 1.9), (2.05, 1.55, 1.2), 24, 1.4, (.70, .80, 1))               # enchimento frio no rosto
    painel((2.75, 2.85, 1.75), (2.15, 1.5, 1.15), 16, .9, (1, .96, .89))             # a luz branca que sai da porta
    p = teca8(nariz=True); mao_e = p.bracos["e"][2]; g = feltro(GRAXA, var=.12, relevo=.2)
    borrao = [bola(.0165, g, mao_e, (-.0365, -.010, -.110), (1, 1, 1.15), sub=2, amassa=.05, semente=1),
              bola(.0160, g, mao_e, (-.0125, -.010, -.119), (1, 1, 1.0), sub=2, amassa=.05, semente=2)]
    A, B = V((2.05, 1.55, 0)), V((2.62, 1.95, 0)); G0, G1 = 62, 125; vem = V((math.sin(math.radians(G0)), -math.cos(math.radians(G0)), 0))
    SOLTO, NARIZ, VER = V((.27, -.03, .04)), V((.075, -.245, .79)), V((.10, -.34, .62))
    C_NARIZ, C_VER = V((.9, -.1, -.6)), V((.5, .1, -1.0))

    def quadro(t):
        # chega, para, e só no fim vai para a porta
        falta = .20 * (1 - rampa(t, 0, .7)); k = rampa(t, 3.8, 5.25); q = A.lerp(B, k) - vem * falta; graus = mistura(G0, G1, rampa(t, 3.7, 4.5))
        anda = (.20 - falta) + (B - A).length * k; forca = .6 * (1 - rampa(t, .25, .7)) + .75 * rampa(t, 3.8, 4.15) * (1 - rampa(t, 4.85, 5.25))
        p.em(q.x, q.y, H(q.x, q.y), graus).passo(anda * 1.3, forca)
        sobe, desce, solta = rampa(t, .6, 1.35), rampa(t, 2.1, 2.75), rampa(t, 3.6, 4.3); ve = desce * (1 - rampa(t, 3.5, 4.0))
        p.corpo_(frente=4 * ve, lado=2.5 * p.balanco)

        # a mão de trás limpa o nariz, para não tapar o rosto
        m = SOLTO.lerp(NARIZ, sobe).lerp(VER, desce).lerp(SOLTO, solta); m.y -= .14 * math.sin(math.pi * sobe) + .10 * math.sin(math.pi * solta)
        if 1.35 < t < 2.1: m.x += .028 * math.sin(2 * math.pi * 1.6 * (t - 1.35)) * (1 - rampa(t, 1.9, 2.1))
        m.y -= .08 * p.balanco * (solta if t > 3 else 1 - sobe)
        p.mao("e", ("t", *m), cotovelo=tuple(C_NARIZ.lerp(C_VER, desce))); p.mao("d", ("t", -.27, -.03 + .08 * p.balanco, .04))
        mostra(p.nariz, t < 1.7)
        for b in borrao: mostra(b, t >= 1.7)

        # o olhar: a porta, a mão, a porta de novo; no fim a cabeça fica de perfil para a câmera
        vira = G0 + 14 * (1 - rampa(t, .5, 1.2)) + 6 * desce; vira = mistura(vira, 103, rampa(t, 3.5, 4.3)); cima = mistura(2 * (1 - sobe) - 24 * ve, 4, rampa(t, 3.6, 4.3))
        p.olha(lado=vira - graus, cima=cima, tomba=-3 * ve)
        p.pisca_em(t, .4, 1.6, 3.45, 4.7, triste=.3 + .6 * desce)
        camera((2.95, -.35 + .015 * t, 1.20), (2.41, 1.68, 1.08), 42, abertura=3.2, foco=(q.x, q.y, 1.24))
    return quadro
