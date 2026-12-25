from set import *
DUR = 5.2


def monta():
    """O menino estende o pão, a mulher de xale recebe e o segura contra o peito. A avó olha da porta."""
    ceu("manha"); L = quintal(porta=-140, bici=False); H = L.H; luzes("manha", (.1, .6, 1.0))
    f, a, w, P = alemao7(), avoa37(), mulher_xale(), pao(.15)
    y = .95; f.em(-.30, y, H(-.30, y), 68); w.em(.54, y, H(.54, y), -68); a.em(-.30, 1.46, H(-.30, 1.46), 6); z0 = H(0, y)
    A, B = V((-.03, .90, z0 + .84)), V((.06, .90, z0 + .88))                      # junto do menino; no meio, entre os dois

    def no(p, *c): return p.tronco.matrix_world @ V(c)

    def quadro(t):
        da = rampa(t, .4, 1.4); pega = rampa(t, .6, 1.6); leva = rampa(t, 1.9, 3.3); solta = rampa(t, 1.9, 2.8); vida = math.sin(t * 1.7)
        f.corpo_(frente=7 * da * (1 - solta) + .4 * vida); w.corpo_(frente=mistura(3 + 6 * pega, 2, leva) + .4 * math.sin(t * 1.5 + 1)); a.corpo_(frente=6 + .3 * vida); ossos()

        # o pão: do menino para o meio, do meio para o peito dela
        meio = A.lerp(B, da); c = meio.lerp(no(w, 0, -.43, .30), leva) + V((0, 0, .03 * math.sin(math.pi * leva)))
        P.location = c; P.rotation_euler = (math.radians(mistura(20, 42, leva)), 0, 0)

        # mãos do menino: a direita fica do lado da câmera
        f.mao("d", (meio + V((-.05, -.125, -.06))).lerp(no(f, -.23, -.12, .07), solta), cotovelo=(.5, .3, -.9))
        f.mao("e", (meio + V((-.05, .125, .02))).lerp(no(f, .23, -.12, .07), solta), cotovelo=(.5, .3, -.9))

        # mãos da mulher: a esquerda fica do lado da câmera
        e0, d0 = no(w, .14, -.40, .16), no(w, -.14, -.40, .16); e1, d1 = c + V((.05, -.125, -.06)), c + V((.05, .125, .02))
        w.mao("e", e0.lerp(e1, pega).lerp(no(w, .14, -.45, .18), leva), cotovelo=(.5, .2, -.9))
        w.mao("d", d0.lerp(d1, pega).lerp(no(w, -.15, -.46, .33), leva), cotovelo=(.5, .2, -.9))

        # a avó: uma mão nas costas do menino, a outra no avental
        a.mao("d", (-.43, 1.02, z0 + .93), cotovelo=(.5, .2, -.9)); a.mao("e", ("t", .08, -.24, .10), cotovelo=(.7, .3, -.8))

        rm, rw = V((-.25, .90, z0 + 1.13)), V((.47, .92, z0 + 1.47))                # os rostos do menino e da mulher
        f.olha(V((.10, .85, z0 + .95)).lerp(rw, rampa(t, .9, 1.7)), k=.8).pisca_em(t, .7, 2.6, 4.4, sorri=.4 + .6 * leva)
        w.olha(rm, k=.8, ).pisca_em(t, 1.3, 3.5, 4.7, triste=.7 - .3 * leva, sorri=leva)
        a.olha(rm.lerp(rw, rampa(t, 2.2, 3.2)), k=.7).pisca_em(t, 1.8, 3.9, sorri=.8)
        camera((.12, -2.10 + .015 * t, 1.08), (.12, .95, 1.05), 42, foco=(.08, .90, 1.1), abertura=3.5)
    return quadro
