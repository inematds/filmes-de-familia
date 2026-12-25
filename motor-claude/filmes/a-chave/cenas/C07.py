from set import *
DUR = 6.0


def monta():
    e = Escritorio(n=46, lampada_=11, parede=(.26, .19, .25)); p = e.senta(cida()); e.tela.terminal([("aprovado por você.", "ok"), ("jeito novo ligado.", "ok")], tam=.064, luz=5); e.relogio.hora(21.0); C = [Cursor(3.4, 1, k) for k in range(5)]; i = ideia(); k = carimbo()

    def quadro(t):
        i.location = (CARIMBA.x, CARIMBA.y, TAMPO + .010); mostra(e.teclado, False); b = 1 - rampa(t, .35, .58) + rampa(t, .80, 1.2); e.tela.escreve(9 if t > .7 else -20, False)
        if t < 1.3: p.mao("d", CARIMBA + V((0, 0, .135 + .22 * limita(b))), cotovelo=(.8, .3, -.5))
        else: p.mao("d", (CARIMBA + V((0, 0, .355))).lerp(V((-.62, .04, 1.02)), rampa(t, 1.3, 1.9)))
        k.location = p.ponto_mao("d") + V((0, 0, -.012)); p.mao("e", (.10, .02, TAMPO + .055) if t < 1.3 else V((.10, .02, TAMPO + .055)).lerp(V((.08, .06, 1.02)), rampa(t, 1.3, 1.9))); p.corpo_(frente=mistura(12, -3, rampa(t, 1.2, 1.9))); e.papeis.fluxo(max(0, t - 1.1) * 10.5, voa=8)
        for j, c in enumerate(C): c.lig(1).anda((-.86 + .38 * j, -.32, TAMPO), (-.46 + .38 * j, -.32, TAMPO), t, 1 if t < 1.0 else 3.2, .02 if t < 1.0 else .09)
        p.olha(CARIMBA if t < 1.1 else (mistura(-.9, 1.0, .5 - .5 * math.cos(1.6 * (t - 1))), -.4, 1.05)).pisca_em(t, 1.2, 3.9, espanto=.5 * (t > 1.2), sorri=1); camera(V((.05, -3.05, 1.62)).lerp(V((.05, -2.75, 1.55)), t / 6), (.04, .10, 1.05), 36, abertura=5, foco=(0, 0, 1.1))
    return quadro
