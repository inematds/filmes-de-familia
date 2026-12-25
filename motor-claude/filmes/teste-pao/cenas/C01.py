from set import *
DUR = 4.6


def monta():
    """De madrugada, a avó puxa o tabuleiro de pães do forno; a menina olha, o menino dorme encostado nela."""
    ceu("noite", estrelas=1, luz=.40); K = Cozinha(forno=1, enche=62, contra=26)
    K.forno.luz.location = (-.55, -.85, 1.0)                       # sai do caminho do tabuleiro e pega o rosto da avó e os pães
    g = math.radians(K.forno.graus); lado = V((math.cos(g), math.sin(g), 0))      # atravessado na boca do forno; positivo = para o fundo da cozinha
    a, n, o = avo(1), neta(1, sentada=True), neto(1)
    T = tabuleiro(6); T.rotation_euler = (0, 0, g); mp = feltro(CRU, var=.12)
    for x in (-.12, .12): bola(.055, mp, T, (x, -.185, .022), (1.0, .55, .42), sub=3, amassa=.10, semente=int(x * 100) + 20)      # os panos de pegar no quente

    def quadro(t):
        k = rampa(t, .5, 2.6); s = rampa(t, 1.5, 3.1)              # k: puxa para fora; s: ergue e endireita as costas
        resp = math.sin(t * 1.9)

        # o tabuleiro sai reto pela boca do forno e só depois sobe
        d, z = mistura(-.06, .32, k), mistura(.64, .90, s); T.location = K.forno.ponto(d, z)

        # a avó recua junto com ele
        p = K.forno.ponto(mistura(.46, .72, k), 0) + lado * mistura(.30, .22, k)
        a.em(p.x, p.y, 0, -65).passo(-k, .5 * math.sin(math.pi * k)); a.corpo_(frente=32 - 10 * k - 12 * s + .5 * resp)
        pega = K.forno.ponto(d + .195, z + .04)
        a.mao("e", pega - lado * .12, cotovelo=(.7, .2, -.6)); a.mao("d", pega + lado * .12, cotovelo=(.7, .2, -.6))
        a.olha(T.location + V((.10, -.35, .12)), k=.7).pisca_em(t, .4, 3.6, sorri=.7 * s)

        # a menina, acordada, acompanha a avó e segura o irmão
        senta_no_banco(n, LUGAR_MENINA, -10); n.corpo_(frente=3 + .5 * resp)
        n.mao("e", (.575, .60, .86), cotovelo=(.3, 1.0, -.2)); n.mao("d", (-.03, .36, .815), cotovelo=(.6, .3, -.7))
        n.olha(lado=mistura(-52, -45, k), cima=mistura(0, 5, s)).pisca_em(t, 1.3, 3.9, sorri=.5 * s)

        # o menino dorme no ombro dela
        r = math.sin(t * 1.6 + .6); senta_no_banco(o, (.48, .60)); o.corpo_(frente=4 + .8 * r, lado=-15)
        o.mao("d", ("t", -.08, -.26, .17), cotovelo=(.6, .3, -.6)); o.mao("e", ("t", .08, -.28, .17), cotovelo=(.6, .3, -.6))
        o.olha(lado=-6, cima=-9 - .8 * r, tomba=-14).rosto(pisca=1)

        K.vive(t, forno=.78)
        c = t / DUR; camera((-.12, -3.35 + .22 * c, 1.32 - .02 * c), (-.30, .5, 1.0), 38, foco=(-.45, .72, 1.05), abertura=4.0)
    return quadro
