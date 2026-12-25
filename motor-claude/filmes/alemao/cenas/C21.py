from set import *
DUR = 6.2


def monta():
    """A senhora abraça o Alemão; ele cede, pousa a mão, e a marca preta fica no casaquinho azul."""
    ceu("manha"); L = oficina(); luz_oficina("manha", (-1.0, .4, 1.3)); H = L.H
    p, q = alemao38(), senhora(); marca = marca_mao(q, -8, .48, 125, 1.4)
    px, py, g = -.90, .60, -35; a = math.radians(g)
    frente, lado = V((math.sin(a), -math.cos(a), 0)), V((math.cos(a), math.sin(a), 0))      # para onde ele olha; a esquerda dele (direita do quadro)

    def W(la, fr, z): return V((px, py, H(px, py) + z)) + lado * la + frente * fr

    def quadro(t):
        chega = rampa(t, .0, .8); k = rampa(t, 1.1, 2.5); s = rampa(t, 3.5, 4.5); aperta = rampa(t, 4.8, 5.5); ar = .006 * math.sin(t * 2.2)
        # os dois corpos
        c = W(0, mistura(.42, .38, chega), 0); q.em(c.x, c.y, H(c.x, c.y), g + 180); q.corpo_(frente=mistura(2, 4, chega) + 1.2 * aperta + .4 * math.sin(t * 2), abaixa=.05)
        p.em(px, py, H(px, py), g); p.corpo_(frente=mistura(-3, 6, k) + .3 * math.sin(t * 2))
        # ela segura a cintura dele e não solta
        w = mistura(.29, .265, chega) - .008 * aperta
        q.mao("d", tuple(W(w, -.02, .99)), cotovelo=(1, 0, -.5)).mao("e", tuple(W(-w, -.02, .97)), cotovelo=(1, 0, -.5))
        q.olha(lado=-66, cima=3, tomba=-4); q.rosto(pisca=rampa(t, 2.4, 2.8), sorri=.6 + .4 * k, triste=.3)
        # a mão esquerda dele: aberta no ar, depois nas costas dela, depois escorrega para o ombro e descobre a marca
        ossos(); M = marca.children[0].matrix_world; R = M.to_3x3().normalized(); mx, n, dedo = R.col[0].copy(), R.col[1].copy(), R.col[2].copy()
        no_ar = p.tronco.matrix_world @ V((.48, -.22, .72 + ar)); pousa = M.translation - dedo * .055 + n * .04
        ombro = pousa + lado * .11 - frente * .06 + V((0, 0, .08)); pousa = pousa.lerp(ombro, s) + n * .04 * math.sin(math.pi * s)
        alvo = no_ar.lerp(pousa, k) + (lado * .07 + frente * .07 - V((0, 0, .05))) * math.sin(math.pi * k)
        p.mao("e", tuple(alvo), cotovelo=(mistura(.35, .7, k), mistura(.25, -.3, k), mistura(-1, -.7, k)))
        m = p.bracos["e"][2]; Q = Matrix.Rotation(math.radians(50 * s), 3, n) @ Matrix((-mx, n, -dedo)).transposed()      # a palma deitada no casaquinho
        m.rotation_quaternion = m.rotation_quaternion.slerp(p.tronco.matrix_world.to_quaternion().inverted() @ Q.to_quaternion(), k)
        # a outra mão baixa um pouco e continua aberta, longe dela
        p.mao("d", ("t", mistura(-.48, -.44, k), mistura(-.22, -.30, k), mistura(.72, .52, k) - ar))
        mostra(marca, t > 2.6)
        p.olha(lado=mistura(22, 14, k), cima=mistura(-7, -14, k), tomba=-4 * k)
        p.pisca_em(t, .9, 2.9, 4.8, triste=mistura(.5, .8, k), espanto=1 - k, sorri=k)
        camera((-1.0, -2.80 + .02 * t, 1.50), (-.98, .45, 1.31), 44, foco=(-1.05, .30, 1.35), abertura=4.0)
    return quadro
