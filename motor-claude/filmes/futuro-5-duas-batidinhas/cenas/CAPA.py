from set import *
DUR = 1.0


def monta():
    Q = Quarto("noite", parede=(.30, .24, .24), peito=.24, enche=40); a, r = avo31(), Robo(); Q.cama.coberta.location.x = -.08

    def quadro(t):
        deita_na_cama(a, -.28, -.04, .68).olha(lado=40, cima=-14).rosto(pisca=1); a.mao("d", None).mao("e", (.50, -.20, .95), cotovelo=(.3, -.7, -.3)); r.em(.56, .62, .36, 12).corpo_(16).mao("e", (.88, -.08, 1.10), polo=(.6, .2, -.2)).mao("d", None).olha((1.0, -.1, .85)); camera((.42, -2.55, 1.44), (.44, .2, 1.16), 39, abertura=4, foco=(.5, .4, 1.0))
    return quadro
