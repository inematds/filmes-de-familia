from set import *
DUR = 4.6


def monta():
    e = Escritorio(n=30); p = e.senta(osvaldo()); e.tela.terminal([("> junte as notas", "eu"), ("  por mês", "eu"), ("posso abrir a pasta?", "ela"), ("> sim", "eu")], tam=.060); e.relogio.hora(21.5); c = Cursor(6)

    def quadro(t):
        e.papeis.fluxo(5, voa=0); e.tela.escreve(9, t < .8); a = V((-.18, -.28, TAMPO)); k = limita((t - .8) / .8); c.lig(rampa(t, .65, .85)).pula(e.tela.ponto(-.15, -.05, .07), a, k, .20)
        if k >= 1: c.em(a + V((0, 0, .07 * abs(math.sin(5 * (t - 1.6))) * (1 - rampa(t, 2.6, 3.6)))))
        m = rampa(t, .9, 1.4); p.corpo_(frente=mistura(8, -6, m) + 12 * rampa(t, 2.6, 3.6)); p.mao("d", V((-.20, -.02, TAMPO + .06)).lerp(V((-.62, -.02, 1.12)), m)).mao("e", V((.04, -.02, TAMPO + .06)).lerp(V((.08, .0, 1.14)), m)); p.olha(c.raiz.location + V((0, 0, .1))).pisca_em(t, 2.2, 3.7, espanto=m, sorri=rampa(t, 2.6, 3.4)); camera(**CAMERA_PERTO)
    return quadro
