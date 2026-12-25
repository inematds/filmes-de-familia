from set import *
DUR = 1


def monta():
    """A capa: Cida com a chave; a parede à direita recebe o título."""
    e = Escritorio(n=0, lampada_=14, parede=(.26, .19, .25), tela=False, bandeja_=False, relogio=False); mostra(e.teclado, False); p = e.senta(cida()); Cofre((.42, -.16, TAMPO), -10, 1.15); c = Cursor(7, 1.2); ch = chave(2.0); painel((-.1, -1.3, 1.6), (-.3, .1, 1.2), 9, .6, (1, .92, .80))

    def quadro(t): p.corpo_(frente=5); p.mao("d", (-.60, -.10, 1.20), cotovelo=(.9, .2, -.6)).mao("e", (.24, .04, TAMPO + .28)); ch.location = p.ponto_mao("d") + V((-.01, -.06, .02)); p.olha((.0, -3, 1.4)).rosto(sorri=1); c.lig(1).em((-.02, -.34, TAMPO)); camera((.14, -2.15, 1.42), (.16, .05, 1.14), 40, abertura=5, foco=(-.4, .1, 1.2))
    return quadro
