from set import *
DUR = 5.0


def monta():
    ceu("noite", estrelas=1.6, forca=.25, luz=.35); nevoa((0, 0, 0), 400, 900, 0); m = feltro((.42, .43, .46), var=.1, relevo=.25); me = feltro((.14, .15, .18), relevo=.2); r = eixo("nave")
    w = torno([(1.02, -.10), (1.02, .10), (1.12, .14), (4.2, .14), (4.2, .5), (1.12, .5), (1.0, .10)], m, r, (0, 1.6, 1.55), lados=72); w.rotation_euler = (math.pi / 2, 0, 0); a = aro(1.06, .085, feltro((.80, .46, .06), relevo=.2), r, (0, 1.42, 1.55), (math.pi / 2, 0, 0), 72); [bola(.032, me, r, (1.06 * math.cos(q), 1.32, 1.55 + 1.06 * math.sin(q)), sub=2) for q in (2 * math.pi * k / 16 for k in range(16))]
    T = bola(1, feltro((.05, .20, .58), var=.35, grao=14, relevo=.3, brilho=.55), None, (0, 0, 0), sub=5, amassa=.004); V_ = [bola(q, feltro(c, var=.2, grao=12, relevo=.6, brilho=.45), T, d, e, sub=3, amassa=.16, semente=k) for k, (q, c, d, e) in enumerate(((.40, (.16, .34, .10), (-.35, -.74, .38), (1, .4, 1)), (.30, (.22, .33, .10), (.10, -.86, -.32), (.8, .4, 1.4)), (.34, (.30, .32, .14), (.62, -.60, .30), (1, .5, .9)), (.42, (.85, .87, .9), (-.1, -.87, .10), (1.7, .22, .28)), (.34, (.85, .87, .9), (.35, -.85, .55), (1.5, .2, .24)), (.30, (.85, .87, .9), (-.5, -.80, -.42), (1.4, .2, .25))))]; f = astronauta(False)
    sol((-.6, -.7, .5), 3.0, (1, .97, .92), 1); painel((.5, 1.2, 2.8), (0, 0, 1.3), 40, 1.0, (.45, .68, 1)); painel((-2.2, -2.2, 2.6), (0, 0, 1.3), 34, 1.4, (1, .72, .45))

    def quadro(t): s = mistura(9.5, 2.1, rampa(t, -1.4, 5.6)); T.location = (6.5 * .55, 52, 6.2 - 1.2 * rampa(t, 0, 5)); T.scale = (s,) * 3; T.rotation_euler = (.25, 0, .05 * t); f.em(-.40, .28, .06, 164).corpo_(frente=4); f.mao("d", V((-.05, .8, 1.0)).lerp(V((.06, 1.10, 1.32)), rampa(t, 1.3, 2.6)), cotovelo=(.8, .2, -.8)).mao("e", None); f.olha((3.5, 52, 6)); camera((.05, -2.9 + .05 * t, 1.62), (.12, 1.4, 1.62), 34, abertura=0)
    return quadro
