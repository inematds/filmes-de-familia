from set import *
DUR = 5.2


def monta():
    e = Escritorio("manha", dia=True, n=24, parede=(.26, .19, .25)); b = e.senta(teo()); a = cida(); a.em(-1.02, .74, 0, 24); e.tela.terminal([("", "eu")], tam=.085, luz=3); e.relogio.hora(9.0); mostra(e.luz.parent, False); acende(e.luz, 0)

    def quadro(t):
        e.papeis.fluxo(2, voa=0); e.tela.escreve(0, t % 1.0 < .68); a.corpo_(frente=5); a.mao("d", None).mao("e", (-.66, .50, 1.16), cotovelo=(.6, .3, -.7)); a.olha(e.tela.ponto().lerp(V((-.36, .3, 1.25)), rampa(t, 2.6, 3.3))).pisca_em(t, 1.2, 3.0, sorri=1); b.corpo_(frente=5); b.mao("d", (-.30, -.03, TAMPO + .06)).mao("e", (-.04, -.02, TAMPO + .055)); b.olha(V((-1.0, .5, 1.5)).lerp(e.tela.ponto(), rampa(t, .8, 1.6))).pisca_em(t, 1.0, 3.6, espanto=.6); camera((-.10, -2.65, 1.60), (-.14, .20, 1.16), 37, abertura=4.5, foco=(-.3, .3, 1.2))
    return quadro
