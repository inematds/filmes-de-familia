from set import *
DUR = 5.4


def monta():
    e = Escritorio("tardinha", n=0, tela=False, bandeja_=False, lampada_=.01); acende(e.luz, 0); mostra(e.teclado, False); mostra(e.luz.parent, False); p = osvaldo(); p.em(-.27, .56, 0, 0); p.senta(.50); e.relogio.hora(16.2); x = xicara((0, 0, 0), (.12, .30, .36)); L = []; C = []
    for j, (px, py, a, u, r) in enumerate(((-1.00, .18, 24, "> junte as notas", "por mês: pronto"), (.43, .26, -8, "> some os recibos", "tudo bate"), (1.06, .10, -26, "> veja o que falta", "faltam 2 notas"))): q = Tela((px, py, TAMPO), a, .84); q.terminal([(u, "eu"), (r, "ok", .9 + .9 * j, 20)], tam=.062, luz=3); L.append(q); C.append(Cursor(4, 1, j))

    def quadro(t):
        for q in L: q.escreve(t, False)
        for j, c in enumerate(C): c.lig(1).em(((-.86, .34, .90)[j], -.27, TAMPO + .06 * abs(math.sin(3.2 * t + j))))
        b = rampa(t, 2.6, 3.3) - rampa(t, 4.2, 4.8); p.corpo_(frente=3); p.mao("d", V((-.45, .0, TAMPO + .07)).lerp(V((-.34, .24, 1.29)), b), cotovelo=(1, 0, -.4)).mao("e", (-.06, .0, TAMPO + .055)); x.location = p.ponto_mao("d") + V((.05, -.03, -.05)); p.olha((mistura(-1.2, 1.4, rampa(t, .6, 2.2)), -.4, 1.1) if b < .1 else (-.2, -3, 1.2)).pisca_em(t, 1.1, 3.4, sorri=1); camera((0, -2.95, 1.55), (0, .10, 1.10), 36, abertura=5, foco=(0, .2, 1.2))
    return quadro
