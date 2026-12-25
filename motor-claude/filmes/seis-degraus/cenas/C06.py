from set import *
DUR = 5.6


def monta():
    e = Escritorio(n=34); p = e.senta(lia()); e.tela.terminal([("> leia os pedidos", "eu"), ("  desta pasta", "eu"), ("34 pedidos. vamos?", "ela")], tam=.058); e.relogio.hora(20.9); c = Cursor()

    def quadro(t):
        s = e.tela.ponto(-.12, 0, .06); k = limita((t - .4) / .75); esp = rampa(t, .5, .9) - rampa(t, 1.8, 2.3); b = V((.52, -.26, TAMPO)); e.tela.escreve(9, t < .4)
        if t < 1.25: c.lig(rampa(t, .3, .45)).pula(s, PALCO, k)
        else: c.lig(1).anda(PALCO, PALCO.lerp(b, rampa(t, 1.9, 2.6)), t - 1.25, 2.2)
        e.papeis.fluxo(5 + max(0, t - 2.0) * 2.4, voa=2.2); p.corpo_(frente=mistura(8, -7, esp)); m = .5 + .5 * math.sin((t - 2) * 5); solta = rampa(t, 2.1, 2.6)
        p.mao("d", V((-.22, -.02, 1.0)).lerp(V((-.62 + .30 * m, -.06, TAMPO + .10 + .06 * m)), solta)).mao("e", V((.02, -.02, 1.02)).lerp(V((-.02, -.04, TAMPO + .06)), solta)); p.olha(c.raiz.location + V((0, 0, .1))).pisca_em(t, 2.2, 4.4, espanto=esp, sorri=solta); camera(**CAMERA_MESA)
    return quadro
