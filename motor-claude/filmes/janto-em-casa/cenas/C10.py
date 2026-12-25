from set import *
DUR = 5.6


def monta():
    e = Escritorio(n=12, lampada_=.01); acende(e.luz, 0); e.tela.terminal([("conta estranha.", "ela"), ("parei aqui.", "ela"), ("espero você.", "ela")], tam=.070, luz=5); e.relogio.hora(19.6); s = Sino((-.42, -.28, TAMPO)); c = Cursor(9); v = caixa((.23, .30, .008), feltro((.62, .03, .02), var=.08, relevo=.12), None, (.16, -.22, TAMPO + .008), .003); m = feltro((.95, .80, .70), relevo=0); [caixa((.14 - .04 * (k == 2), .011, .002), m, v, (-.01, .06 - .05 * k, .005), 0) for k in range(3)]

    def quadro(t):
        e.papeis.fluxo(12, voa=0); e.tela.escreve(9, False); a, b = V((.52, -.26, TAMPO)), V((-.20, -.30, TAMPO)); k = rampa(t, 1.9, 2.5)
        if t < .9: c.lig(1).pula(V((.80, -.27, TAMPO)), a, t / .7, .08)
        elif t < 2.6: c.lig(1).pula(a, b, (t - 1.9) / .7, .22)
        else: c.lig(1, t).em(b)
        s.toca((rampa(t, .9, 1.0) - rampa(t, 1.2, 1.4)) + (rampa(t, 1.4, 1.5) - rampa(t, 1.8, 2.3)), t); camera((.0, -2.05, 1.50), (.10, .0, .98), 38, abertura=4.5, foco=(.05, -.2, .85))
    return quadro
