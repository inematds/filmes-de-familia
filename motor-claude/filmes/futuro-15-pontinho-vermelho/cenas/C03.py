from set import *
DUR = 5.0


def monta():
    ceu("madrugada", estrelas=.6, luz=.9); H = campo(semente=1, capim=(.17, .16, .09)); painel((-2.5, -6, 3), (0, 0, 1.2), 34, 3.5, (.55, .64, 1)); cerca([(-14, 5.5), (14, 6.2)], H); R = Foguete(1.5); p, f = pai41(1), filha41(); mf = feltro((.74, .60, .54), var=.08, relevo=.7, grao=2, brilho=.12); N = [bola(.80 + .22 * (k % 4), mf, None, (0, 0, -60), sub=3, amassa=.05, semente=k) for k in range(64)]; [pelo(o, 1500, .42, mf, .035, 1.0, semente=k) for k, o in enumerate(N)]; C = sol((.12, 1, .35), .1, (1, .55, .24), 6); r = random.Random(3); D = [(r.uniform(-1, 1), r.uniform(-1, 1)) for _ in N]

    def quadro(t):
        u = max(0, t - .3); z = 1.5 + 1.0 * u + 1.35 * u ** 2; x = 4.6; R.em(x, 58, z, rampa(t, .1, .7), t); C.data.energy = .1 + 2.6 * rampa(t, .2, 1.2)
        for k, (o, (a, b)) in enumerate(zip(N, D)): chao_ = k < 22; h = -.6 + 1.1 * abs(b) if chao_ else .4 + .62 * (k - 22); viu = rampa(z - (2.5 if chao_ else 6.0) - h, 0, 2.6); w = 1 + min(.9, .10 * max(0, z - 6 - h)); o.location = (x + a * (6.0 * rampa(z, 2, 26) if chao_ else .55 * w), 58 + (3 * b if chao_ else .5 * b), h if viu > 0 else -60); o.scale = (max(.01, viu * w * (1.15 if chao_ else .72)),) * 3
        p.em(-.62, 0, H(-.62, 0), 172); f.em(.05, -.05, H(.05, 0), 186); q = (-.28, 0, H(0, 0) + .78); p.mao("d", q, cotovelo=(.6, .3, -1)).mao("e", None); f.mao("e", q, cotovelo=(.6, .3, -1)).mao("d", None); a = V((x, 58, z + 3)); p.olha(a); f.olha(a); camera((.35, -5.6 + .05 * t, 1.30), (.75, 0, 1.70), 32)
    return quadro
