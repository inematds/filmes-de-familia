from set import *
DUR = 5.0


def monta():
    e = Escritorio(n=34); p = e.senta(caio()); e.tela.apaga(); e.relogio.hora(21.05)

    def quadro(t):
        n = t / 1.6; q = n % 1; e.papeis.fluxo(1 + int(n) + rampa(q, .15, .85), voa=1); m = V((mistura(-.80, .24, rampa(q, .15, .8)) if q < .8 else mistura(.24, -.80, rampa(q, .8, 1)), -.06, TAMPO + .11)); p.corpo_(frente=9, torce=mistura(-10, 12, (m.x + .8) / 1.04)); p.mao("d", m).mao("e", (-.04, -.02, TAMPO + .05)); p.olha(m if t < 3.6 else V((.40, 2, 2.0)).lerp(V((-1, 0, 1)), rampa(t, 4.3, 4.8))).pisca_em(t, 1.2, 3.6, triste=.9); camera(**CAMERA_MESA)
    return quadro
