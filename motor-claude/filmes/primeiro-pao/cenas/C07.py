from set import *
DUR = 4.4
ORIGEM = V((-.47, -1.55, 1.16))                                                # de onde a luz da cozinha entra pelo vão


def facho(forca, larg, alto, borda, cor=(1, .60, .26)):
    """Luz em elipse que passa entre o batente e a folha: larg e alto = meia largura e meia altura, em metros, no rosto."""
    d = bpy.data.lights.new("facho", "SPOT"); d.energy = forca; d.color = cor; d.spot_size = 2 * math.atan(alto / 1.75); d.spot_blend = borda
    d.shadow_soft_size = .012; d.shadow_buffer_clip_start = .03
    o = liga(bpy.data.objects.new("facho", d)); o.location = ORIGEM; o.scale = (larg / alto, 1, 1); o.rotation_mode = "QUATERNION"; return o


def mira(o, ponto): o.rotation_quaternion = (V(ponto) - ORIGEM).to_track_quat("-Z", "Y")


def monta():
    """O rosto da menina na fresta: olha, baixa os olhos e recua para o escuro."""
    ceu("noite", luz=.25); F = FrestaMenina(luz=11, contra=14); n = neta(1); x0, y0, g = MENINA_FRESTA
    batente = V((-.375, .12, .96))                                             # a mão pousa na beira do vão, abaixo do queixo
    fio_luz = facho(110, .050, .34, .35)                                       # o fio de luz: um olho, o nariz e a boca
    resto = facho(28, .15, .22, .8)                                            # penumbra só no rosto, para a expressão não sumir

    def quadro(t):
        b = rampa(t, .7, 1.6); r = rampa(t, 1.7, 3.6); solta = rampa(t, 1.5, 2.3)      # baixa os olhos; recua; larga o batente
        x, y = x0 + .04 * r, y0 + .52 * r
        n.em(x, y, 0, g).passo(-r, .45 * math.sin(math.pi * r))
        n.corpo_(frente=4 * (1 - r) + 2 * b + .5 * math.sin(t * 2.2))
        n.mao("d", batente.lerp(V((x - .19, y - .03, .60)), solta), cotovelo=(.5, .3, -1.0)).mao("e", None)
        n.olha(lado=mistura(-9, -4, b), cima=mistura(2, -13, b), tomba=2 * b)
        pisca = max(0, 1 - abs(t - .45) / .14, 1 - abs(t - 2.7) / .16)
        n.rosto(pisca=max(pisca, .60 * b), triste=.45 + .55 * b)
        F.vive(t, 1 - .50 * r)                                                 # parede e porta escurecem mais do que o rosto
        mira(fio_luz, (x - .035, y - .12, 1.10)); mira(resto, (x, y - .12, 1.18))
        fio_luz.data.energy = 110 * (1 - .25 * r) * (1 + .05 * treme(t, 5))
        camera(**{**QUADRO_MENINA, "foco": (x, y - .12, 1.20)})
    return quadro
