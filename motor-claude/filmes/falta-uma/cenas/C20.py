from set import *
DUR = 5.2


def monta():
    ceu("noite", estrelas=1, luz=1.1); H = campo(semente=1, capim=(.15, .16, .075)); luar(1.8); P, L = porteira(H, 80, 44); painel((-2.6, -3.6, 2.6), (.6, -.6, 1.4), 32, 2, (.6, .7, 1))
    p, f = pai(3), filho(4, chapeu=None); M = mala(); M.location = (1.65, -.72, H(1.6, -.7) + .50); O = bando(2, 5); O[0].em(2.75, -.1, H(2.7, 0), -70); O[1].em(-1.35, .9, H(-1.3, .9), 60)

    def quadro(t):
        k, a = rampa(t, 0, 1.3), rampa(t, .5, 1.6); d = mistura(.95, .335, k); cx = .62; bate = .02 * max(0, math.sin(7 * t)) * (t > 2)
        p.em(cx - d / 2, -.75, H(.4, -.7), 84).passo(.25 * k, .5 * (1 - k)); f.em(cx + d / 2 + .02, -.75, H(.8, -.7), -90).passo(.25 * k, .5 * (1 - k)); p.corpo_(frente=5 * a); f.pose_pernas((26 * a, 48 * a), (26 * a, 48 * a)).corpo_(frente=15 * a, abaixa=.20 * a)
        p.mao("d", ("t", -.24, -.36 - .12 * a - bate, .56 - .04 * a), cotovelo=(1, .1, .1)).mao("e", ("t", .22, -.36 - .12 * a, .36), cotovelo=(1, .1, -.1)); f.mao("e", ("t", .24, -.34 - .13 * a, .58), cotovelo=(1, .1, .1)).mao("d", ("t", -.22, -.36 - .12 * a, .40), cotovelo=(1, .1, -.1))
        p.olha(lado=-26 * a, cima=4, tomba=10 * a).rosto(pisca=a * (t > .9), triste=1, sorri=1); f.olha(lado=-24 * a, cima=-14 * a, tomba=12 * a).rosto(pisca=a * (t > 1.2), triste=1)
        L.em(P.gancho); L.lig(1, t); O[0].cabeca_(2, 10 * math.sin(t)); O[1].cabeca_(4, -8 * math.sin(t)); camera((.35, -3.75, 1.45), (.55, -.6, 1.28), 46, abertura=3.2, foco=(.6, -.8, 1.4))
    return quadro
