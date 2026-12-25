from set import *
DUR = 4.8


def monta():
    Q = Quarto("noite", cor=(.10, .17, .34)); lua((-13.1, 90, 4.0), 3.0); p, f = pai28(), filho28(); M = mala((.40, .24, .06)); M.scale = (.55,) * 3

    def quadro(t):
        deita_na_cama(f, .06, -.04, .66).olha(lado=22, cima=-10 + 1.2 * math.sin(t * 1.8), tomba=8).rosto(pisca=1); f.mao("d", None).mao("e", None); Q.cama.coberta.location.x = -.05
        d = min(t, 2.5); fim = rampa(t, 2.3, 3.1); p.em(-1.55 + .66 * d, .86, 0, mistura(82, 38, fim)); p.passo(t * 1.0, 1 - rampa(t, 2.3, 2.7)); p.corpo_(frente=7 + 5 * fim); p.mao("d", ("t", -.29, -.04, -.02)).mao("e", None); M.location = p.ponto_mao("d") + V((0, 0, .02)); M.rotation_euler = (0, 0, math.radians(p.graus + 90))
        p.olha((1.1, .05, .75), k=.8).pisca_em(t, 1.2, 3.6, triste=.9); camera(**quadro_quarto(t / DUR))
    return quadro
