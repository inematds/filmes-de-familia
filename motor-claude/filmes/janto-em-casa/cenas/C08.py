from set import *
DUR = 5.6


def monta():
    e = Escritorio("tardinha", n=34); p = caio(); e.tela.terminal([("> todo dia às 18h:", "eu"), ("  feche os relatórios", "eu"), ("rodando...", "ok")], tam=.060, luz=4); e.relogio.hora(18.0); s = Sino((-.60, -.28, TAMPO)); c = Cursor(7)

    def quadro(t):
        e.papeis.fluxo(4 + 2.6 * t, voa=2.2); e.tela.escreve(9, False); vai_embora(p, t, .9, -1.85); acende(e.luz, 11 * (t < .75))
        if t < 1.1: p.mao("d", V((-.60, .10, 1.0)).lerp(V((-.70, .30, 1.12)), rampa(t, .1, .6) - rampa(t, .8, 1.1)))
        p.olha(V((-.7, .3, 1.15)) if t < .9 else V((.2, -.3, .95)) if t < 1.9 else V((-4, -1.4, 1.5))).pisca_em(t, 1.0, 2.8, sorri=1); c.lig(1).anda((-.30, -.27, TAMPO), (.70, -.27, TAMPO), t, 1.8); camera(**CAMERA_MESA)
    return quadro
