"""Capi 3D: corpo, cabeça, gravata e orelhas renderizados em 3D de verdade (raymarching de SDF em C,
kit/capi3d/capi3d.c) como sprites em alta resolução, guardados em cache no disco e reaproveitados entre
episódios. O rosto (olhos de vinil, óculos, boca, sobrancelhas, bochechas) é desenhado por cima em vetor,
acompanhando o giro 3D da cabeça — assim as expressões e a boca sincronizada continuam livres.
"""
import os, math, hashlib, subprocess, random
import numpy as np, cv2
import cairocffi as cairo
import lib as L

DIR = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(DIR, "capi3d", "capi3d.c")
CACHE = os.path.expanduser("~/.cache/capi-fiscal/capi3d")
S_MASTER = 2.6                       # pixels por unidade nos sprites guardados (a Capi aparece com até ~1,2)
PASSO = 3                            # giros a cada 3 graus
YAWS = list(range(-24, 25, PASSO))
CORPO, CABECA, GRAVATA, ORELHA = 0, 1, 2, 3
BOX = {CORPO: (-185, 28, 185, 228), CABECA: (-195, -190, 195, 104), GRAVATA: (-84, 66, 84, 132), ORELHA: (-32, -36, 32, 36)}
_VER = hashlib.md5(open(SRC, "rb").read() + repr((S_MASTER, BOX)).encode()).hexdigest()[:10]
_MEM, _ESC = {}, {}
OK = None

# cores do vinil (combinam com o render)
PELO_ES, PELO, PELO_CL = L.hx("#93613F"), L.hx("#C98A5B"), L.hx("#E9B486")
OLHO = L.hx("#1A0F08")


def _binario():
    os.makedirs(CACHE, exist_ok=True)
    b = os.path.join(CACHE, "capi3d_" + _VER)
    if not os.path.exists(b):
        tmp = b + f".{os.getpid()}"
        subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-o", tmp, SRC, "-lm"], check=True)
        os.replace(tmp, b)
    return b


def disponivel():
    global OK
    if OK is None:
        try: _binario(); OK = True
        except Exception: OK = False
    return OK


def _master(parte, yaw):
    k = (parte, yaw)
    if k in _MEM: return _MEM[k]
    f = os.path.join(CACHE, f"{_VER}_{parte}_{yaw}.npy")
    if os.path.exists(f):
        a = np.load(f)
    else:
        x0, y0, x1, y1 = BOX[parte]; ss = 2
        out = subprocess.run([_binario(), str(parte), str(yaw), str(S_MASTER * ss), str(x0), str(y0), str(x1), str(y1)],
                             capture_output=True, check=True).stdout
        w, h = np.frombuffer(out[:8], np.int32)
        fl = np.frombuffer(out[8:], np.float32).reshape(h, w, 4)
        fl = cv2.resize(fl, (int(w) // ss, int(h) // ss), interpolation=cv2.INTER_AREA)   # antisserrilhado 2x2
        a = np.ascontiguousarray(np.clip(fl[..., [2, 1, 0, 3]] * 255 + 0.5, 0, 255).astype(np.uint8))  # BGRA premult.
        tmp = f + f".{os.getpid()}.npy"; np.save(tmp, a); os.replace(tmp, f)
    _MEM[k] = a
    return a


def preparar():
    """renderiza (uma vez) todos os sprites que faltam no cache."""
    if not disponivel(): return False
    for y in YAWS:
        for p in (CORPO, CABECA, GRAVATA): _master(p, y)
    _master(ORELHA, 0)
    return True


def _sprite(parte, yaw, q):
    k = (parte, yaw, q)
    if k in _ESC: return _ESC[k]
    a = _master(parte, yaw)
    if abs(q - S_MASTER) > 1e-3:
        w = max(1, int(round(a.shape[1] * q / S_MASTER))); h = max(1, int(round(a.shape[0] * q / S_MASTER)))
        a = np.ascontiguousarray(cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA if q < S_MASTER else cv2.INTER_LINEAR))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, a.shape[1], a.shape[0], data=a, stride=a.shape[1] * 4)
    if len(_ESC) > 400: _ESC.clear()
    _ESC[k] = (s, a)
    return _ESC[k]


def _escala(c):
    m = c.get_matrix()
    return math.sqrt(abs(m.xx * m.yy - m.xy * m.yx))


def _pinta(c, parte, yawf, alpha=1.0, dx=0.0, dy=0.0):
    """pinta a parte no espaço local atual, misturando os dois giros vizinhos."""
    d = _escala(c)
    q = min(S_MASTER, max(0.1, round(d * 20) / 20))
    yawf = max(YAWS[0], min(YAWS[-1], yawf))
    i0 = int(math.floor((yawf - YAWS[0]) / PASSO)); i0 = min(i0, len(YAWS) - 2)
    t = (yawf - YAWS[i0]) / PASSO
    x0, y0 = BOX[parte][0] + dx, BOX[parte][1] + dy
    for yaw, a in ((YAWS[i0], 1.0), (YAWS[i0 + 1], t)):
        if a <= 0.01: continue
        s, _ = _sprite(parte, yaw, q)
        c.save(); c.translate(x0, y0); c.scale(1 / q, 1 / q)
        c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD)
        c.paint_with_alpha(a * alpha); c.restore()


def _proj(x, z, th):
    """posição na tela e compressão horizontal de um detalhe do rosto (x, z no modelo) com giro th."""
    phi = math.atan2(x, z); R = math.hypot(x, z)
    k = math.cos(phi + th) / max(0.2, math.cos(phi))
    return R * math.sin(phi + th), max(0.0, k)


# ---------------- braços de vinil (vetor sombreado, sem contorno) ----------------
def braco(c, x0, y0, x1, y1, pata=True):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, col, ox, oy, a in ((52, PELO_ES, 1.5, 2, 1.0), (44, PELO, -2, -2.5, 1.0), (20, PELO_CL, -7, -8, 0.7), (5, (1, 1, 1), -10, -12, 0.4)):
        c.new_path(); c.move_to(x0 + ox, y0 + oy); c.line_to(x1 + ox * 0.6, y1 + oy * 0.6)
        c.set_line_width(w); c.set_source_rgba(*col, a); c.stroke()
    if pata: patinha(c, x0, y0, x1, y1)


def patinha(c, x0, y0, x1, y1, r=25):
    L.ball(c, x1, y1, r, PELO)
    Lg = math.hypot(x1 - x0, y1 - y0) or 1; dx, dy = (x1 - x0) / Lg, (y1 - y0) / Lg; nx, ny = -dy, dx
    c.set_source_rgba(*PELO_ES, 0.55); c.set_line_width(3); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        bx, by = x1 + dx * 9 + nx * k * 7, y1 + dy * 9 + ny * k * 7
        c.move_to(bx, by); c.line_to(bx + dx * 10, by + dy * 10); c.stroke()


# ---------------- rosto ----------------
def _olho(c, kind, side, lx, ly, gt, bl):
    """um olho de vinil centrado na origem."""
    if kind in ("dot", "small", "wide", "wink") and bl > 0.6:
        c.set_source_rgb(*OLHO); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(-15, 2); c.curve_to(-6, 9, 6, 9, 15, 2); c.stroke(); return
    k = kind
    if kind == "wink": k = "dot" if side < 0 else "arc"
    if k in ("dot", "small"):
        r = 19 if k == "dot" else 13
        c.save(); c.translate(lx, ly); c.scale(0.92, 1.06 * (1 - bl * 0.85))
        g = cairo.RadialGradient(-r * 0.2, r * 0.45, 1, 0, 0, r)
        g.add_color_stop_rgb(0, *L.hx("#5A3220")); g.add_color_stop_rgb(0.55, *L.hx("#2A170C")); g.add_color_stop_rgb(1, *OLHO)
        c.arc(0, 0, r, 0, 2 * math.pi); c.set_source(g); c.fill()
        c.arc(0, r * 0.55, r * 0.55, 0.15 * math.pi, 0.85 * math.pi); c.set_source_rgba(1, 0.72, 0.35, 0.55); c.set_line_width(2.2); c.stroke()
        c.save(); c.translate(r * 0.32, -r * 0.36); c.rotate(-0.5); c.scale(1.25, 0.95)
        c.arc(0, 0, r * 0.36, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
        c.arc(-r * 0.38, r * 0.3, r * 0.16, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
        c.arc(r * 0.05, -r * 0.62, r * 0.09, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
        c.restore()
    elif k == "wide":
        c.save(); c.scale(1, 1 - bl * 0.85)
        c.arc(0, 0, 23, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve()
        c.set_source_rgba(*OLHO, 0.8); c.set_line_width(2.5); c.stroke()
        c.arc(lx * 0.5, ly * 0.5, 9, 0, 2 * math.pi); c.set_source_rgb(*OLHO); c.fill()
        c.arc(lx * 0.5 + 3.5, ly * 0.5 - 3.5, 3, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        c.restore()
    elif k == "arc":
        c.set_source_rgb(*OLHO); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_sub_path(); c.arc(0, 8, 15, math.pi * 1.12, math.pi * 1.88); c.stroke()
    elif k == "xd":
        c.set_source_rgb(*OLHO); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(-side * 14, -11); c.line_to(side * 10, 0); c.line_to(-side * 14, 11); c.stroke()
    elif k == "star":
        pul = 1 + 0.15 * math.sin(gt * 10 + side)
        L._star(c, 0, 0, 24 * pul, 5, 0.48, gt * 1.5 * side)
        c.set_source(L._clay(c, -24, -24, 24, 24, L.hx("#FFD84A"), 0.5, 0.2)); c.fill_preserve()
        c.set_source_rgb(*OLHO); c.set_line_width(3); c.stroke()


def _rosto(c, E, mood, th, lx, ly, gt, lt, vis, talk, ajeita):
    bl = L._blink(gt)
    # bochechas
    blush = {"laugh": 1.0, "wink": 0.9, "angry": 0.9, "happy": 0.85, "star": 0.85}.get(mood, 0.7)
    bcol = L.mix(L.ROSA, L.ALERTA, 0.45) if mood == "angry" else L.hx("#FF8FA0")
    for s in (-1, 1):
        px, k = _proj(s * 84, 62, th)
        if k > 0.15: L.soft(c, px, -12, 30 * k, 17, bcol, 0.55 * blush)
    # narinas e boca no focinho
    for s in (-1, 1):
        px, k = _proj(s * 30, 112, th)
        if k > 0.15:
            c.save(); c.translate(px, 0); c.rotate(s * 0.35); c.scale(1.4 * k, 0.62); c.arc(0, 0, 9, 0, 2 * math.pi)
            c.set_source_rgba(*L.hx("#3A1E10"), 0.85); c.fill(); c.restore()
    pm, km = _proj(0, 108, th)
    c.save(); c.translate(pm, 2); c.scale(max(0.3, km) * 0.92, 0.92); L._mouth(c, E["mouth"], vis, gt); c.restore()
    # olhos + óculos finos
    ey = L.EYE_Y
    pos = []
    for s in (-1, 1):
        px, k = _proj(s * 50, 95, th); pos.append((px, k))
        if k > 0.12:
            c.save(); c.translate(px, ey); c.scale(k, 1); _olho(c, E["eyes"], s, lx, ly, gt, bl); c.restore()
    gdy = -6 * ajeita
    sweep = ((gt * 0.45) % 2.6 - 0.8) * 90
    for s, (px, k) in zip((-1, 1), pos):
        if k <= 0.12: continue
        c.save(); c.translate(px, ey + gdy); c.scale(k, 1)
        c.arc(0, 0, 34, 0, 2 * math.pi); c.set_source_rgba(1, 0.97, 0.9, 0.13); c.fill_preserve()
        c.save(); c.clip(); c.save(); c.translate(sweep, 0); c.rotate(0.6)
        c.rectangle(-8, -60, 10, 120); c.set_source_rgba(1, 1, 1, 0.3); c.fill(); c.restore(); c.restore()
        c.new_path(); c.arc(0, 0, 34, 0, 2 * math.pi); c.set_source_rgb(*L.hx("#2A1A10")); c.set_line_width(4.2); c.stroke()
        c.arc(0, 0, 34, math.pi * 1.05, math.pi * 1.5); c.set_source_rgba(1, 0.8, 0.45, 0.9); c.set_line_width(1.8); c.stroke()
        c.restore()
    (pa, ka), (pb, kb) = pos
    if ka > 0.12 and kb > 0.12:
        xa, xb = pa + 34 * ka, pb - 34 * kb
        c.new_path(); c.move_to(xa, ey - 4 + gdy); c.curve_to(xa + (xb - xa) * 0.3, ey - 12 + gdy, xa + (xb - xa) * 0.7, ey - 12 + gdy, xb, ey - 4 + gdy)
        c.set_source_rgb(*L.hx("#2A1A10")); c.set_line_width(4); c.stroke()
    # sobrancelhas
    lift = -4 * talk if mood in ("neutral", "happy") else 0
    if mood == "doubt": lift += math.sin(gt * 3) * 3
    c.set_source_rgb(*L.hx("#4A2A16")); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for s, (dy, ang), (px, k) in zip((-1, 1), E["br"], pos):
        if k <= 0.12: continue
        c.save(); c.translate(px, ey - 50 + dy + lift); c.scale(k, 1); c.rotate(-s * ang)
        c.new_path(); c.move_to(-15, 3); c.curve_to(-5, -4, 5, -4, 15, 3); c.stroke(); c.restore()
    L._fx_head(c, E["fx"], gt, lt)


def desenha(c, cx, cy, sc, gt, mood="neutral", shake=0.0, arms_up=False, wave=False,
            look=(-1.0, -0.6), talk=None, prop=None, hop=False, react=0.0):
    CUR = L.CUR
    lt = CUR["lt"]
    entra = CUR["scene"] > 0 or lt < 1
    q = L.prog(lt, 0.02, 0.62) if entra else 1.0
    if q <= 0: return
    ent = 0.55 + 0.45 * L.eb(q)
    jump = math.sin(math.pi * q) * 120 if q < 1 else 0.0
    land = math.sin(math.pi * L.clamp((lt - 0.62) / 0.22)) if (entra and 0.62 < lt < 0.84) else 0.0
    E = L.EXPR.get(mood, L.EXPR["neutral"])
    if talk is None: vis = L.viseme_at(gt); talk = L.talk_at(gt)
    else: vis = 0 if talk < 0.12 else (1 if talk < 0.45 else 2)
    att = L.clamp(1.3 - (lt - CUR["last_evt"])) if CUR["last_evt"] > -1 else 0.0
    sacc = random.Random(int(gt / 1.7)).uniform(-1, 1)
    lx = look[0] * 6 * att + sacc * 3 * (1 - att); ly = look[1] * 5 * att
    if mood == "think": lx, ly = 5, -7
    if mood == "doubt": lx, ly = -6, -5
    # giro 3D: olha para o texto quando algo entra, balança devagar, e gira ao chegar pulando
    yaw = look[0] * 16 * L.eo(att) + math.sin(gt * 0.55) * 6
    if q < 1: yaw += 24 * math.sin(2 * math.pi * q) * (1 - q)
    th = math.radians(yaw)
    bob = math.sin(gt * 2 * math.pi * 0.7)
    lift = 0.0; sy = 1 - bob * 0.016
    if hop:
        ph = (gt * 1.5) % 1.0; hh = 4 * ph * (1 - ph)
        lift = 75 * hh; sy = 0.88 + 0.2 * hh
    sx = 1 / math.sqrt(max(0.5, sy))
    shk = math.sin(gt * 60) * 10 * shake
    pop_s = 1 + 0.08 * math.sin(L.clamp(react) * math.pi)
    c.save()
    c.translate(cx + shk, cy); c.scale(sc * ent * pop_s, sc * ent * pop_s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    k = 1 - L.clamp((lift + jump) / 240) * 0.6
    L.soft(c, 0, 216, 165 * k, 30 * k, (0.2, 0.1, 0.03), 0.34 * k)
    L.soft(c, 0, 216, 100 * k, 14 * k, (0.15, 0.07, 0.02), 0.3 * k)
    c.translate(0, -lift - jump)
    sway = math.sin(gt * 0.9) * 0.025
    c.translate(0, 212); c.rotate(sway)
    c.scale((sx if hop else 1 + bob * 0.016) * (1 + 0.1 * land), sy * (1 - 0.14 * land)); c.translate(0, -212)
    livre = not (wave or arms_up or prop)
    tg = gt % 7.3; ajeita = math.sin(math.pi * L.clamp((tg - 6.2) / 0.9)) if (livre and tg > 6.2) else 0.0
    sh = math.sin(th) * 95           # deslocamento lateral da frente do corpo com o giro
    # braços de trás
    if wave:
        a = math.sin(gt * 2 * math.pi * 2.2) * 0.5
        braco(c, -100, 112, -138, 176)
        braco(c, 100, 104, 100 + math.cos(-0.75 + a) * 118, 104 + math.sin(-0.75 + a) * 118)
    elif arms_up:
        f = math.sin(gt * 2 * math.pi * 1.6) * 10
        braco(c, -96, 108, -168, 18 + f); braco(c, 96, 108, 168, 18 - f)
    elif prop == "point":
        braco(c, 102, 112, 140, 178)
    elif prop == "nota":
        braco(c, -102, 112, -140, 178)
    elif prop != "calc":
        if ajeita <= 0: braco(c, -102, 112, -140, 178)
        braco(c, 102, 112, 140, 178)
    # corpo 3D
    _pinta(c, CORPO, yaw)
    L.soft(c, sh * 0.3, 66, 118, 26, (0.25, 0.12, 0.04), 0.42)      # sombra da cabeça no corpo
    # cabeça (inclina em volta do pescoço; orelhas com atraso)
    tilt = E["tilt"] + math.sin(gt * 0.8) * 0.025 + look[0] * att * 0.04
    if mood == "laugh": tilt += math.sin(gt * 16) * 0.05
    c.save(); c.translate(lx * 0.4 + sh * 0.12, 70 + math.sin(gt * 2 * math.pi * 0.7 - 0.6) * 2.5); c.rotate(tilt); c.translate(0, -70)
    if mood == "laugh": c.translate(0, -abs(math.sin(gt * 16)) * 6)
    lag = math.sin(gt * 2 * math.pi * 0.7 - 1.1) * 0.08 + (math.cos(math.pi * q) * 0.35 if q < 1 else 0) + land * 0.25
    if hop: lag += math.cos(((gt * 1.5) % 1.0) * 2 * math.pi) * 0.18
    wig = math.sin(gt * 2 * math.pi * 0.35) ** 20 * 0.3 + lag
    if mood in ("shock", "eita"): wig = 0.25 + math.sin(gt * 30) * 0.06
    for s in (-1, 1):
        ex, _ = _proj(s * 106, -6, th)
        c.save(); c.translate(ex, -132); c.rotate(s * (0.42 + wig))
        _pinta(c, ORELHA, 0); c.restore()
    _pinta(c, CABECA, yaw)
    # topete (três tufinhos que balançam com atraso)
    pt, _ = _proj(0, 40, th)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k_, (dx, h) in enumerate(((-12, 20), (0, 28), (12, 20))):
        a_ = -math.pi / 2 + dx * 0.025 + lag * (1.1 + 0.3 * k_) + math.sin(gt * 3 + k_) * 0.05
        x0 = pt + dx
        c.move_to(x0, -152); c.curve_to(x0, -152 - h * 0.5, x0 + math.cos(a_) * h * 0.6, -152 + math.sin(a_) * h * 0.6,
                                        x0 + math.cos(a_) * h, -152 + math.sin(a_) * h)
        c.set_source_rgb(*L.hx("#6B4027")); c.set_line_width(7); c.stroke_preserve()
        c.set_source_rgba(*PELO_CL, 0.5); c.set_line_width(2.5); c.stroke()
    _rosto(c, E, mood, th, lx, ly, gt, lt, vis, talk, ajeita)
    c.restore()
    # gravata 3D
    _pinta(c, GRAVATA, yaw)
    # braços da frente e objetos
    if ajeita > 0:
        ex, ey = -140 + (-112 + 140) * ajeita, 178 + (-80 - 178) * ajeita
        braco(c, -114, 112, ex, ey)
    if prop == "point":
        jab = att * math.sin(L.clamp(lt - CUR["last_evt"]) * math.pi) * 14
        ex, ey = -212 - jab, 12 - jab * 0.5
        braco(c, -98, 108, ex, ey, pata=False)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(ex, ey); c.line_to(ex - 32, ey - 21); c.set_line_width(14); c.set_source_rgb(*PELO_ES); c.stroke()
        c.move_to(ex - 1, ey - 2); c.line_to(ex - 32, ey - 22); c.set_line_width(8); c.set_source_rgb(*PELO); c.stroke()
        patinha(c, ex + 34, ey + 22, ex, ey)
    elif prop == "calc":
        L._calc(c, gt)
        tap = abs(math.sin(gt * 11)) * 6
        braco(c, -106, 114, -80, 196); braco(c, 106, 114, 80, 186 - tap)
    elif prop == "nota":
        L._nota(c, gt)
        braco(c, 98, 102, 172, -20 + math.sin(gt * 2.2) * 6)
    if mood in ("star",) or arms_up:
        for k_, (px, py, rr) in enumerate([(-190, -170, 20), (185, -150, 16), (150, -255, 12), (-150, -265, 11)]):
            tw_ = 0.5 + 0.5 * math.sin(gt * 7 + k_ * 1.7)
            L._sparkle(c, px, py, rr * (0.5 + 0.7 * tw_), 0.4 + 0.6 * tw_)
    c.restore()
