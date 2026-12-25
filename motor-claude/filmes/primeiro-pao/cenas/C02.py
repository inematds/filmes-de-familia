from set import *
DUR = 4.4


def monta():
    """O cheiro do pão acorda a menina: ela abre os olhos, levanta a cabeça e se vira para a porta. O irmão segue dormindo."""
    ceu("noite", luz=.35); Q = Quarto(); a, o = neta(1), neto(1)

    def quadro(t):
        Q.vive(t)
        # o menino dorme o tempo todo, de rosto para a câmera; só respira
        deita(o, CAMA_MENINO, .02 + .02 * math.sin(t * 1.9)); o.mao("d", None).mao("e", None); o.olha(lado=-45, cima=1.0 * math.sin(t * 1.9)).rosto(pisca=1)
        # a menina: primeiro os olhos, depois a cabeça, por fim a porta
        abre = rampa(t, .30, .75); k = rampa(t, .70, 2.20); vira = rampa(t, .85, 2.40)
        cheira = rampa(t, 2.60, 2.95) - rampa(t, 3.25, 3.75)
        deita(a, CAMA_MENINA, k); Q.coberta.ergue(k); a.mao("d", None).mao("e", None)
        a.olha(lado=mistura(-45, -12, vira), cima=mistura(0, -50, vira) + 4 * cheira)          # -12: olha a porta sem esconder o rosto da câmera
        pisca = max([1 - abre] + [1 - abs(t - i) / .14 for i in (1.55, 3.95) if abs(t - i) < .14])
        a.rosto(pisca=pisca, espanto=.4 * vira, sorri=.6 * rampa(t, 2.60, 3.30))
        # câmera quase parada: uma aproximação mínima, sem volta
        z = t / DUR; x, y, h = QUADRO_QUARTO["pos"]
        camera(**{**QUADRO_QUARTO, "pos": (x - .03 * z, y + .12 * z, h - .02 * z), "foco": (-.55, -.05, mistura(.62, .88, k))})
    return quadro
