from set import *
DUR = 5.8


def monta():
    e = Escritorio("manha", dia=True, n=24, parede=(.26, .19, .25)); b = e.senta(teo()); a = cida(); a.em(-1.02, .74, 0, 24); e.tela.terminal([("> leia os pedidos", "eu", .5, 13), ("  desta pasta", "eu", 1.8, 13)], tam=.070, luz=3); e.relogio.hora(9.1); mostra(e.luz.parent, False); acende(e.luz, 0); c = Cursor(4); ch = chave(1.3)

    def quadro(t):
        e.papeis.fluxo(2, voa=0); e.tela.escreve(t, t < 3.3); q = V((.02, -.28, TAMPO)); c.lig(rampa(t, 3.2, 3.35)).pula(e.tela.ponto(-.10, .02, .07), q, limita((t - 3.3) / .75), .18); m = rampa(t, 3.4, 3.9); digita(b, t, 1 if t < 3 else 0)
        if m > 0: b.mao("d", V((-.16, -.01, TAMPO + .06)).lerp(V((-.60, .0, 1.06)), m)).mao("e", V((.04, -.01, TAMPO + .06)).lerp(V((-.02, .02, 1.08)), m))
        b.corpo_(frente=mistura(8, -4, m)); b.olha(e.tela.ponto().lerp(q + V((0, 0, .1)), m)).pisca_em(t, 1.4, 4.6, espanto=m, sorri=m); a.corpo_(frente=4); a.mao("e", (-.80, .36, 1.12), cotovelo=(.6, .3, -.7)).mao("d", None); ch.location = a.ponto_mao("e") + V((0, -.05, 0)); a.olha(e.tela.ponto().lerp(V((-.36, .3, 1.25)), rampa(t, 4.0, 4.6))).pisca_em(t, 2.2, 4.1, sorri=1); camera((-.10, -2.65, 1.60), (-.14, .20, 1.16), 37, abertura=4.5, foco=(-.3, .3, 1.2))
    return quadro
