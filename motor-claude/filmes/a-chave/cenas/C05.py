from set import *
DUR = 4.8


def monta():
    e = Escritorio(n=0, lampada_=10, parede=(.26, .19, .25), tela=False, bandeja_=False); mostra(e.teclado, False); k = Cofre((.18, -.12, TAMPO), -10, 1.25); c = Cursor(7); painel((.3, -1.6, 1.6), (.15, -.1, .9), 9, .8, (1, .9, .75))

    def quadro(t):
        a, m, b = V((-.85, -.30, TAMPO)), V((-.24, -.36, TAMPO)), V((-.40, -.36, TAMPO)); u = limita((t - .2) / 1.6)
        if u < 1: c.lig(1).em(a.lerp(m, u) + V((0, 0, .07 * abs(math.sin(3 * math.pi * u)))), 8 * math.sin(3 * math.pi * u))
        else: q = rampa(t, 2.2, 2.8); c.lig(1, t if t > 2.8 else None).em(m.lerp(b, q) + V((0, 0, .05 * math.sin(math.pi * q))), -12 * math.sin(math.pi * q))
        camera(V((-.12, -1.75, 1.22)).lerp(V((-.08, -1.60, 1.18)), t / 4.8), (-.05, -.10, .93), 40, abertura=4, foco=(0, -.3, .9))
    return quadro
