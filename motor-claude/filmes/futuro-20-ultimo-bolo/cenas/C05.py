from set import *
DUR = 5.6


def monta():
    ceu("noite", luz=.22); nevoa((.01, .015, .03), 6, 30, .9); caixa((14, 12, .1), feltro((.09, .10, .13), relevo=.2), None, (0, 2, -.05), 0); torno([(.0, .92), (.34, .92), (.36, .90), (.36, .86), (.14, .80), (.12, .1), (.3, .0), (.0, .0)], feltro((.40, .42, .46), var=.08, relevo=.2), None, lados=40); aro(.355, .014, luz_propria(AZUL_LUZ, 7, False), None, (0, 0, .895), lados=56)
    c = coracao(.21, brilho=.0); m = c.data.materials[0].node_tree.nodes; b = next(x for x in m if x.type == "BSDF_PRINCIPLED"); b.inputs["Emission Color"].default_value = (1, .06, .03, 1); l = lampada((0, -.42, 1.30), 0, (1, .20, .10), .10); A = [Braco((x, .75, .12), 1.0, (.62, .64, .68), .55, forca=5) for x in (-1.05, 1.05)]; painel((-1.8, -2.8, 2.6), (0, 0, 1.2), 34, 1.2, (.72, .80, 1)); painel((1.6, 2.0, 2.6), (0, 0, 1.2), 55, 1.0, (.4, .66, 1))

    def quadro(t):
        s = 1 - rampa(t, 2.2, 3.1); lig = rampa(t, 2.9, 3.4); f = (t - 3.1) / .85; ba = lig * (math.exp(-((f % 1) / .10) ** 2) + .6 * math.exp(-(((f % 1) - .24) / .09) ** 2)); c.location = (0, 0, 1.24); c.scale = (1 + .10 * ba,) * 3; c.rotation_euler = (0, 0, .18 * math.sin(t * .5)); b.inputs["Emission Strength"].default_value = .10 * lig + .55 * ba; l.data.energy = 5 * lig + 34 * ba
        for a, q in zip(A, (-1, 1)): a.alvo((q * (mistura(.52, .24, s) + .04 * math.sin(t * 5 + q)), -.02, mistura(1.66, 1.46, s) + .05 * math.sin(t * 4.1 + q * 2)))
        camera((.10 - .04 * t, -2.35, 1.36), (0, .1, 1.10), 40, abertura=3.2, foco=(0, -.1, 1.24))
    return quadro
