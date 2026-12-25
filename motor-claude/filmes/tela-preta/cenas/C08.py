from set import *
DUR = 5.8


def monta():
    e = Escritorio(n=44, lampada_=9); p = e.senta(osvaldo()); e.tela.terminal([("lendo a pasta...", "ela"), ("separando por mês...", "ela"), ("quase pronto.", "ok")], tam=.060, luz=5); e.relogio.hora(21.6); C = [Cursor(4, 1, k) for k in range(3)]

    def quadro(t):
        e.papeis.fluxo(max(0, t - .3) * 9.2, voa=7); e.tela.escreve(9, False)
        for j, c in enumerate(C): c.lig(1).anda((-.62 + .42 * j, -.30, TAMPO), (-.02 + .42 * j, -.30, TAMPO), t, 3.0, .08)
        p.corpo_(frente=-4 + 1.5 * math.sin(3 * t)); p.mao("d", (-.60, .02, 1.02)).mao("e", (.04, .06, 1.02)); p.olha((mistura(-.9, 1.0, .5 - .5 * math.cos(1.5 * t)), -.4, 1.05)).pisca_em(t, 1.7, 3.9, espanto=1 - rampa(t, 2, 4), sorri=1); camera(V((.05, -3.05, 1.62)).lerp(V((.05, -2.75, 1.55)), t / 5.8), (.04, .10, 1.05), 36, abertura=5, foco=(0, 0, 1.1))
    return quadro
