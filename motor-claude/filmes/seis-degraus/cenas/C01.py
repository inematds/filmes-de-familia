from set import *
DUR = 4.6


def monta():
    """Lia sozinha com a pilha. A C11 usa o mesmo quadro."""
    e = Escritorio(n=34); p = e.senta(lia()); e.tela.apaga(); e.relogio.hora(22.05)

    def quadro(t):
        k = 1 + rampa(t, .7, 2.6); e.papeis.fluxo(k, voa=1); f = V((mistura(-.62, .20, rampa(t, .7, 2.6)), -.10, TAMPO + .10)); p.corpo_(frente=9, torce=mistura(-10, 12, rampa(t, .8, 2.6)))
        p.mao("d", f if t < 3 else (-.30, -.06, TAMPO + .06)).mao("e", (-.05, -.02, TAMPO + .05)); p.olha(f if t < 3 else (-1.0, .0, 1.05)).pisca_em(t, 1.6, 3.9, triste=.8); camera(**CAMERA_MESA)
    return quadro
