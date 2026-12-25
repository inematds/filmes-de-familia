from set import *
DUR = 5.4


def monta():
    """O Alemão esfrega as mãos no pano, abre as duas, vê que continuam pretas e baixa a cabeça."""
    ceu("manha", luz=.7); P = portao(38); x, y, g = -1.75, 0.0, -38
    L = luzes("tarde", (x, y, 1.3)); L.sol.data.energy = 1.5; L.sol.data.color = (.80, .88, 1); L.frente.data.color = (.66, .79, 1); L.contra.data.color = (.72, .84, 1)      # a mesma tarde, mais fria
    painel((-2.9, -1.7, 1.5), (-2.05, -.3, 1.1), 16, .8, (.78, .88, 1))                      # um fio de luz nas mãos
    p = alemao38(); p.em(x, y, P.H(x, y), g)
    pende, bolo = pano("mao"), pano("dobrado")                                               # a ponta que pende e o miolo amassado entre as mãos

    def quadro(t):
        abre = rampa(t, 2.4, 3.2); cai = rampa(t, 3.9, 4.8); s = math.sin(2 * math.pi * 1.3 * t) * (1 - rampa(t, 2.0, 2.5)); ar = .004 * math.sin(t * 2.2)
        p.em(x, y, P.H(x, y), g); p.corpo_(frente=5 + 6 * cai, torce=1.5 * s)

        # esfregando: a direita por cima, a esquerda por baixo, o pano no meio; depois as duas se abrem
        d = V((-.07, -.32 - .035 * s, .265)).lerp(V((-.15, -.37, .30 - .06 * cai + ar)), abre)
        e = V((.07, -.32 + .035 * s, .165)).lerp(V((.15, -.36, .28 - .06 * cai + ar)), abre)
        p.mao("d", ("t", *d)).mao("e", ("t", *e))

        p.pescoco.rotation_euler = (math.radians(8 * cai), 0, 0)
        p.olha(lado=mistura(0, -7, abre) * (1 - cai) + 5 * math.sin(math.pi * rampa(t, 3.1, 3.9)), cima=-17 - 4 * abre - 9 * cai)
        fecha = max([.45 * cai] + [1 - abs(t - i) / .14 for i in (1.3, 3.5) if abs(t - i) < .14])
        p.rosto(pisca=fecha, triste=.5 + .5 * abre)

        # o pano fica na mão esquerda e pende dela, sem tapar as palmas
        md, me = p.ponto_mao("d"), p.ponto_mao("e"); meio = (md + me) / 2
        pende.location = meio.lerp(me + V((0, 0, -.02)), abre); pende.rotation_euler = (math.radians(5 * s), math.radians(4 * s), math.radians(g))
        bolo.location = meio.lerp(me + V((0, 0, -.045)), abre); bolo.rotation_euler = (0, math.radians(5 * s), math.radians(g + 10 * s)); bolo.scale = (mistura(1, .5, abre), mistura(1.15, .55, abre), mistura(1, .8, abre))

        camera((-1.92, -3.60 + .025 * t, 1.36), (-1.88, 0, 1.38), 50, abertura=3.2, foco=(-1.90, -.22, 1.45))
    return quadro
