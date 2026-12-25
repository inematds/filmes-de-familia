"""Base do estúdio de feltro: materiais, malhas simples, câmera, luz e o laço que desenha os quadros.
Roda dentro do Blender. Tudo é código: nenhuma imagem, modelo ou clipe vem de fora."""
import math, random
import bpy, bmesh
from mathutils import Matrix, Vector, noise

QPS = 12                         # quadros por segundo da animação: stop-motion "de dois em dois"
V = Vector


# ---------- tempo ----------
def limita(x, a=0.0, b=1.0): return max(a, min(b, x))
def suave(x): x = limita(x); return x * x * (3 - 2 * x)
def rampa(t, a, b): return suave((t - a) / max(b - a, 1e-6))
def mistura(a, b, k): return a + (b - a) * k
def treme(t, semente, forca=1.0, passo=6):
    """O tremidinho de boneco mexido à mão: muda de valor `passo` vezes por segundo."""
    return (random.Random(int(t * passo) * 7919 + semente).random() - .5) * 2 * forca


# ---------- cena ----------
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = "BLENDER_EEVEE"; e = s.eevee
    e.taa_render_samples = 32; e.use_gtao = True; e.gtao_distance = .6; e.gtao_factor = 1.25; e.use_bloom = True
    e.bloom_threshold = .95; e.bloom_intensity = .05; e.bloom_radius = 5.5; e.use_soft_shadows = True
    e.shadow_cube_size = "1024"; e.shadow_cascade_size = "2048"; e.use_shadow_high_bitdepth = True; e.light_threshold = .004
    s.render.hair_type = "STRAND"; s.render.hair_subdiv = 0
    s.view_settings.view_transform = "Filmic"; s.view_settings.look = "Medium High Contrast"
    s.render.image_settings.file_format = "PNG"; s.render.film_transparent = False
    _mat.clear(); NEVOA.update(cor=(.5, .5, .5), perto=30.0, longe=200.0, teto=.9)
    return s


def liga(o, pai=None):
    if o.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(o)
    if pai: o.parent = pai
    return o


def eixo(nome="eixo", pai=None, pos=(0, 0, 0)):
    o = bpy.data.objects.new(nome, None); o.location = pos; return liga(o, pai)


# ---------- materiais ----------
_mat = {}
NEVOA = dict(cor=(.5, .5, .5), perto=30.0, longe=200.0, teto=.9)       # o ar entre a câmera e o fundo: chame nevoa() ANTES de criar objetos


def nevoa(cor, perto=20.0, longe=180.0, teto=.92): NEVOA.update(cor=tuple(cor), perto=perto, longe=longe, teto=teto)


def _saida(m, shader):
    """Liga o shader à saída passando pela névoa de distância."""
    n, l = m.node_tree.nodes, m.node_tree.links; out = n.new("ShaderNodeOutputMaterial")
    cam = n.new("ShaderNodeCameraData"); r = n.new("ShaderNodeMapRange"); r.inputs[1].default_value = NEVOA["perto"]; r.inputs[2].default_value = NEVOA["longe"]; r.inputs[4].default_value = NEVOA["teto"]
    r.interpolation_type = "SMOOTHSTEP"; l.new(cam.outputs["View Distance"], r.inputs[0])
    em = n.new("ShaderNodeEmission"); em.inputs[0].default_value = (*NEVOA["cor"], 1); mx = n.new("ShaderNodeMixShader")
    l.new(r.outputs[0], mx.inputs[0]); l.new(shader.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])


def feltro(cor, var=.18, grao=38.0, relevo=.35, brilho=.0, molhado=0.0):
    """Lã batida: fosca, com manchas finas de cor e relevo de fibra."""
    k = ("f", tuple(cor), var, grao, relevo, brilho, molhado, tuple(NEVOA["cor"]), NEVOA["longe"])
    if k in _mat: return _mat[k]
    m = bpy.data.materials.new("feltro"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    b = n.new("ShaderNodeBsdfPrincipled"); b.inputs["Roughness"].default_value = 1 - .55 * molhado; b.inputs["Specular IOR Level"].default_value = .1 + .4 * molhado
    b.inputs["Sheen Weight"].default_value = .08; b.inputs["Sheen Roughness"].default_value = .5
    co = n.new("ShaderNodeTexCoord"); a = n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = grao / 9; a.inputs["Detail"].default_value = 5
    r = n.new("ShaderNodeValToRGB"); c = [limita(x) for x in cor]; esc = 1 - .3 * molhado
    r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .7
    r.color_ramp.elements[0].color = (*[x * (1 - var) * esc for x in c], 1); r.color_ramp.elements[1].color = (*[limita(x * (1 + var)) * esc for x in c], 1)
    l.new(co.outputs["Object"], a.inputs["Vector"]); l.new(a.outputs["Fac"], r.inputs[0]); l.new(r.outputs[0], b.inputs["Base Color"])
    f = n.new("ShaderNodeTexNoise"); f.inputs["Scale"].default_value = grao; f.inputs["Detail"].default_value = 8; f.inputs["Roughness"].default_value = .75; f.inputs["Distortion"].default_value = 1.2
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = relevo; bp.inputs["Distance"].default_value = .03
    l.new(co.outputs["Object"], f.inputs["Vector"]); l.new(f.outputs["Fac"], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    if brilho: b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = brilho
    _saida(m, b); _mat[k] = m; m["cor"] = [limita(x) for x in cor]; m["molhado"] = molhado; m["var"] = var; return m


def fio(cor, var=.18, molhado=0.0, sombra=False):
    """A cor dos fiapos: sem relevo, que em fio sai preto, e um pouco de luz atravessando."""
    k = ("fio", tuple(cor), var, molhado, sombra, tuple(NEVOA["cor"]), NEVOA["longe"])
    if k in _mat: return _mat[k]
    m = bpy.data.materials.new("fio"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); d, tr, mx = n.new("ShaderNodeBsdfDiffuse"), n.new("ShaderNodeBsdfTranslucent"), n.new("ShaderNodeMixShader")
    hi = n.new("ShaderNodeHairInfo"); r = n.new("ShaderNodeValToRGB"); e = 1.45 - .45 * molhado; r.color_ramp.elements[0].color = (*[limita(x * (1 - var) * e) for x in cor], 1); r.color_ramp.elements[1].color = (*[limita(x * (1 + var) * e) for x in cor], 1)
    l.new(hi.outputs["Random"], r.inputs[0]); l.new(r.outputs[0], d.inputs[0]); l.new(r.outputs[0], tr.inputs[0]); mx.inputs[0].default_value = .45; l.new(d.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); _saida(m, mx); m.shadow_method = "OPAQUE" if sombra else "NONE"; _mat[k] = m; return m


def liso(cor, rug=.35, metal=0.0):
    """Conta de vidro, metal, couro molhado: o que não é lã."""
    k = ("l", tuple(cor), rug, metal, NEVOA["longe"])
    if k in _mat: return _mat[k]
    m = bpy.data.materials.new("liso"); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); b = n.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (*cor, 1); b.inputs["Roughness"].default_value = rug; b.inputs["Metallic"].default_value = metal; _saida(m, b); _mat[k] = m; return m


def luz_propria(cor, forca, nevoa_=True):
    m = bpy.data.materials.new("luz"); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (*cor, 1); e.inputs[1].default_value = forca
    if nevoa_: _saida(m, e)
    else: o = n.new("ShaderNodeOutputMaterial"); m.node_tree.links.new(e.outputs[0], o.inputs[0])
    return m


def vidro(cor=(1, .8, .5), alfa=.25):
    m = bpy.data.materials.new("vidro"); m.use_nodes = True; m.blend_method = "BLEND"; m.shadow_method = "NONE"; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    b = n.new("ShaderNodeBsdfPrincipled"); b.inputs["Base Color"].default_value = (*cor, 1); b.inputs["Roughness"].default_value = .1; b.inputs["Alpha"].default_value = alfa
    o = n.new("ShaderNodeOutputMaterial"); l.new(b.outputs[0], o.inputs[0]); return m


# ---------- malhas ----------
def malha(nome, bm, mat, pai=None, pos=(0, 0, 0), liso_=True):
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    if liso_: me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    if mat: me.materials.append(mat)
    o = bpy.data.objects.new(nome, me); o.location = pos; return liga(o, pai)


def irregular(bm, forca, escala=3.0, semente=0):
    """Tira a perfeição de computador: amassa a malha como peça feita à mão."""
    d = V((semente * 13.7, semente * 5.1, semente * 2.3)); bm.normal_update()
    for v in bm.verts: v.co += v.normal * noise.noise(v.co * escala + d) * forca


def bola(raio=1.0, mat=None, pai=None, pos=(0, 0, 0), esc=(1, 1, 1), sub=3, amassa=.03, semente=0, nome="bola"):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    for v in bm.verts: v.co = V((v.co.x * esc[0], v.co.y * esc[1], v.co.z * esc[2])) * raio
    if amassa: irregular(bm, amassa * raio * 2, 1.6 / raio, semente)
    return malha(nome, bm, mat, pai, pos)


def torno(perfil, mat=None, pai=None, pos=(0, 0, 0), lados=36, esc=(1, 1), amassa=.0, semente=0, nome="torno"):
    """Gira um perfil [(raio, altura), ...] em volta do eixo z: chapéu, poncho, balde, garrafa."""
    bm = bmesh.new(); aneis = []
    for r, z in perfil:
        aneis.append([bm.verts.new((r * esc[0] * math.cos(a), r * esc[1] * math.sin(a), z)) for a in (2 * math.pi * k / lados for k in range(lados))])
    for a, b in zip(aneis, aneis[1:]):
        for k in range(lados): bm.faces.new((a[k], a[(k + 1) % lados], b[(k + 1) % lados], b[k]))
    for anel, inv in ((aneis[0], True), (aneis[-1], False)):
        if perfil[0 if inv else -1][0] > 1e-4: continue
        bmesh.ops.remove_doubles(bm, verts=anel, dist=1e-3)
    if amassa: irregular(bm, amassa, 4, semente)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return malha(nome, bm, mat, pai, pos)


def capsula(raio, comp, mat=None, pai=None, raio2=None, sub=14, nome="capsula", amassa=.02):
    """Do ponto 0 até (0, 0, -comp): braço, perna, focinho."""
    r2 = raio if raio2 is None else raio2; P = [(raio * math.sin(a), raio * math.cos(a)) for a in (math.pi / 2 * k / 6 for k in range(7))]
    P += [(mistura(raio, r2, k / 8), -comp * k / 8) for k in range(1, 8)] + [(r2 * math.cos(a), -comp - r2 * math.sin(a)) for a in (math.pi / 2 * k / 6 for k in range(7))]
    return torno([(max(r, 0), z) for r, z in P], mat, pai, lados=sub, amassa=amassa * raio * 2, nome=nome)


def caixa(tam, mat=None, pai=None, pos=(0, 0, 0), chanfro=.02, amassa=.0, semente=0, nome="caixa", rot=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = V((v.co.x * tam[0], v.co.y * tam[1], v.co.z * tam[2]))
    if chanfro: bmesh.ops.bevel(bm, geom=bm.edges[:] + bm.verts[:], offset=min(chanfro, min(tam) * .45), segments=3, affect="EDGES", profile=.6)
    if amassa: bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=3, use_grid_fill=True); irregular(bm, amassa, 2.5, semente)
    o = malha(nome, bm, mat, pai, pos); o.rotation_euler = rot; o.data.use_auto_smooth = True; return o


def entre(a, b, raio, mat, pai=None, raio2=None, nome="vara", amassa=.02):
    """Uma vara reta do ponto a ao ponto b: cerca, viga, cabo."""
    a, b = V(a), V(b); o = capsula(raio, (b - a).length, mat, pai, raio2, nome=nome, amassa=amassa); aponta(o, a, b); return o


def aponta(o, a, b):
    """Põe a cápsula de a até b, no espaço do pai dela."""
    d = V(b) - V(a); o.location = a; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("-Z", "Y") if d.length > 1e-6 else (1, 0, 0, 0)


def pelo(o, n, comp, mat=None, grosso=.004, bagunca=.35, cacho=0.0, semente=1, filhos=0, onde=None, sombra=False):
    """Fiapos de lã na superfície. n fios de comp metros. onde(ponto) = True só nos lugares que têm fio."""
    md = o.modifiers.new("pelo", "PARTICLE_SYSTEM"); ps = md.particle_system; s = ps.settings; s.type = "HAIR"; s.count = int(n); s.hair_length = comp; s.hair_step = 3 if not cacho else 5
    s.render_step = 2 if not cacho else 4; s.use_advanced_hair = True; s.normal_factor = comp * .25; s.factor_random = comp * bagunca * .25; s.length_random = .5; ps.seed = semente
    s.root_radius = 1; s.tip_radius = .25; s.radius_scale = grosso; s.distribution = "RAND"; s.use_emit_random = True
    if filhos: s.child_type = "INTERPOLATED"; s.rendered_child_count = filhos; s.child_nbr = 1; s.roughness_2 = comp * bagunca; s.roughness_endpoint = comp * bagunca; s.clump_factor = .3
    if cacho: s.kink = "CURL"; s.kink_amplitude = cacho; s.kink_frequency = 3
    if onde: g = o.vertex_groups.new(name="onde"); g.add([v.index for v in o.data.vertices if onde(v.co)], 1, "REPLACE"); ps.vertex_group_density = "onde"
    if mat:
        if "cor" in mat: mat = fio(tuple(mat["cor"]), mat["var"] + .08, mat["molhado"], sombra)
        if mat.name not in [x.name for x in o.data.materials if x]: o.data.materials.append(mat)
        s.material = [x.name if x else "" for x in o.data.materials].index(mat.name) + 1
    return ps


# ---------- câmera e luz ----------
def camera(pos, alvo, lente=40, foco=None, abertura=0.0):
    """Cria ou move a câmera. foco: ponto nítido (padrão, o alvo); abertura: 0 = tudo nítido, 2.0 = fundo macio."""
    s = bpy.context.scene; c = s.camera
    if not c: c = liga(bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))); s.camera = c; c.rotation_mode = "QUATERNION"; c.data.clip_end = 900; c.data.clip_start = .02
    c.location = pos; c.rotation_quaternion = (V(alvo) - V(pos)).to_track_quat("-Z", "Y"); c.data.lens = lente
    c.data.dof.use_dof = abertura > 0
    if abertura: c.data.dof.focus_distance = (V(foco or alvo) - V(pos)).length; c.data.dof.aperture_fstop = abertura
    return c


def sol(direcao, forca, cor=(1, 1, 1), macio=2.0):
    """direcao = de onde a luz vem."""
    d = bpy.data.lights.new("sol", "SUN"); d.energy = forca; d.color = cor; d.angle = math.radians(macio); d.shadow_cascade_max_distance = 60; d.use_contact_shadow = True
    o = liga(bpy.data.objects.new("sol", d)); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (-V(direcao)).to_track_quat("-Z", "Y"); return o


def lampada(pos, forca, cor=(1, .6, .25), raio=.12, pai=None):
    d = bpy.data.lights.new("lampada", "POINT"); d.energy = forca; d.color = cor; d.shadow_soft_size = raio; d.shadow_buffer_clip_start = .03; o = bpy.data.objects.new("lampada", d); o.location = pos; return liga(o, pai)


def painel(pos, alvo, forca, tam=2.0, cor=(1, 1, 1), sombra=True):
    d = bpy.data.lights.new("painel", "AREA"); d.energy = forca; d.size = tam; d.color = cor; d.use_shadow = sombra; o = liga(bpy.data.objects.new("painel", d)); o.location = pos
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (V(alvo) - V(pos)).to_track_quat("-Z", "Y"); return o


# ---------- o laço ----------
def ossos():
    bpy.context.view_layer.update()
