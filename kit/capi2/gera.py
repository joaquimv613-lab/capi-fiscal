"""Gera os sprites da Capi 2.0 a partir do modelo do Blender (só precisa rodar de novo se o modelo mudar).

uso: pip install bpy; python3 kit/capi2/gera.py /caminho/capi.blend [estado ...]
O capi.blend NÃO fica no repositório (que é público): está na página "Capi 3D" do Joaquim, em kit/modelo/.
saída: kit/capi2/sprites/<nome>.webp (corpo inteiro), <nome>_b.webp (tira com as bocas), <nome>_p.webp (olhos
fechados, para piscar) e kit/capi2/sprites.json (posição de cada recorte).
"""
import bpy, json, math, os, re, sys, time
from mathutils import Vector, Quaternion, Matrix
GRUPO = re.compile(r"^(olhos_|sobr_|boca_|fx_|obj_|mao_)")
def abre(blend, res=1080, amostras=24, motor="CYCLES", mundo=(1.0,0.93,0.86,0.55), luzes=None, view="Standard"):
    bpy.ops.wm.open_mainfile(filepath=blend, load_ui=False, use_scripts=False)
    sc = bpy.context.scene
    sc.render.engine = motor; sc.render.film_transparent = True
    sc.render.resolution_x = sc.render.resolution_y = res; sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = view; sc.view_settings.look = "None"; sc.view_settings.exposure = -0.234
    if motor == "CYCLES":
        cy = sc.cycles; cy.device = "CPU"; cy.samples = amostras; cy.use_denoising = True; cy.max_bounces = 4
        cy.transparent_max_bounces = 8; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.03
        sc.render.use_persistent_data = True
    w = bpy.data.worlds.new("m"); sc.world = w
    try: w.use_nodes = True
    except Exception: pass
    bg = w.node_tree.nodes.get("Background"); bg.inputs[0].default_value = (*mundo[:3], 1); bg.inputs[1].default_value = mundo[3]
    # luzes: posição (x, y para trás, z para cima), cor, força, tamanho angular
    for p, cor, f, ang in (luzes or [((-4,-8,6),(1,.93,.84),2.35,.6), ((6,-5,2.5),(.86,.91,1),.55,.8), ((3.5,5,4),(1,.75,.45),1.6,.4)]):
        l = bpy.data.lights.new("l", "SUN"); l.color = cor; l.energy = f; l.angle = ang
        o = bpy.data.objects.new("l", l); sc.collection.objects.link(o); o.rotation_euler = (-Vector(p)).to_track_quat("-Z", "Y").to_euler()
    cam = bpy.data.cameras.new("c"); cam.angle = math.radians(24); co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
    d = 2.52 / math.tan(math.radians(12)); alvo = Vector((0, 0, 2.13)); co.location = Vector((0, -d, 2.1 + d*0.03))
    co.rotation_euler = (alvo - co.location).to_track_quat("-Z", "Y").to_euler()
    return sc
def estado(st, quadro=1, boca=None, olhos=None, fx=True, acena=0.0, giro=0.0):
    arm = bpy.data.objects["Capi"]
    act = bpy.data.actions[st["pose"]]; ad = arm.animation_data or arm.animation_data_create()
    ad.action = act; ad.action_slot = act.slots[0]
    ad.use_nla = False
    bpy.context.scene.frame_set(int(quadro) + 5); bpy.context.scene.frame_set(int(quadro), subframe=quadro - int(quadro))
    bpy.context.view_layer.update()
    # inclinação da cabeça (na página: gira o osso em -Z e X)
    pb = arm.pose.bones["head"]
    pose = {b.name: b.matrix_basis.copy() for b in arm.pose.bones}
    ad.use_nla = False; ad.action = None                                   # congela a pose: senão a animação volta na hora do render
    for b in arm.pose.bones: b.matrix_basis = pose[b.name]
    base = pose["head"]
    pb.matrix_basis = base @ Quaternion((0,0,1), -st["tilt"]).to_matrix().to_4x4() @ Quaternion((1,0,0), st["nod"] + acena).to_matrix().to_4x4()
    arm.rotation_euler = (0, 0, giro)
    on = {"olhos_" + (olhos or st["eyes"]), "sobr_" + st["brows"], "boca_" + (boca or st["mouth"])}
    if fx: on |= {"fx_" + f for f in st["fx"]}
    on |= {"obj_" + o for o in st["obj"]}
    for lado, m in zip("LR", st["hands"]): on |= {f"mao_{m}_{lado}", f"mao_{m}_riscos_{lado}"}
    for o in bpy.data.objects:
        if o.type != "MESH": continue
        if o.name == "colete": o.hide_render = not st["vest"]
        elif GRUPO.match(o.name): o.hide_render = o.name not in on
    bpy.context.view_layer.update()
def render(path, borda=None):
    r = bpy.context.scene.render; r.use_border = borda is not None; r.use_crop_to_border = borda is not None
    if borda: r.border_min_x, r.border_min_y, r.border_max_x, r.border_max_y = borda
    r.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True); return time.time() - t

RES = 800
BOCAS = ["a", "e", "i", "o", "u", "mbp", "fv", "w", "sorriso"]
PISCA = {"abertos", "arregalados", "brilhando", "lado", "pensando", "meio", "bravos", "tristes"}

def caixa(nomes, m=10):
    """retângulo na imagem (x0, y0, x1, y1 em px, y para baixo) que cobre os objetos na pose atual."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get(); xs, ys = [], []
    for n in nomes:
        o = bpy.data.objects[n].evaluated_get(dg); me = o.to_mesh()
        for v in me.vertices:
            p = world_to_camera_view(sc, sc.camera, o.matrix_world @ v.co); xs.append(p.x); ys.append(1 - p.y)
        o.to_mesh_clear()
    f = lambda v: max(0, min(RES, int(v)))
    return f(min(xs) * RES - m), f(min(ys) * RES - m), f(max(xs) * RES + m + 1), f(max(ys) * RES + m + 1)

def borda(cx): return cx[0] / RES, 1 - cx[3] / RES, cx[2] / RES, 1 - cx[1] / RES

def main():
    from PIL import Image
    aqui = os.path.dirname(os.path.abspath(__file__)); out = aqui + "/sprites"; os.makedirs(out, exist_ok=True)
    st = json.load(open(aqui + "/estados.json")); mj = aqui + "/sprites.json"
    meta = json.load(open(mj)) if os.path.exists(mj) else {}
    abre(sys.argv[1], res=RES, amostras=20)
    tmp = os.path.join(os.environ.get("TMPDIR", "/tmp"), "_capi2.png")
    def foto(cx=None):
        render(tmp, borda(cx) if cx else None); im = Image.open(tmp).convert("RGBA"); im.load()
        if cx: im = im.resize((cx[2] - cx[0], cx[3] - cx[1])) if im.size != (cx[2] - cx[0], cx[3] - cx[1]) else im
        return im
    def salva(im, nome): im.save(f"{out}/{nome}.webp", quality=92, method=6, exact=False)
    lista = []
    for k in st:
        if k in ("tchau", "comemora"):
            a, b = bpy.data.actions[st[k]["pose"]].frame_range
            lista += [(f"{k}_{i}", k, a + (b - a) * i / 7) for i in range(7)]
        else: lista.append((k, k, 1))
    quero = sys.argv[2:]
    for nome, k, q in lista:
        if (quero and k not in quero) or (not quero and nome in meta): continue
        t = time.time(); e = st[k]; estado(e, q)
        im = foto(); salva(im, nome); m = {}
        cx = caixa(["boca_" + b for b in BOCAS + [e["mouth"]]]); tira = Image.new("RGBA", ((cx[2] - cx[0]) * len(BOCAS), cx[3] - cx[1]))
        for j, b in enumerate(BOCAS):
            estado(e, q, boca=b); tira.paste(foto(cx), (j * (cx[2] - cx[0]), 0))
        salva(tira, nome + "_b"); m["boca"] = cx
        if e["eyes"] in PISCA:
            cx = caixa(["olhos_fechados", "olhos_" + e["eyes"]]); estado(e, q, olhos="fechados"); salva(foto(cx), nome + "_p"); m["pisca"] = cx
        meta[nome] = m; json.dump(meta, open(mj, "w")); print("OK", nome, round(time.time() - t, 1), flush=True)
    if not quero or "giro" in quero:
        for i in range(24):
            n = f"giro_{i:02d}"
            if n in meta and not quero: continue
            estado(st["normal"], 1, boca="sorriso", giro=2 * math.pi * i / 24); salva(foto(), n); meta[n] = {}
            json.dump(meta, open(mj, "w")); print("OK", n, flush=True)

if __name__ == "__main__": main()
