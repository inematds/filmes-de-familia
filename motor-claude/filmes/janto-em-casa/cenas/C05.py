from set import *
DUR = 4.8


def monta():
    e = Escritorio(n=34); p = e.senta(caio()); e.tela.terminal([("> monte comigo os", "eu"), ("  relatórios da loja", "eu"), ("vamos juntos.", "ela")], tam=.060); e.relogio.hora(21.4); c = Cursor(6)

    def quadro(t):
        e.papeis.fluxo(7 + t * 2.6, voa=2.2); e.tela.escreve(9, False); c.lig(1).anda(PALCO, V((.60, -.27, TAMPO)), t, 2.2); m = .5 + .5 * math.sin(t * 4.4); p.corpo_(frente=8); p.mao("d", (-.66 + .32 * m, -.06, TAMPO + .09 + .06 * m)).mao("e", (-.02, -.04, TAMPO + .06)); p.olha(c.raiz.location + V((0, 0, .1))).pisca_em(t, 1.6, 3.7, sorri=1); camera(**CAMERA_MESA)
    return quadro
