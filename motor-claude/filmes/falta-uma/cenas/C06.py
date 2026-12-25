from set import *
DUR = 5.4


def monta():
    ceu("noite", luz=.35); nevoa((.05, .03, .02), 50, 90, .1); sala(5.6, 4.2, 2.7, janela=(-1.5, 1.55)); _, l = fogao((1.25, 1.35, 0), 0, 45); chaleira((1.7, 1.3, .92)); mesa((-1.7, 1.2, 0))
    painel((-1.5, -3.5, 2.5), (0, 0, .7), 125, 2.0, (1, .66, .40)); painel((1.6, -2.2, 1.0), (0, 0, .8), 60, 1.2, (1, .52, .24)); painel((-2.2, 1.6, 2.2), (0, 0, .8), 22, 1, (.45, .6, 1)); Lz = Lampiao(9); Lz.em((-1.75, 1.15, 1.09)); lenha = feltro((.14, .09, .06))
    for k in range(5): entre((2.3, .55 + .1 * k, .08 + .1 * (k % 2)), (2.7, .5 + .1 * k, .08 + .1 * (k % 2)), .06, lenha)
    p, f = pai(1, chapeu=None), filho(1); p.em(.38, .32, 0, -28); f.em(-.58, .12, 0, 52); o = Ovelha(cordeiro=True, semente=30); m = mamadeira(); cadeira((.38, .36, 0), -28).scale = (.8, .8, .62)
    lm = feltro((.16, .13, .12)); manta = bola(.27, lm, None, (.16, -.10, .47), (1.25, .8, .42), amassa=.06); pelo(manta, 5000, .025, lm, .0024, .7)

    def quadro(t):
        k = rampa(t, 1.4, 2.6); b = .008 * math.sin(t * 9) * k; p.senta(.36); p.tronco.rotation_euler = (math.radians(12), 0, 0)
        o.em(.17, -.12, .43, -74).deita(); o.cabeca_(mistura(48, -6, k), 0); o.olhos_fechados(t < 1.9); o.orelha(10 * math.sin(7 * t) * k)
        p.mao("d", (-.02, -.26, .50), cotovelo=(.6, .3, -.6)).mao("e", (.42, -.24, .55), cotovelo=(.6, .3, -.6)); p.olha((-.05, -.2, .62) if t < 3.4 else (-.55, .1, 1.0)).pisca_em(t, 1.2, 3.4, triste=.5, sorri=k)
        f.corpo_(frente=14); bico, mo = V((-.17, -.215, .665 + b)), V((-.33, -.13, .78 + b)); f.mao("d", mo, cotovelo=(.6, .2, -.8)); f.mao("e", (-.12, -.02, .62), cotovelo=(.6, .3, -.8))
        m.location = mo + (mo - bico).normalized() * .05; m.rotation_mode = "QUATERNION"; m.rotation_quaternion = (bico - mo).to_track_quat("Z", "Y"); f.olha((.0, -.2, .60)).pisca_em(t, .8, 4.2, sorri=1)
        fogo(l, t, 45); Lz.lig(1, t); camera((-.25, -2.75, 1.05), (-.02, 0, .78), 44, abertura=3.5, foco=(0, -.1, .8))
    return quadro
