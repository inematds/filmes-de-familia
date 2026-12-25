from set import *
DUR = 4.4


def monta():
    """O auge de perto: o dedo do pai no ar, os olhos que reconhecem o filho."""
    ceu("noite", estrelas=1, luz=1.15); H = campo(semente=1, capim=(.15, .16, .075)); luar(1.7); P, L = porteira(H, lamp=34); L.raiz.scale = (.9,) * 3; p = pai(3); z = H(-.7, -.75); p.em(-.70, -.75, z, 66)
    painel((1.4, -2.2, 1.9), (-.7, -.75, 1.45), 26, 1.2, (.70, .78, 1)); painel((-2.6, .8, 2.3), (-.7, -.75, 1.5), 60, 1, (.55, .7, 1))

    def quadro(t):
        ve = rampa(t, .7, 1.3); fim = rampa(t, 2.0, 3.6); b = .10 * abs(math.sin(math.pi * t * .8)) * (1 - ve)
        p.mao("d", ("t", -.13, -.50 + .16 * fim, .50 - b + .04 * ve - .16 * fim), cotovelo=(.8, 0, -.8)); lampiao_na_mao(p, L, alvo=("t", .38, -.34, .26)); L.lig(1, t); p.corpo_(frente=3 - 5 * ve + 4 * fim)
        p.olha(V((1.2, -.9, .75)).lerp(V((1.7, -.35, 1.62)), ve)).pisca_em(t, .7, 2.1, 2.5, triste=.45 + .55 * ve, espanto=ve * (1 - .6 * fim), sorri=fim); camera((1.02 - .06 * t, -1.52 + .02 * t, 1.46), (-.60, -.74, 1.44), 44, abertura=2.8, foco=(-.62, -.8, 1.5))
    return quadro
