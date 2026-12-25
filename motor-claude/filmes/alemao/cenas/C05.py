from set import *
DUR = 4.4


def monta():
    """O celular acende na bancada; as duas mãos de graxa o levantam pelas bordas. A câmera fica no lugar dos olhos dele, sem rosto."""
    ceu("manha"); oficina(); topo = OFICINA["topo"]; P0 = V((-1.30, 2.60, topo + .006))
    L = luz_oficina("dia", tuple(P0)); L.portao.data.energy = 240; L.frente.data.energy = 80      # menos luz de dia, para o azul aparecer
    cel = Celular(1.6)
    pn = pano("chao"); pn.location = (-.93, 2.76, topo); pn.scale = (.85,) * 3
    ch = chave(.9); ch.location = (-1.58, 2.80, topo + .009); ch.rotation_euler = (math.pi / 2, 0, math.radians(24))
    metal = liso((.40, .41, .42), .35, .9)
    for x, y, r in ((-1.44, 2.90, .017), (-1.38, 2.94, .013)): aro(r, .006, metal, None, (x, y, topo + .006), lados=20)

    # só os antebraços e as mãos aparecem: o resto do corpo taparia a lente
    p = alemao38(); p.em(P0.x, 2.10, 0, 180); mostra(p.raiz, False)
    for a, b, m, x in p.bracos.values(): mostra(b); mostra(m)

    def poe_mao(d, lado, centro, giro, longe):
        """lado: +1 = direita do quadro. A mão fica presa ao celular: gira e sobe junto com ele."""
        R = Matrix.Rotation(giro, 3, "X"); pulso = centro + R @ V((lado * .13, -.11, .059)) + V((lado * .12, -.36, .06)) * longe
        p.mao(d, tuple(pulso), cotovelo=(.4, .8, -1.0)); ossos(); m = p.bracos[d][2]
        dedo = V((-lado * .26, 1, -.32)).normalized(); r = math.radians(-15)                       # dedos para a frente, polegar para dentro
        polegar = V((-lado * math.cos(r), 0, math.sin(r))); polegar = (polegar - dedo * polegar.dot(dedo)).normalized()
        ex, ez = polegar * lado, -dedo; ey = ez.cross(ex); M = R @ Matrix((ex, ey, ez)).transposed()
        m.rotation_mode = "QUATERNION"; m.rotation_quaternion = p.tronco.matrix_world.to_quaternion().inverted() @ M.to_quaternion()

    def quadro(t):
        acende = rampa(t, .30, .55); chega = rampa(t, .70, 1.90); sobe = rampa(t, 2.15, 3.65)
        toca = acende * (1 - rampa(t, 1.5, 1.8)); treme_x = .0012 * treme(t, 4, passo=12) * toca       # vibra até as mãos chegarem
        centro = P0 + V((treme_x, -.05 * sobe, .14 * sobe)); giro = math.radians(20) * sobe
        cel.em(centro, (giro, 0, 0)).lig(acende * (.90 + .10 * math.cos(t * 5)))
        p.em(P0.x, 2.10, 0, 180); p.corpo_(frente=10)
        poe_mao("d", 1, centro, giro, 1 - chega); poe_mao("e", -1, centro, giro, 1 - chega)
        k = t / DUR; camera((-1.25, 1.95 + .02 * k, 1.62 - .02 * k), (-1.22, 2.62, .94 + .02 * k), 40, foco=tuple(centro), abertura=4)
    return quadro
