from set import *
DUR = 4.8


def monta():
    e = Escritorio(n=0, lampada_=14, parede=(.26, .19, .25), tela=False, bandeja_=False); mostra(e.teclado, False); p = e.senta(cida()); k = Cofre((.20, -.20, TAMPO), -8, 1.0); c = Cursor(5); ch = chave(1.55); painel((-.1, -1.3, 1.6), (-.3, .1, 1.2), 7, .6, (1, .92, .80))

    def quadro(t):
        r = rampa(t, .4, 1.5); p.corpo_(frente=7); m = V((-.40, -.04, TAMPO + .10)).lerp(V((-.52, -.10, 1.20)), r); p.mao("d", m, cotovelo=(.9, .2, -.6)).mao("e", (.10, -.02, TAMPO + .24)); ch.location = p.ponto_mao("d") + V((-.01, -.055, .02)); ch.rotation_euler = (0, math.radians(9 * math.sin(2.4 * t)), math.radians(20 * math.sin(1.6 * t))); p.olha(ch.location if t < 3.0 else c.raiz.location + V((0, 0, .1))).pisca_em(t, 1.8, 3.0, sorri=1); c.lig(1, t).em((-.16, -.38, TAMPO)); camera((-.08, -2.25, 1.42), (-.12, .05, 1.03), 42, abertura=4, foco=(-.45, -.05, 1.2))
    return quadro
