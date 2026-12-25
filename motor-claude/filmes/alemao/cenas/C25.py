from set import *
DUR = 6.4


def pousa(p, lado, ponta, palma, k=1.0):
    """Deita a mão numa superfície. Chame DEPOIS de mao(). ponta = para onde vão os dedos; palma = para onde a palma aperta (direções do mundo)."""
    ossos(); m = p.bracos[lado][2]; q = p.tronco.matrix_world.to_quaternion().inverted()
    z = -(q @ V(ponta)).normalized(); y = q @ V(palma); y = (y - z * y.dot(z)).normalized(); x = y.cross(z)
    m.rotation_quaternion = m.rotation_quaternion.slerp(Matrix((x, y, z)).transposed().to_quaternion(), k)


def monta():
    """O abraço. Mesmo quadro da C15: a Teca à esquerda, o pai ajoelhado à direita, agora sem espaço entre os dois."""
    ceu("tardinha"); L = portao(62); H = L.H; luzes("dourado", (0, 0, 1.0))
    painel((-3.0, -2.2, 1.5), (0, 0, .95), 55, 1.8, (1, .60, .26))                       # o dourado a mais, nas costas do vestido
    a, f = alemao38(), teca8(sujas=True); po = Flocos((0, .5, 1.3), 45, 1.5, (1, .70, .34), 1.1, .0045, (.05, 0, .02))
    pn = pano("ombro", f.tronco); pn.location = (-.115, 0, .655); pn.scale = (.9, 1.7, 1.1)       # o mesmo pano da C24
    A, F0, F1 = V((.195, .046, 0)), V((-.95, -.10, 0)), V((-.195, -.046, 0)); corre = (F1 - F0).length

    # as marcas ficam na altura e na direção em que cada mão pousa: dedos para o meio das costas, polegar para cima
    for m, dz, g, s in zip(f.marcas, (.04, -.03), (-82, 82), (1, -1)):
        m.location.z += dz; m.children[0].rotation_euler = (0, math.radians(g), 0); m.children[0].scale = (s, 1, 1)

    def quadro(t):
        vem = rampa(t, .25, 1.40); vira = rampa(t, .85, 1.75); fecha = rampa(t, 1.15, 1.95); pesc = rampa(t, .95, 1.65); sobe = rampa(t, 3.1, 4.3); solta = rampa(t, 2.9, 3.6)
        ar = math.sin(t * 1.7) * fecha

        # os dois corpos primeiro: as mãos de um dependem do outro
        a.em(A.x, A.y, H(A.x, A.y) + .03, mistura(-80, -40, vira)).ajoelha(); a.pose_pernas((8, 98), (8, 98)); a.corpo_(frente=mistura(1, 6, fecha) + .5 * ar)
        q = F0.lerp(F1, vem); f.em(q.x, q.y, H(q.x, q.y), mistura(92, 140, vira)).passo(.10 + vem * corre * 1.5, 1 - rampa(t, 1.0, 1.4))
        f.corpo_(frente=9 * math.sin(math.pi * vem) + 2 * pesc + .4 * ar)
        ossos(); TA, TF = a.tronco.matrix_world.copy(), f.tronco.matrix_world.copy(); RA, RF = TA.to_3x3(), TF.to_3x3()

        # ela se joga no pescoço dele: um braço de cada lado, os dedos fechando na nuca
        f.mao("d", (TF @ V((-.17, -.48, .60))).lerp(TA @ V((.145, -.01, .715)), pesc), cotovelo=(1, 0, .6))
        pousa(f, "d", RA @ V((-.70, .70, .08)), RA @ V((-.70, -.70, 0)), pesc)
        f.mao("e", (TF @ V((.17, -.48, .60))).lerp(TA @ V((-.145, -.01, .715)), pesc), cotovelo=(1, 0, .6))
        pousa(f, "e", RA @ V((.70, .70, .08)), RA @ V((.70, -.70, 0)), pesc)

        # ele fecha os braços com as palmas no vestido; depois as mãos sobem para o cabelo, sempre encostadas, e as marcas ficam à vista
        px, py = mistura(.175, .202, sobe), mistura(.125, .175, solta)
        d = TF @ V((px, py, mistura(.24, .44, sobe))); e = TF @ V((-px, py, mistura(.12, .36, sobe)))
        a.mao("d", (TA @ V((-.52, -.46, .38))).lerp(d, fecha), cotovelo=(1, 0, -.2))
        pousa(a, "d", RF @ V((-.96, .24, .08)), RF @ V((-.24, -.96, 0)), fecha)
        a.mao("e", (TA @ V((.42, -.46, .36))).lerp(e, fecha), cotovelo=(1, .2, .05))
        pousa(a, "e", RF @ V((.96, .24, .08)), RF @ V((.24, -.96, 0)), fecha)
        for m in f.marcas: mostra(m, t > 1.95)

        # os rostos: o dele fica virado para a câmera, ao lado do cabelo dela
        a.olha(lado=0, cima=mistura(-2, -5, fecha), tomba=-6 * fecha); f.olha(lado=0, cima=2 * (1 - pesc), tomba=-6 * pesc)
        a.rosto(pisca=rampa(t, 1.75, 2.25), triste=mistura(.8, .55, fecha), sorri=fecha, espanto=.5 * rampa(t, .3, .7) * (1 - fecha))
        f.rosto(pisca=rampa(t, 1.3, 1.7), triste=.7, sorri=pesc)

        po.anda(t); k = suave(t / DUR)
        camera(**{**QUADRO_ABRACO, "pos": (0, -4.20 + .60 * k, 1.12), "alvo": (0, 0, .92 + .04 * k), "foco": (0, -.08, 1.1)})
    return quadro
