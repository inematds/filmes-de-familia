from set import *
DUR = 5.4


def monta():
    """O quadro da C01, às seis da tarde: a pilha acabou e ela se levanta."""
    e = Escritorio("tardinha", n=34, lampada_=7); p = lia(); e.tela.terminal([("> todo dia às 5h:", "eu"), ("  prepare os pedidos", "eu"), ("pronto por hoje.", "ok")], tam=.056); e.relogio.hora(18.0); C = [Cursor(4, 1, k) for k in range(3)]

    def quadro(t):
        e.papeis.fluxo(40, voa=0); vai_embora(p, t, .6); p.olha(V((.1, -.3, .95)) if t < 1.4 else V((-4, -1.2, 1.5))).pisca_em(t, .5, 2.4, sorri=1)
        for j, c in enumerate(C): c.lig(1).em((-.05 + .27 * j, -.28, TAMPO + .05 * abs(math.sin(3.4 * t + j * .8))))
        camera(**CAMERA_MESA)
    return quadro
