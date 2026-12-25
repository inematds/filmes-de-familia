from set import *
DUR = 5.6


def monta():
    e = Escritorio(n=34); p = e.senta(caio()); e.tela.terminal([("> monte comigo os", "eu", .4, 13), ("  relatórios da loja", "eu", 1.8, 14)], tam=.064); e.relogio.hora(21.3); c = Cursor(6)

    def quadro(t):
        e.papeis.fluxo(6, voa=0); e.tela.escreve(t, t < 3.5); a = V((-.10, -.28, TAMPO)); c.lig(rampa(t, 3.4, 3.55)).pula(e.tela.ponto(-.10, .0, .07), a, limita((t - 3.5) / .75), .18); m = rampa(t, 3.6, 4.1); digita(p, t, 1 if t < 3.2 else 0)
        if m > 0: p.mao("d", V((-.16, -.01, TAMPO + .06)).lerp(V((-.60, .0, 1.08)), m)).mao("e", V((.04, -.01, TAMPO + .06)).lerp(V((.02, .02, 1.10)), m))
        p.corpo_(frente=mistura(8, -5, m)); p.olha(e.tela.ponto().lerp(a + V((0, 0, .12)), rampa(t, 3.6, 4.1))).pisca_em(t, 1.5, 4.8, espanto=m, sorri=.6 * m); camera(**CAMERA_PERTO)
    return quadro
