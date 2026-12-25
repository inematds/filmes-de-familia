"""Bonecos de feltro: gente com cabeça, braços que alcançam pontos, passo, pálpebras e roupa.
O boneco olha para -Y quando `vira` é 0. Medidas em metros; a altura encolhe ou cresce tudo junto."""
import math
from base import *

PELE = (.62, .36, .23)


class Pessoa:
    """p = Pessoa(altura=1.75, roupa="poncho", ...). Depois, a cada quadro: p.em(x, y, z, graus); p.passo(fase); p.mao("d", ponto_do_mundo); p.olha(ponto)..."""
    def __init__(s, altura=1.75, pele=PELE, roupa="poncho", cor_roupa=(.16, .13, .12), faixa=(.45, .38, .30), calca=(.13, .14, .17), camisa=(.34, .33, .30), bota=(.06, .04, .035),
                 cabelo=(.05, .035, .03), corte="curto", chapeu="gaucho", cor_chapeu=(.10, .07, .055), bigode=None, barba=None, crianca=False, molhado=0.0, lenco=None, semente=1, fios=1.0):
        s.k = k = altura / 1.75; s.raiz = eixo("pessoa"); s.corpo = eixo("corpo", s.raiz); s.quadril = .80; s.crianca = crianca; s.semente = semente; s.graus = 0; s.baixo = -30; s.pos = V((0, 0, 0))
        F = lambda c, **q: feltro(c, molhado=molhado, **q); g = .0035; s.raiz.scale = (k,) * 3; fp = F(pele, var=.08, relevo=.22, grao=46)
        # pernas: bombacha larga e bota
        s.pernas = []; mc, mb = F(calca), F(bota, relevo=.2)
        for x in (-.12, .12):
            q = eixo("quadril", s.corpo, (x, 0, s.quadril)); c = torno([(.0, .04), (.10, .03), (.125, -.10), (.135, -.24), (.10, -.38), (.075, -.42)], mc, q, lados=20, amassa=.012, semente=semente)
            j = eixo("joelho", q, (0, 0, -.38)); b = capsula(.072, .30, mb, j, .062); pe = bola(.085, mb, j, (0, -.055, -.345), (.86, 1.55, .72), semente=3); s.pernas.append((q, j)); pelo(c, 3000 * fios, .016, mc, .0022)
        # tronco
        s.tronco = eixo("tronco", s.corpo, (0, 0, s.quadril)); mr, mk = F(cor_roupa), F(camisa); s.mr = mr
        if roupa == "poncho":
            P = [(.10, .67), (.17, .63), (.26, .55), (.325, .42), (.365, .25), (.395, .05), (.415, -.14), (.42, -.20), (.40, -.19), (.36, .05), (.30, .3)]
            r = torno(P, mr, s.tronco, lados=48, esc=(1, .80), amassa=.03, semente=semente, nome="poncho"); mf = F(faixa); pelo(r, 26000 * fios, .026, mr, .0024, .7)
            for z, rr in ((-.10, .418), (-.02, .404), (.24, .366)):
                f = torno([(rr, z), (rr + .024, z + .006), (rr + .022, z + .034), (rr - .004, z + .042)], mf, s.tronco, lados=48, esc=(1, .80), amassa=.03, semente=semente); pelo(f, 3500 * fios, .014, mf, .0022, .5)
            gola = torno([(.085, .70), (.125, .70), (.135, .655), (.11, .62)], mf, s.tronco, lados=24, amassa=.01); s.ombro = (.25, .47); s.manga = mk
        else:
            P = [(.09, .68), (.15, .64), (.215, .56), (.225, .42), (.21, .25), (.215, .08), (.225, -.04), (.20, -.07), (.0, -.07)] if roupa == "casaco" else [(.08, .66), (.14, .62), (.195, .55), (.20, .4), (.185, .2), (.185, .0), (.16, -.05), (.0, -.05)]
            r = torno(P, mr, s.tronco, lados=36, esc=(1, .76), amassa=.02, semente=semente, nome="roupa"); pelo(r, 15000 * fios, .018, mr, .0024, .7); s.ombro = (.20, .54); s.manga = mr
            if roupa == "casaco":
                for z in (.40, .27, .14): bola(.016, liso((.05, .035, .03), .4), s.tronco, (0, -.172, z), sub=2, amassa=0)
                torno([(.085, .70), (.12, .72), (.15, .66), (.135, .61)], F(faixa), s.tronco, lados=24, amassa=.01)
        if lenco: torno([(.07, .72), (.115, .71), (.12, .665), (.09, .65)], F(lenco), s.tronco, lados=24, amassa=.012)
        s.roupa = r
        # braços: dois pedaços e a mão, resolvidos por mao()
        s.bracos = {}; s.la, s.lb = .30, .30
        for d, x in (("d", -1), ("e", 1)):
            a = capsula(.066, s.la, s.manga, s.tronco, .058, nome="braco"); b = capsula(.056, s.lb - .05, s.manga, s.tronco, .05, nome="antebraco"); m = eixo("mao", s.tronco)
            bola(.058, fp, m, (0, 0, -.03), (.82, .6, 1.15), semente=2); po = capsula(.02, .04, fp, m); aponta(po, V((-x * .035, -.01, -.005)), V((-x * .062, -.025, -.045)))
            for q in (a, b): pelo(q, 3000 * fios, .014, s.manga, .0022)
            s.bracos[d] = (a, b, m, x); s.mao(d, None)
        # cabeça
        s.pescoco = eixo("pescoco", s.tronco, (0, 0, .66)); capsula(.062, .10, fp, eixo("p", s.pescoco, (0, 0, .06))); s.cabeca = eixo("cabeca", s.pescoco, (0, 0, .06)); R = .175 if crianca else .158; s.R = R; c0 = (0, 0, R * .92)
        cab = bola(R, fp, s.cabeca, c0, (.93, .95, 1.06), sub=4, amassa=.015, semente=semente)
        bola(R * (.17 if crianca else .23), fp, s.cabeca, (0, -R * .99, R * .80), (.85, 1, .95), semente=4)
        for x in (-1, 1): bola(R * .21, fp, s.cabeca, (x * R * .93, .01, R * .86), (.45, .8, 1.15), semente=5)
        s.olhos = []; preto = liso((.012, .009, .008), .12); mbr = F([min(1, q * 1.0) for q in (cabelo if not bigode else bigode)])
        for x in (-1, 1):
            p = V((x * R * .36, -R * .835, R * 1.02)); o = bola(R * .125, preto, s.cabeca, p, (.92, .7, 1.08), sub=3, amassa=0); bola(R * .034, feltro((1, 1, 1), var=0, relevo=0, brilho=.12), s.cabeca, p + V((R * .04, -R * .09, R * .055)), sub=2, amassa=0)
            t = bola(R * .185, fp, s.cabeca, p + V((0, R * .035, 0)), (1.0, .72, 1.0), sub=3, amassa=0); s.olhos.append((o, t, p))
            sb = capsula(R * .030, R * .24, mbr, s.cabeca); s.olhos[-1] += (sb, x)
        s.boca = capsula(R * .022, R * .20, F([q * .45 for q in pele]), s.cabeca); s.bigode = None; mcab = F(cabelo)
        if bigode:
            mbg = F(bigode)
            for x in (-1, 1): b = capsula(R * .105, R * .30, mbg, s.cabeca, R * .045); aponta(b, V((x * R * .06, -R * 1.0, R * .62)), V((x * R * .42, -R * .86, R * .44))); pelo(b, 700 * fios, R * .16, mbg, .004, .5)
        if barba:
            ba = bola(R * .84, F(barba), s.cabeca, (0, -R * .17, R * .42), (1.0, .96, .72), semente=8); pelo(ba, 9000 * fios, R * .13, F(barba), .0026, .6, onde=lambda q: q.z < R * .22)
        if corte != "nenhum":
            tem = chapeu is not None; h = bola(R * 1.03, mcab, s.cabeca, (0, R * .20, R * (.98 if tem else 1.12)), (.96, .92, .82 if tem else .96), sub=4, amassa=.04, semente=6); pelo(h, 9000 * fios, R * (.13 if corte == "curto" else .3), mcab, .0026, .7, onde=lambda q: q.y > -R * .28 and (V((q.x / .93, (q.y + R * .20) / .95, (q.z + R * (.06 if tem else .20)) / 1.06)).length > R * 1.03))
            if corte == "coque": q = bola(R * .42, mcab, s.cabeca, (0, R * 1.05, R * 1.35), semente=7); pelo(q, 900, .03, mcab, .004, .7)
        mch = F(cor_chapeu, relevo=.25)
        if chapeu == "gaucho":
            s.chapeu = torno([(.0, R * .98), (R * .55, R * .97), (R * .86, R * .84), (R * .97, R * .52), (R * 1.03, R * .08), (R * 1.35, R * .0), (R * 2.02, R * .10), (R * 2.05, R * .13), (R * 2.0, R * .15), (R * 1.35, R * .06), (R * 1.05, R * .13)], mch, s.cabeca, (0, R * .08, R * 1.42), lados=44, amassa=.012, semente=2); pelo(s.chapeu, 9000 * fios, .009, mch, .002)
            torno([(R * 1.05, R * .10), (R * 1.07, R * .12), (R * 1.03, R * .32), (R * 1.0, R * .33)], F((.03, .022, .02)), s.chapeu, lados=40)
        elif chapeu == "boina":
            s.chapeu = torno([(.0, R * .62), (R * .55, R * .61), (R * 1.0, R * .52), (R * 1.27, R * .36), (R * 1.32, R * .22), (R * 1.18, R * .06), (R * 1.03, R * -.02), (R * 1.0, R * -.14), (R * .97, R * -.13)], mch, s.cabeca, (R * .05, R * .07, R * 1.46), lados=40, amassa=.03, semente=2); pelo(s.chapeu, 9000 * fios, .012, mch, .0022); s.chapeu.rotation_euler = (math.radians(-6), math.radians(7), 0)
            bola(R * .09, mch, s.chapeu, (0, 0, R * .64))
        s.rosto()

    # ---------- pose ----------
    def em(s, x, y, z=0.0, graus=0.0): s.pos = V((x, y, z)); s.raiz.location = s.pos; s.graus = graus; s.raiz.rotation_euler = (0, 0, math.radians(graus)); return s

    def corpo_(s, frente=0.0, lado=0.0, torce=0.0, abaixa=None):
        """frente: graus do tronco inclinado para a frente; abaixa: metros."""
        s.tronco.rotation_euler = (math.radians(frente), math.radians(lado), math.radians(torce))
        if abaixa is not None: s.corpo.location.z = -abaixa
        return s

    def pose_pernas(s, d=(0, 0), e=(0, 0)):
        """(coxa, joelho) em graus: coxa positiva leva o pé para a frente; joelho positivo dobra para trás."""
        for (q, j), (c, jo) in zip(s.pernas, (d, e)): q.rotation_euler = (-math.radians(c), 0, 0); j.rotation_euler = (math.radians(jo), 0, 0)
        return s

    def passo(s, fase, forca=1.0):
        """fase cresce 1 a cada dois passos. Anda parado no lugar: quem muda o lugar é em()."""
        a = math.sin(2 * math.pi * fase); b = math.cos(2 * math.pi * fase)
        s.pose_pernas((26 * a * forca, max(0, 34 * b) * forca), (-26 * a * forca, max(0, -34 * b) * forca)); s.corpo.location.z = -.02 * forca * abs(a); s.tronco.rotation_euler.y = math.radians(2.5 * a * forca); s.balanco = a * forca; return s

    def ajoelha(s, k=1.0): s.pose_pernas((82 * k, 92 * k), (8 * k, 98 * k)); s.corpo.location.z = -.40 * k; return s
    def senta(s, alt=.45): s.pose_pernas((84, 84), (84, 84)); s.corpo.location.z = alt - s.quadril + .06; return s

    def mao(s, d, ponto, cotovelo=(.35, .25, -1.0), gira=0.0):
        """Leva a mão até o ponto (do mundo). None = braço solto. "peito": coordenadas do tronco com ("t", x, y, z)."""
        a, b, m, x = s.bracos[d]; o = V((x * s.ombro[0], 0, s.ombro[1]))
        if ponto is None: alvo = o + V((x * .07, -.03, -.50))
        elif ponto[0] == "t": alvo = V(ponto[1:])
        else: ossos(); alvo = s.tronco.matrix_world.inverted() @ V(ponto)
        v = alvo - o; L = limita(v.length, .12, s.la + s.lb - .004); v = v.normalized() * L; alvo = o + v; h = (s.la ** 2 - s.lb ** 2 + L * L) / (2 * L); alt = math.sqrt(max(0, s.la ** 2 - h * h))
        q = V((x * cotovelo[0], cotovelo[1], cotovelo[2])); u = v.normalized(); q = (q - u * q.dot(u)).normalized(); c = o + u * h + q * alt
        aponta(a, o, c); aponta(b, c, alvo); dq = (alvo - c).to_track_quat("-Z", "Y"); m.rotation_mode = "QUATERNION"; m.location = c + (alvo - c).normalized() * (s.lb - .01); m.rotation_quaternion = dq; s.alvo_mao = alvo; return s

    def ponto_mao(s, d): ossos(); return s.bracos[d][2].matrix_world @ V((0, 0, -.05))

    def olha(s, ponto=None, lado=0.0, cima=0.0, tomba=0.0, k=1.0):
        """Vira a cabeça para um ponto do mundo, ou por graus."""
        if ponto is not None:
            ossos(); p = s.pescoco.matrix_world.inverted() @ V(ponto) - V((0, 0, .06 + s.R)); lado = math.degrees(math.atan2(p.x, -p.y)); cima = math.degrees(math.atan2(p.z, math.hypot(p.x, p.y)))
        s.cabeca.rotation_euler = (math.radians(-limita(cima, s.baixo, 40) * k), math.radians(tomba), math.radians(limita(lado, -75, 75) * k)); return s

    def rosto(s, pisca=0.0, triste=0.0, sorri=0.0, espanto=0.0):
        """pisca 0..1 fecha o olho; triste levanta o meio da sobrancelha; sorri curva a boca pelo canto."""
        R = s.R
        for o, t, p, sb, x in s.olhos:
            f = limita(pisca); t.location = p + V((0, R * (.03 + .05 * (1 - f)), R * .15 * (1 - f))); t.scale = (1.02, 1 + .12 * f, .55 + .55 * f)
            z = R * (.29 + .06 * espanto); a, b = p + V((-x * R * .13, -R * .015, z + R * .10 * triste + R * .0 * (1 - triste))), p + V((x * R * .13, R * .05, z - R * (.07 * triste + .03 * (1 - triste)))); aponta(sb, a, b)
        y = R * (.40 if not s.crianca else .44); aponta(s.boca, V((-R * .10, -R * .905, y)), V((R * .10, -R * .905, y))); s.boca.scale = (1, 1, 1 + .5 * sorri); return s

    def pisca_em(s, t, *instantes, **k): return s.rosto(pisca=max([0] + [1 - abs(t - i) / .14 for i in instantes if abs(t - i) < .14]), **k)

