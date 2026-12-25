from set import *
DUR = 5.8


def solta(p, lado, ponto, k):
    """A mão vai do ponto do mundo (k=0) até o braço solto (k=1), sem salto."""
    x = -1 if lado == "d" else 1; ossos(); a = p.tronco.matrix_world.inverted() @ V(ponto)
    b = V((x * (p.ombro[0] + .07), -.03, p.ombro[1] - .50)); p.mao(lado, ("t", *a.lerp(b, k)), cotovelo=(.5, .3, -.9))


def monta():
    """Teca solta a mão do pai, atravessa o meio da rua até a mãe e olha para trás."""
    ceu("tardinha"); L = rua(70, 60); H = L.H
    lz = luzes("dourado", (0, .8, 1.1)); lz.sol.data.energy = 1.5; lz.frente.data.energy = 105
    painel((-2.5, 2.6, 2.3), (-1.75, .9, 1.3), 60, 1.0, (1, .64, .28))        # o amarelo da oficina nas costas do pai
    painel((2.6, 2.6, 2.3), (1.75, .9, 1.3), 50, 1.0, (.94, .97, 1))          # o branco da casa nas costas da mãe

    pai, mae, teca = alemao38(), mae35(), teca4()
    pai.em(-1.75, .90, H(-1.75, .90), 25); mae.em(1.75, .90, H(1.75, .90), -25)
    INI, FIM = V((-.66, .80, 0)), V((.76, .74, 0))                            # Teca: ao lado do pai, ao lado da mãe
    PAI_MAO, TECA_PAI = (-1.20, .82, 1.02), (-1.06, .77, .91)                 # os punhos quando ela está de mão dada com o pai
    MAE_MAO, TECA_MAE = (1.27, .80, .93), (1.17, .75, .84)                    # e com a mãe

    def quadro(t):
        # Teca: solta, anda, para e olha para trás
        q = INI.lerp(FIM, rampa(t, .7, 3.4)); d = (q - INI).length
        vai, chega, volta = rampa(t, .5, 1.1), rampa(t, 3.0, 3.7), rampa(t, 3.6, 4.7)
        corpo = mistura(mistura(20, 78, vai), 12, rampa(t, 3.1, 3.8))
        teca.em(q.x, q.y, H(q.x, q.y), corpo).passo(d / .8, rampa(t, .7, 1.0) * (1 - rampa(t, 3.0, 3.4)))
        solta(teca, "d", TECA_PAI, rampa(t, .5, 1.1)); solta(teca, "e", TECA_MAE, 1 - chega)
        rumo = mistura(mistura(5, 85, rampa(t, .2, .9)), -58, volta)          # para onde o rosto aponta, em graus do mundo
        cima = mistura(mistura(2, 22, rampa(t, .2, .9)), 14, volta)
        teca.olha(lado=rumo - corpo, cima=cima).pisca_em(t, 1.9, 5.2, triste=.3 + .7 * volta)

        # o pai: a mão fica um instante no ar e desce devagar
        rosto_teca = (q.x, q.y, .92)
        solta(pai, "e", PAI_MAO, rampa(t, 1.1, 2.6)); pai.mao("d", None)
        s = rampa(t, .8, 2.4); pai.olha(rosto_teca, k=.75).pisca_em(t, 1.4, 4.4, triste=.3 + .7 * s, sorri=.6 * (1 - s))

        # a mãe: espera com a mão estendida
        mae.mao("d", MAE_MAO, cotovelo=(.5, .3, -.9)).mao("e", None)
        mae.olha(rosto_teca, k=.75).pisca_em(t, 2.3, 4.9, triste=.2, sorri=.8)

        camera((0, -6.0 + .03 * t, 1.55), (0, 1.0, 1.42), 35)
    return quadro
