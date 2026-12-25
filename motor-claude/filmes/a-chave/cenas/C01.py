from set import *
DUR = 5.0


def monta():
    e = Escritorio(n=40, lampada_=9, parede=(.26, .19, .25)); p = e.senta(cida()); e.tela.terminal([("> todo dia, às 20h:", "eu"), ("  prepare os pedidos", "eu"), ("rodando...", "ok")], tam=.060, luz=4); e.relogio.hora(20.2); C = [Cursor(4, 1, k) for k in range(3)]; x = xicara((0, 0, 0), (.36, .30, .20))

    def quadro(t):
        e.papeis.fluxo(4 + 3.4 * t, voa=3); e.tela.escreve(9, False); [c.lig(1).anda((-.55 + .42 * j, -.30, TAMPO), (-.05 + .42 * j, -.30, TAMPO), t, 2.0) for j, c in enumerate(C)]; b = rampa(t, 1.6, 2.4) - rampa(t, 3.4, 4.1); p.corpo_(frente=2); p.mao("d", V((-.46, .04, 1.02)).lerp(V((-.42, .20, 1.18)), b), cotovelo=(1, 0, -.4)).mao("e", (-.10, .02, TAMPO + .055)); x.location = p.ponto_mao("d") + V((.05, -.03, -.05)); p.olha((.3, -.35, .85)).pisca_em(t, 1.2, 3.2, sorri=1); camera(**CAMERA_MESA)
    return quadro
