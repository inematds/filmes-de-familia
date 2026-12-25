from set import *
DUR = 4.8


def monta():
    e = Escritorio("tardinha", n=30); p = e.senta(osvaldo()); e.tela.chat(); e.relogio.hora(17.5); k = Copia(p, e.tela)

    def quadro(t): e.papeis.fluxo(3, voa=0); e.tela.conversa(2 + int(t > .4) + int(t > 1.2)); k.anda(t, .2); camera(**CAMERA_MESA)
    return quadro
