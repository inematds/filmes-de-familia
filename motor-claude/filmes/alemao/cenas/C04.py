from set import *
DUR = 5.4


def monta():
    """O Alemão deitado debaixo do carro erguido gira a chave uma vez. A C19 é este mesmo enquadramento, à noite."""
    ceu("manha"); oficina(); luz_oficina("dia", (1.9, .7, .5))
    painel((3.0, -1.9, .95), (2.35, .7, .40), 20, 1.0, (1, .93, .84))                      # enchimento baixo: o carro faz sombra no rosto
    painel((2.95, 2.3, .95), (2.4, .7, .35), 20, .6, (.80, .90, 1))                        # recorta a careca e o braço

    # a caixa de câmbio pendurada no carro, ao alcance do braço
    fe, esc = liso((.17, .175, .18), .45, .7), liso((.07, .072, .075), .5, .6); B = V((1.98, .42, .86))
    caixa((.46, .50, .48), fe, None, (1.92, .77, 1.02), .05, .006)
    for x in (1.78, 1.92, 2.06): caixa((.025, .46, .03), esc, None, (x, .77, .775), .006)
    flange = torno([(.0, .0), (.070, .0), (.070, .060), (.056, .075), (.0, .075)], esc, None, (B.x, .53, B.z), lados=28); flange.rotation_euler = (math.pi / 2, 0, 0)
    entre((.98, .05, 1.265), (2.42, .05, 1.265), .035, esc); entre((1.30, .55, 1.20), (1.30, 2.9, 1.20), .045, fe)
    paraf = eixo("parafuso", None, B); hexa = torno([(.0, -.04), (.022, -.04), (.022, .018), (.016, .022), (.0, .022)], liso((.55, .54, .50), .3, .9), paraf, lados=6); hexa.rotation_euler = (math.pi / 2, 0, 0)

    # o carrinho de mecânico: prancha do quadril ao ombro, topo a 8 cm do chão, encostado nas costas
    tabua((.70, .56, .024), (.10, .06, .035), None, (1.89, .70, .068), semente=5)
    borracha, cubo = liso((.025, .025, .027), .5), liso((.45, .46, .48), .3, .9)
    for x in (1.62, 2.16):
        for s in (-1, 1):
            y = .70 + s * .262; roda = torno([(.0, -.012), (.022, -.012), (.026, -.008), (.026, .008), (.022, .012), (.0, .012)], borracha, None, (x, y, .026), lados=24); roda.rotation_euler = (math.pi / 2, 0, 0)
            bola(.010, cubo, None, (x, y + s * .012, .026), (1, .4, 1), sub=2, amassa=0); caixa((.045, .022, .010), fe, None, (x, y, .054), .002)

    p = alemao38(); T = 1.35; C = chave(T)
    pn = pano("chao"); pn.location = (2.95, .60, .004); pn.rotation_euler = (0, 0, math.radians(16))
    ombro = V((2.20, .46, .245))

    def quadro(t):
        k = .10 * rampa(t, .6, 1.1) + .90 * rampa(t, 1.1, 2.7); forca = rampa(t, .6, 1.1) * (1 - rampa(t, 2.3, 2.8)); fim = rampa(t, 2.8, 3.6)
        g = math.radians(mistura(48, -32, k) + treme(t, 4, .6) * forca); cabo = V((math.sin(g), 0, -math.cos(g)))      # do parafuso para o cabo

        # 7 cm mais alto, por causa do carrinho; as pernas descem para os pés continuarem no chão
        deitado(p, *OFICINA["deitado"], .245); p.pose_pernas((25, 102), (-9, 7)); p.corpo_(frente=1 + .5 * math.sin(t * 1.9) + 1.2 * forca)

        # a chave gira presa no parafuso, e a mão vai com ela
        paraf.rotation_euler = (0, -g, 0); C.location = B + cabo * (.110 * T); C.rotation_euler = (0, -g, 0)
        pega = B + cabo * (.150 * T) + V((0, .015, 0)); p.mao("e", tuple(pega - (pega - ombro).normalized() * .05))
        p.mao("d", ("t", -.02, -.215, .22), cotovelo=(1, .1, -.3))

        p.olha(lado=mistura(30, 35, k), cima=mistura(-15, -23, k) + 3 * fim); p.pisca_em(t, .4, 3.0, 4.6, sorri=.6)
        camera(**QUADRO_DEITADO)
    return quadro
