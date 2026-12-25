from set import *
DUR = 4.8

OLHO = V((.10, -4.2, 1.30))
VEL = .55                                                                      # metros por segundo, passo cansado


def encharca(p, k):
    """Molha também as peças que o elenco cria secas: saia, lenço, avental e cabelo."""
    for o in p.raiz.children_recursive:
        if o.type != "MESH" or not len(o.data.materials): continue
        base = o.data.materials[0]
        if base is None or "cor" not in base or base["molhado"] > 0: continue
        cor, var = tuple(base["cor"]), base["var"]
        for i, m in enumerate(list(o.data.materials)):
            if m is None: continue
            if m.name.startswith("fio"): o.data.materials[i] = fio(cor, var + .08, k)
            elif "cor" in m: o.data.materials[i] = feltro(tuple(m["cor"]), var=m["var"], molhado=k)


def monta():
    ceu("tempestade", luz=1.2)
    E = Estrada(chuva=True, olho_y=OLHO.y, enche=70, contra=115); H = E.H
    a = avo(1, molhado=.65); encharca(a, .65)                                  # sem xale: ele está no balaio
    n = neta(1, molhado=.35); encharca(n, .35)
    B = balaio_coberto(5, molhado=.5); L = Lampiao(34, tam=.8)

    def quadro(t):
        y = 1.3 - VEL * t; m = meio_estrada(y)

        # a avó, curvada sobre o balaio
        xa = m - .36; a.em(xa, y, H(xa, y), 0).passo(t * VEL / a.k, .8)
        a.corpo_(frente=9, lado=2 * a.balanco)
        abraca_balaio(a, B)
        a.olha((xa + .05, y - 3.0, 1.05)).pisca_em(t, .9, 2.3, 3.9, triste=.6)

        # a neta, com o lampião entre as duas: ilumina o balaio e os dois rostos
        xn, yn = m + .44, y - .08; n.em(xn, yn, H(xn, yn), 0).passo(t * VEL / n.k + .3, .8)
        n.corpo_(frente=4, lado=2 * n.balanco)
        n.mao("e", ("t", .27, -.04 - .09 * n.balanco, .06))
        lampiao_na_mao(n, L, "d", ("t", -.33, -.40, .40))
        L.raiz.rotation_euler = (math.radians(4 * n.balanco), math.radians(3 * math.sin(t * 3.1)), 0); L.lig(1, t)
        k = rampa(t, .8, 2.4)                                                  # olha a estrada, depois a avó
        n.olha(V((xn, yn - 1.5, 1.05)).lerp(V((xa, y - .45, 1.32)), k), k=.85).pisca_em(t, .6, 2.9, 4.2, triste=.3 + .5 * k)

        E.vive(t)
        camera(OLHO, (.05, 0, .98), 36, foco=(m, y - .15, 1.2), abertura=4.0)
    return quadro
