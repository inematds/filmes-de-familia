from set import *
DUR = 4.8


def monta():
    e = Escritorio(n=30, lampada_=8); p = e.senta(osvaldo()); e.tela.terminal([("", "eu")], tam=.075, luz=5); e.relogio.hora(21.3)

    def quadro(t):
        e.papeis.fluxo(5, voa=0); liga_ = t > .5; e.tela.escreve(0, liga_ and (t - .5) % 1.0 < .68); k = rampa(t, .6, 1.1); p.corpo_(frente=mistura(9, -11, k)); p.mao("d", V((-.30, -.02, TAMPO + .06)).lerp(V((-.46, .06, 1.10)), k)).mao("e", V((-.02, -.02, TAMPO + .06)).lerp(V((-.12, .02, 1.12)), k))
        p.olha(e.tela.ponto()).pisca_em(t, 1.9, 2.2, 3.8, espanto=k, triste=.6 * k); camera(**CAMERA_PERTO)
    return quadro
