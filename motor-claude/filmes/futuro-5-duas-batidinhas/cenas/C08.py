from set import *
DUR = 6.0


def monta():
    Q = Quarto("noite", parede=(.30, .24, .24), peito=.24, enche=34); a, r = avo31(), Robo(); Q.cama.coberta.location.x = -.08

    def quadro(t):
        ab = rampa(t, 3.0, 3.8); deita_na_cama(a, -.28, -.04, .68).olha(lado=mistura(40, 12, ab), cima=-14 - 8 * ab).rosto(pisca=max(1 - ab, 1 - abs(t - 4.7) / .14, 0), triste=.8, espanto=.8 * ab); a.mao("d", None).mao("e", (.50, -.20, .95), cotovelo=(.3, -.7, -.3)); b = batidas(t, 1.1, .85)
        r.em(.60, .62, .36, 12).corpo_(18).mao("e", (.88, -.08, 1.03 + .21 * b), polo=(.6, .2, -.2)).mao("d", (.40, .10, 1.0), polo=(.6, .2, -.3)).olha((1.10, 0, .82), tomba=5 * ab).olhos_(t, 1, 4.2); camera((.66, -2.45 + .03 * t, 1.55), (.72, .2, 1.06), 40, abertura=3.5, foco=(.9, 0, .9))
    return quadro
