from set import *
DUR = 5.0


def monta():
    """A oficina cheia: o Alemão, ao celular, acena para quem chega pelo portão."""
    ceu("manha"); L = oficina(capo=True); H = L.H
    luz_oficina("dia", (-.1, -1.3, 1.2))
    painel((2.6, -4.8, 3.2), (2.3, .6, 1.2), 110, 3.0, (.86, .92, 1))          # enche o lado direito, longe do portão
    painel((-1.4, -.9, 3.35), (-2.0, 3.2, 1.6), 65, 2.0, (1, .94, .84))        # parede de ferramentas

    p = alemao38(); cel = Celular(.5); cel.lig(.25)
    ax, ay = -.10, -1.45

    # quem chega
    v = pessoa(1.74, (.52, .30, .20), cor_roupa=(.17, .27, .17), calca=(.16, .13, .10), cabelo=(.09, .06, .045), bigode=(.09, .06, .045), semente=21)
    vy = -1.75

    # quem espera, à direita, sem tapar o carro erguido
    c = cliente(); c.em(2.78, -1.10, H(2.78, -1.10), -32)
    s = senhora(); sx, sy = 3.42, -1.05; banquinho((sx, sy, 0), .42); senta_em(s, sx, sy, .42, -38)

    solto, meio, alto = V((-.295, -.03, .045)), V((-.55, -.45, .50)), V((-.44, -.16, .98))

    def quadro(t):
        # o homem entra pelo portão e vai parando
        k = limita(t / 3.0); d = 1.25 * (1 - (1 - k) ** 2); vx = -3.95 + d
        v.em(vx, vy, H(vx, vy), mistura(90, 66, rampa(t, 2.2, 3.2))).passo(d * 1.0, 1 - rampa(t, 2.0, 3.0))
        b = 4 * math.sin(2 * math.pi * d) * (1 - rampa(t, 2.0, 3.0)) * .02
        v.mao("d", ("t", -.27, -.05 - b, .06)).mao("e", ("t", .27, -.05 + b, .06))
        v.olha((ax, ay, 1.70), k=.8).pisca_em(t, 1.5, 3.6, sorri=rampa(t, 1.4, 2.2))

        # o Alemão: celular no ouvido esquerdo, a mão direita sobe e acena
        p.em(ax, ay, H(ax, ay), -25).corpo_(lado=1.2 * math.sin(t * 1.3), torce=-5 * rampa(t, .4, 1.3))
        r = rampa(t, .5, 1.35); m = solto * (1 - r) ** 2 + meio * (2 * r * (1 - r)) + alto * r ** 2
        aceno = rampa(t, 1.2, 1.5) * (1 - rampa(t, 3.5, 4.2)) * math.sin(2 * math.pi * 1.25 * (t - 1.2))
        p.mao("d", ("t", m.x + .085 * aceno, m.y, m.z - .02 * abs(aceno)), cotovelo=(.9, .1, -.6))
        p.olha((vx, vy, 1.62), k=mistura(.25, .60, rampa(t, .3, 1.0)))
        p.pisca_em(t, .35, 2.7, 4.5, sorri=.4 + .6 * rampa(t, .7, 1.4))
        na_orelha(p, cel, "e")

        # os dois que esperam: só vida pequena
        c.corpo_(lado=1.0 * math.sin(t * 1.1 + 1)); c.mao("d", ("t", -.06, -.27, .16)).mao("e", ("t", .06, -.28, .19))
        c.olha((ax, ay, 1.65), k=.75).pisca_em(t, 1.1, 3.2)
        s.corpo_(frente=3 + .8 * math.sin(t * 1.4)); s.mao("d", ("t", -.07, -.30, .20)).mao("e", ("t", .07, -.31, .22))
        s.olha(V((ax, ay, 1.65)).lerp(V((vx, vy, 1.6)), rampa(t, 1.6, 2.4)), k=.7).pisca_em(t, 2.0, 4.1, sorri=.6)

        camera((-.20, -7.45 + .035 * t, 2.70), (-.15, 0, 1.15), 28)
    return quadro
