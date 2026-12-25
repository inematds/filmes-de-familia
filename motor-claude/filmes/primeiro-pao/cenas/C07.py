from set import *
DUR = 4.4


def monta():
    """O rosto da menina na fresta: olha, baixa os olhos e recua para o escuro."""
    ceu("noite", luz=.25); F = FrestaMenina(); n = neta(1); x0, y0, g = MENINA_FRESTA
    batente = V((-.375, .12, .96))                                             # a mão pousa na beira do vão, abaixo do queixo

    def quadro(t):
        b = rampa(t, .7, 1.6); r = rampa(t, 1.7, 3.6); solta = rampa(t, 1.5, 2.3)      # baixa os olhos; recua; larga o batente
        x, y = x0 + .04 * r, y0 + .52 * r
        n.em(x, y, 0, g).passo(-r, .45 * math.sin(math.pi * r))
        n.corpo_(frente=4 * (1 - r) + 2 * b + .5 * math.sin(t * 2.2))
        n.mao("d", batente.lerp(V((x - .19, y - .03, .60)), solta), cotovelo=(.5, .3, -1.0)).mao("e", None)
        n.olha(lado=mistura(-9, -4, b), cima=mistura(2, -20, b), tomba=2 * b)
        pisca = max(0, 1 - abs(t - .45) / .14, 1 - abs(t - 2.7) / .16)
        n.rosto(pisca=max(pisca, .60 * b), triste=.45 + .55 * b)
        F.vive(t, 1 - .40 * r)
        camera(**{**QUADRO_MENINA, "foco": (x, y - .12, 1.20)})
    return quadro
