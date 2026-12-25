from set import *
DUR = 5.6


def monta():
    Q = Quarto("noite", cor=(.10, .17, .34)); p, f = pai28(), filho28()

    def quadro(t):
        deita_na_cama(f, .06, -.06, .66).olha(lado=52, cima=-14 + 1.2 * math.sin(t * 1.8)).rosto(pisca=1); f.mao("d", None).mao("e", None)
        k = rampa(t, .5, 1.9); sai = rampa(t, 2.9, 3.6); anda = max(0, t - 3.3); Q.cama.coberta.location.x = -.16 * (1 - k)
        p.em(.52 - .62 * anda, .80, 0, -92 * sai); p.passo(anda * 1.0, rampa(t, 3.2, 3.6)); p.corpo_(frente=mistura(30, 3, sai))
        m = V((.56 + .16 * k, .10, .84)); p.mao("d", m if sai < .3 else None, cotovelo=(.8, .2, -.6)); p.mao("e", m + V((.24, 0, 0)) if sai < .3 else None, cotovelo=(.8, .2, -.6))
        p.olha((1.1, 0, .72)) if t < 3.0 else p.olha(lado=20 * (1 - rampa(t, 3.2, 4.2)), cima=-14); p.pisca_em(t, 2.2, 4.4, triste=.5); camera(**quadro_quarto(t / DUR))
    return quadro
