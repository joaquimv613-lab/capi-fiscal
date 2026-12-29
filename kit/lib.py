import json, math, subprocess, sys, os, random
import numpy as np
import cv2
import cairocffi as cairo

W, H, FPS = 1080, 1920, 30
FY = 1610          # linha do chão espelhado (estúdio 3D): a Capi pisa aqui e tudo acima reflete abaixo

# ---------------- PALETA DA SÉRIE ----------------
# Cada cor tem um papel fixo, igual em todos os episódios.
def hx(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
# Paleta "creme e âmbar" (escolhida pelo Joaquim em 27/12/2026)
PAPEL    = hx("#FBF4EA")   # fundo creme
TINTA    = hx("#23180F")   # texto principal (marrom-café escuro)
CINZA    = hx("#7A6A5A")   # texto de apoio
DESTAQUE = hx("#FFB547")   # cor da marca / palavra-chave (âmbar)
LIMAO    = DESTAQUE        # apelido antigo (o JSON ainda aceita "limao")
IMPOSTO  = hx("#B8400F")   # tudo que é imposto (terracota escuro, bem diferente do âmbar)
CREDITO  = hx("#2E9E6A")   # crédito / jeito certo
ALERTA   = hx("#C81D25")   # erro / cuidado
BRANCO   = (1, 1, 1)
ROSA     = hx("#FF9EB0")
AZUL     = hx("#F28FAD")   # confete (rosa)
GOTA     = hx("#7FB2FF")   # suor/lágrima da Capi
CAPI_CL = hx("#C98E5E"); CAPI_MD = hx("#A96C40"); CAPI_ES = hx("#7E4B2A"); CAPI_LN = hx("#3A2414")
CAPI_BR = hx("#E8C39A"); CAPI_FO = hx("#93603B")
# nomes antigos (cenas)
BG, INK, GRAY, LIME, ORANGE, GREEN, RED, WHITE, PINK = PAPEL, TINTA, CINZA, LIMAO, IMPOSTO, CREDITO, ALERTA, BRANCO, ROSA


def lit(col, k):
    """k>0 clareia (rumo ao branco), k<0 escurece."""
    if k >= 0: return tuple(v + (1 - v) * k for v in col)
    return tuple(v * (1 + k) for v in col)

def mix(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))
def escura(col): return 0.3 * col[0] + 0.59 * col[1] + 0.11 * col[2] < 0.35

# ---------------- estado de render ----------------
CUR = {"start": 0.0, "lt": 0.0, "scene": 0, "last_evt": -9.0, "cam": (0.0, 0.0)}
EVENTS = []; _EVK = set()
def log(kind, t0):
    if t0 > CUR["last_evt"]: CUR["last_evt"] = t0     # a Capi olha para o que acabou de aparecer
    key = (CUR["scene"], kind, round(t0, 2))
    if key in _EVK: return
    _EVK.add(key); EVENTS.append((CUR["start"] + t0, kind))

def clamp(x, a=0, b=1): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eb(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def prog(lt, t0, d=0.35): return clamp((lt - t0) / d)

def rrect(c, x, y, w, h, r):
    r = max(0.01, min(r, w / 2, h / 2))
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()

def _vgrad(y0, y1, stops, a=1.0):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for p, col in stops: g.add_color_stop_rgba(p, *col, a)
    return g

def soft(c, x, y, rx, ry, col, a, rot=0.0):
    """mancha suave (luz, sombra, brilho) em forma de elipse."""
    if a <= 0 or rx <= 0 or ry <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(0.55, *col, a * 0.45); g.add_color_stop_rgba(1, *col, 0)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source(g); c.fill(); c.restore()

def glint(c, x, y, rx, ry, rot=0.0, a=0.6):
    soft(c, x, y, rx, ry, (1, 1, 1), a, rot)

def shadow(c, x, y, w, h, r, a=1.0):
    """sombra ambiente larga + sombra de contato (dá a sensação de que o card flutua)."""
    for i in range(8):
        e = 4 + i * 9
        rrect(c, x - e / 2, y + 12 + i * 6 - e / 2, w + e, h + e, r + e / 2)
        c.set_source_rgba(0, 0, 0, (0.026 - i * 0.0026) * a); c.fill()

def card(c, x, y, w, h, r=44, fill=WHITE, a=1.0, depth=14):
    """card com espessura (bloco 3D), face com luz de cima e fio de brilho na borda."""
    shadow(c, x, y + depth * 0.6, w, h, r, a)
    rrect(c, x, y + depth, w, h, r); c.set_source_rgba(*lit(fill, -0.2), a); c.fill()
    rrect(c, x, y + depth * 0.5, w, h, r); c.set_source_rgba(*lit(fill, -0.1), a); c.fill()
    rrect(c, x, y, w, h, r)
    c.set_source(_vgrad(y, y + h, [(0, lit(fill, 0.6)), (0.4, fill), (1, lit(fill, -0.05))], a)); c.fill()
    rrect(c, x + 2, y + 2, w - 4, h - 4, r - 2)
    g = cairo.LinearGradient(0, y, 0, y + min(h, 140))
    g.add_color_stop_rgba(0, 1, 1, 1, 0.95 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_line_width(3); c.set_source(g); c.stroke()

def ball(c, x, y, r, col, outline=None, lw=6):
    """bolinha 3D (esfera com luz de cima à esquerda e brilho especular)."""
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.4, r * 0.05, x, y, r * 1.05)
    g.add_color_stop_rgb(0, *lit(col, 0.5)); g.add_color_stop_rgb(0.55, *col); g.add_color_stop_rgb(1, *lit(col, -0.35))
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g)
    if outline:
        c.fill_preserve(); c.set_source_rgb(*outline); c.set_line_width(lw); c.stroke()
    else: c.fill()
    glint(c, x - r * 0.33, y - r * 0.42, r * 0.36, r * 0.22, -0.6, 0.75)

def font(c, weight, size):
    c.select_font_face({"black": "Inter Black", "xb": "Inter ExtraBold", "sb": "Inter SemiBold"}[weight])
    c.set_font_size(size)
def tw(c, s): return c.text_extents(s)[4]

def text(c, s, x, y, size, col=INK, weight="black", anchor="l", a=1.0, depth=None):
    """texto; a partir de 80 px ganha profundidade (sombra suave ou extrusão 3D nas cores)."""
    font(c, weight, size); w = tw(c, s)
    if anchor == "c": x -= w / 2
    elif anchor == "r": x -= w
    if depth is None: depth = size >= 80 and col != BRANCO
    if depth and a > 0:
        if escura(col):
            for dy, al in ((size * 0.035, 0.10), (size * 0.08, 0.05)):
                c.move_to(x + dy * 0.3, y + dy); c.set_source_rgba(0, 0, 0, al * a); c.show_text(s)
        else:
            n = max(3, int(size * 0.045))
            c.move_to(x + n * 0.4, y + n + size * 0.04); c.set_source_rgba(0, 0, 0, 0.10 * a); c.show_text(s)
            dc = lit(col, -0.38)
            for k in range(n, 0, -1):
                c.move_to(x + k * 0.4, y + k); c.set_source_rgba(*dc, a); c.show_text(s)
    c.move_to(x, y); c.set_source_rgba(*col, a); c.show_text(s); c.new_path()
    return x, w

def pop(c, lt, t0, cx, cy, fn, d=0.4):
    p = prog(lt, t0, d)
    if p <= 0: return
    log("pop", t0)
    s = 0.6 + 0.4 * eb(p)
    c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
    c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(eo(p * 1.6))
    c.restore()

_LAYER = {}
def _layer():
    if not _LAYER:
        sfc = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        _LAYER.update(s=sfc, c=cairo.Context(sfc), a=_np(sfc))
    return _LAYER["s"], _LAYER["c"], _LAYER["a"]

def _proj(corners, cx, cy, th, axis, f=1500.0):
    out = []
    ct, st = math.cos(th), math.sin(th)
    for X, Y in corners:
        if axis == "y": x, y, z = X * ct, Y, X * st
        else: x, y, z = X, Y * ct, -Y * st
        k = f / (f + z); out.append((cx + x * k, cy + y * k))
    return out

def flip(c, lt, t0, fn, axis="y", d=0.6):
    """o elemento entra girando em 3D como uma carta (camada à parte + warpPerspective)."""
    p = prog(lt, t0, d)
    if p <= 0: return
    log("tick", t0)
    if p >= 1: fn(); return
    c.push_group(); fn(); pat = c.pop_group()
    sfc, lc, a = _layer()
    a.fill(0); sfc.mark_dirty()
    lc.set_matrix(c.get_matrix()); lc.set_source(pat); lc.paint(); sfc.flush()
    x, y, w, h = cv2.boundingRect(np.ascontiguousarray(a[..., 3]))
    if w < 2 or h < 2: return
    x0, y0 = max(0, x - 4), max(0, y - 4); x1, y1 = min(W, x + w + 4), min(H, y + h + 4)
    crop = a[y0:y1, x0:x1]; cw, ch = x1 - x0, y1 - y0
    sgn = 1 if int(t0 * 100) % 2 == 0 else -1
    th = math.radians(88) * (1 - p) ** 2 * math.cos(p * math.pi * 1.3) * sgn   # gira e balança um pouco
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    dst = _proj([(-cw / 2, -ch / 2), (cw / 2, -ch / 2), (cw / 2, ch / 2), (-cw / 2, ch / 2)], cx, cy, th, axis)
    dx0 = int(math.floor(min(q[0] for q in dst))) - 1; dy0 = int(math.floor(min(q[1] for q in dst))) - 1
    dw = int(math.ceil(max(q[0] for q in dst))) - dx0 + 2; dh = int(math.ceil(max(q[1] for q in dst))) - dy0 + 2
    src = np.float32([[0, 0], [cw, 0], [cw, ch], [0, ch]])
    M = cv2.getPerspectiveTransform(src, np.float32([[q[0] - dx0, q[1] - dy0] for q in dst]))
    out = cv2.warpPerspective(crop, M, (dw, dh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    k = 0.7 + 0.3 * abs(math.cos(th))                  # a face fica mais escura quando está de lado
    out = np.ascontiguousarray(cv2.multiply(out, (k, k, k, 1.0)))
    rs = cairo.ImageSurface(cairo.FORMAT_ARGB32, dw, dh, data=out, stride=dw * 4)
    c.save(); c.identity_matrix(); c.set_source_surface(rs, dx0, dy0); c.paint_with_alpha(eo(p * 2.5)); c.restore()

def slide(c, lt, t0, fn, dy=60, d=0.45, giro=None):
    """entra subindo e "vindo da profundidade"; com giro="y" ou "x" entra girando em 3D."""
    if giro: return flip(c, lt, t0, fn, giro, max(d, 0.75))
    p = prog(lt, t0, d)
    if p <= 0: return
    log("tick", t0)
    c.save(); c.translate(0, dy * (1 - eo(p)))
    if p < 1:
        s = 0.94 + 0.06 * eo(p)
        c.translate(W / 2, H * 0.45); c.scale(s, s); c.translate(-W / 2, -H * 0.45)
    c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(eo(p * 1.4))
    c.restore()

CONF_COLS = [DESTAQUE, IMPOSTO, CREDITO, TINTA, AZUL]
def confetti(c, lt, t0, x, y, n=16):
    age = lt - t0
    if age < 0 or age > 1.1: return
    rnd = random.Random(int(t0 * 1000) + int(x))
    for k in range(n):
        ang = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05)
        sp = rnd.uniform(500, 1100)
        px = x + math.cos(ang) * sp * age
        py = y + math.sin(ang) * sp * age + 1400 * age * age
        a = clamp(1 - age / 1.1)
        rot = rnd.uniform(0, 6) + age * rnd.uniform(-9, 9)
        c.save(); c.translate(px, py); c.rotate(rot)
        s = rnd.uniform(12, 22)
        # papelzinho girando em 3D: a largura "vira" com o tempo
        fl = abs(math.cos(age * rnd.uniform(6, 14) + k))
        c.scale(1, 0.25 + 0.75 * fl)
        col = CONF_COLS[k % len(CONF_COLS)]
        rrect(c, -s / 2, -s / 4, s, s / 2, 4)
        c.set_source_rgba(*lit(col, 0.25 * fl - 0.1), a); c.fill(); c.restore()

def highlight_word(c, lt, t0, s, x, y, size, col=INK, hl=LIME, weight="black", anchor="l", burst=True):
    font(c, weight, size); w = tw(c, s)
    if anchor == "c": x -= w / 2
    p = eo(prog(lt, t0, 0.35))
    if p > 0:
        log("ding", t0)
        pad = size * 0.12
        bx, by, bw, bh = x - pad, y - size * 0.78, (w + 2 * pad) * p, size * 0.98
        soft(c, bx + bw / 2, by + bh / 2, bw * 0.72, bh * 1.5, hl, 0.32 * p)       # luz (glow)
        d = max(5, size * 0.075)
        rrect(c, bx, by + d, bw, bh, 14); c.set_source_rgb(*lit(hl, -0.3)); c.fill()  # espessura
        rrect(c, bx, by, bw, bh, 14)
        c.set_source(_vgrad(by, by + bh, [(0, lit(hl, 0.35)), (0.45, hl), (1, lit(hl, -0.06))])); c.fill()
        if bw > 40:
            rrect(c, bx + 8, by + 5, bw - 16, bh * 0.22, 8)
            g = cairo.LinearGradient(0, by + 4, 0, by + 4 + bh * 0.25)
            g.add_color_stop_rgba(0, 1, 1, 1, 0.45); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.set_source(g); c.fill()
    text(c, s, x, y, size, col, weight, depth=size >= 80 and escura(col))
    if burst and p > 0: FX.append((confetti, (lt, t0 + 0.12, x + w + 10, y - size * 0.4)))

FX = []  # efeitos desenhados por cima, no fim do quadro

def pill(c, s, x, y, size=34, bg=INK, fg=WHITE, anchor="l", a=1.0):
    """etiqueta em forma de botão 3D (com espessura e brilho)."""
    font(c, "xb", size)
    w = tw(c, s); ph = size * 1.9; pw = w + size * 1.4
    if anchor == "c": x -= pw / 2
    d = max(3, size * 0.14)
    rrect(c, x, y + d + 3, pw, ph, ph / 2); c.set_source_rgba(0, 0, 0, 0.10 * a); c.fill()
    rrect(c, x, y + d, pw, ph, ph / 2); c.set_source_rgba(*lit(bg, -0.35), a); c.fill()
    rrect(c, x, y, pw, ph, ph / 2)
    c.set_source(_vgrad(y, y + ph, [(0, lit(bg, 0.28 if escura(bg) else 0.35)), (0.55, bg), (1, lit(bg, -0.05))], a)); c.fill()
    font(c, "xb", size)
    c.move_to(x + size * 0.7, y + ph / 2 + size * 0.36); c.set_source_rgba(*fg, a); c.show_text(s); c.new_path()
    return pw, ph

# ---------------- voz -> boca (sincronia labial) ----------------
_TALK = {"env": None, "vis": None}
def _load_talk():
    """Lê o narr.wav da pasta atual: volume por quadro e formato de boca (0 fechada, 1 meio, 2 aberta, 3 "o")."""
    if _TALK["env"] is not None: return
    _TALK["env"] = np.zeros(1, np.float32); _TALK["vis"] = np.zeros(1, np.int8)
    try:
        import soundfile as sf
        v, sr = sf.read("narr.wav", dtype="float32")
        if v.ndim > 1: v = v.mean(axis=1)
        hop = sr / FPS; n = int(len(v) / hop) + 1
        e = np.zeros(n, np.float32); cen = np.zeros(n, np.float32)
        win = 1024; han = np.hanning(win).astype(np.float32); fr = np.fft.rfftfreq(win, 1 / sr)
        for i in range(n):
            a = v[int(i * hop): int(i * hop + hop * 1.3)]
            if len(a): e[i] = math.sqrt(float(np.mean(a * a)) + 1e-12)
            seg = v[int(i * hop): int(i * hop) + win]
            if len(seg) == win:
                sp = np.abs(np.fft.rfft(seg * han)); cen[i] = float((sp * fr).sum() / (sp.sum() + 1e-9))
        ref = np.percentile(e[e > 1e-4], 95) if np.any(e > 1e-4) else 1.0
        db = 20 * np.log10(e / ref + 1e-9)
        o = np.clip((db + 30) / 24, 0, 1)
        sm = np.zeros_like(o)
        for i in range(n):  # abre rápido, fecha um pouco mais devagar
            sm[i] = o[i] if i == 0 or o[i] > sm[i - 1] else sm[i - 1] * 0.45 + o[i] * 0.55
        voz = sm > 0.15
        cth = np.percentile(cen[voz], 30) if voz.any() else 0
        # sílabas: volume do quadro comparado com a média dos ~0,3 s em volta
        dbs = np.where(voz, db, -60.0).astype(np.float32)
        lenta = np.convolve(dbs, np.ones(9, np.float32) / 9, mode="same")
        dlt = dbs - lenta
        vis = np.zeros(n, np.int8)
        vis[voz] = 2
        vis[voz & (dlt < -1.2)] = 1                 # meio aberta (vale entre sílabas)
        vis[voz & (dlt < -4.5)] = 0                 # fecha (m, p, b, pausas curtas)
        vis[voz & (dlt >= -1.2) & (cen < cth)] = 3  # som mais grave/fechado (o, u) = boca em "o"
        out = np.zeros(n, np.int8); last, age = 0, 9
        for i in range(n):                          # segura cada formato 2 quadros (sem tremedeira)
            if vis[i] != last and age >= 2: last, age = vis[i], 0
            else: age += 1
            out[i] = last
        _TALK["env"] = sm; _TALK["vis"] = out
    except Exception:
        pass

def talk_at(gt):
    """abertura da boca (0..1) no instante gt."""
    _load_talk(); e = _TALK["env"]; i = int(round(gt * FPS))
    return float(e[i]) if 0 <= i < len(e) else 0.0

def viseme_at(gt):
    """formato da boca no instante gt: 0 fechada, 1 meio aberta, 2 aberta, 3 "o"."""
    _load_talk(); v = _TALK["vis"]; i = int(round(gt * FPS))
    return int(v[i]) if 0 <= i < len(v) else 0

# ---------------- MASCOTE: CAPI, a capivara contadora (estilo massinha 3D) ----------------
# Expressões (rosto): neutral, happy, shock, think, laugh, wink, eita, star, angry, doubt
# Gestos/objetos: wave (tchau), arms_up (+hop = pulinho), prop="point" | "calc" | "nota"
EXPR = {
    #          sobrancelhas (dy, ângulo) esq/dir     olhos     boca       extra      inclinação
    "neutral": dict(br=((0, 0.0), (0, 0.0)),      eyes="dot",  mouth="w",       fx=None,    tilt=0.0),
    "happy":   dict(br=((-8, -0.15), (-8, -0.15)), eyes="arc",  mouth="smile",   fx=None,    tilt=0.05),
    "shock":   dict(br=((-22, -0.1), (-22, -0.1)), eyes="wide", mouth="o",       fx="excl",  tilt=0.0),
    "think":   dict(br=((-14, -0.2), (2, 0.15)),   eyes="dot",  mouth="flat",    fx="dots",  tilt=0.10),
    "laugh":   dict(br=((-10, -0.2), (-10, -0.2)), eyes="xd",   mouth="laugh",   fx="tears", tilt=0.0),
    "wink":    dict(br=((-6, -0.1), (2, 0.1)),     eyes="wink", mouth="smile",   fx="spark1", tilt=-0.08),
    "eita":    dict(br=((-10, -0.45), (-10, -0.45)), eyes="small", mouth="grimace", fx="sweat", tilt=0.04),
    "star":    dict(br=((-14, -0.15), (-14, -0.15)), eyes="star", mouth="open",  fx="sparkles", tilt=0.0),
    "angry":   dict(br=((4, 0.45), (4, 0.45)),     eyes="dot",  mouth="frown",   fx="vein",  tilt=0.0),
    "doubt":   dict(br=((-18, -0.15), (4, 0.25)),  eyes="dot",  mouth="side",    fx="q",     tilt=-0.12),
}
EYE_Y = -78
_rf = random.Random(11)
_FUR = [(_rf.uniform(-115, 115), _rf.uniform(-148, -95) if k < 14 else _rf.uniform(-60, 50), _rf.uniform(-2.2, -0.9))
        for k in range(22)]
_FUR = [(x, y, a) for x, y, a in _FUR if abs(x) > 60 or y < -110]

def _blob(c, cx, cy, w, h, r):
    rrect(c, cx - w / 2, cy - h / 2, w, h, r)

def _clay(c, x0, y0, x1, y1, base, hi=0.38, lo=0.42):
    """gradiente de massinha: luz de cima/esquerda, sombra embaixo/direita."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    g = cairo.RadialGradient(cx - rx * 0.32, cy - ry * 0.45, 0, cx - rx * 0.08, cy - ry * 0.1, max(rx, ry) * 1.25)
    g.add_color_stop_rgb(0, *mix(lit(base, hi), (1, 0.95, 0.85), 0.25)); g.add_color_stop_rgb(0.28, *lit(base, hi * 0.35))
    g.add_color_stop_rgb(0.55, *base); g.add_color_stop_rgb(0.86, *lit(base, -lo * 0.7))
    g.add_color_stop_rgb(1, *mix(lit(base, -lo), (0.55, 0.18, 0.08), 0.18))
    return g

def _ol(c, w=5.5):
    c.set_source_rgba(*CAPI_LN, 0.92); c.set_line_width(w); c.stroke()

def _star(c, x, y, r, n=5, inner=0.45, rot=0.0):
    c.new_path()
    for k in range(n * 2):
        rr = r if k % 2 == 0 else r * inner
        a = rot - math.pi / 2 + k * math.pi / n
        c.line_to(x + math.cos(a) * rr, y + math.sin(a) * rr)
    c.close_path()

def _sparkle(c, x, y, r, a=1.0, col=LIMAO):
    if r <= 0.5 or a <= 0: return
    _star(c, x, y, r, 4, 0.28)
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*TINTA, a * 0.9); c.set_line_width(max(1.5, r * 0.12)); c.stroke()

def _drop(c, x, y, s, a=1.0):
    """gotinha (suor/lágrima) com brilho."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, -24); c.curve_to(10, -8, 16, 2, 16, 10); c.curve_to(16, 20, 8, 26, 0, 26)
    c.curve_to(-8, 26, -16, 20, -16, 10); c.curve_to(-16, 2, -10, -8, 0, -24); c.close_path()
    g = cairo.LinearGradient(0, -24, 0, 26); g.add_color_stop_rgba(0, *lit(GOTA, 0.5), a); g.add_color_stop_rgba(1, *lit(GOTA, -0.2), a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*lit(GOTA, -0.55), a); c.set_line_width(3); c.stroke()
    glint(c, -6, 8, 5, 8, 0.3, 0.8 * a)
    c.restore()

def _blink(gt):
    """0 = aberto, 1 = fechado. Pisca a cada ~4 s; às vezes pisca duas vezes seguidas."""
    per = 4.1; n = int(gt // per); t = gt - n * per
    def tri(t0): return clamp(1 - abs(t - t0) / 0.07)
    v = tri(per - 0.12)
    if n % 3 == 1: v = max(v, tri(per - 0.42))
    return v

def _arm(c, x0, y0, x1, y1, paw=True):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(x0, y0); c.line_to(x1, y1)
    c.set_line_width(46); c.set_source_rgba(*CAPI_LN, 0.92); c.stroke()
    c.move_to(x0, y0); c.line_to(x1, y1); c.set_line_width(35); c.set_source_rgb(*CAPI_MD); c.stroke()
    c.move_to(x0 - 3, y0 - 5); c.line_to(x1 - 3, y1 - 5); c.set_line_width(12); c.set_source_rgba(*lit(CAPI_CL, 0.35), 0.55); c.stroke()
    if paw: _paw(c, x0, y0, x1, y1)

def _paw(c, x0, y0, x1, y1, r=22):
    """patinha com dedinhos."""
    c.arc(x1, y1, r, 0, 2 * math.pi); c.set_source(_clay(c, x1 - r, y1 - r, x1 + r, y1 + r, CAPI_MD)); c.fill_preserve(); _ol(c, 5)
    L = math.hypot(x1 - x0, y1 - y0) or 1; dx, dy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -dy, dx
    c.set_source_rgba(*CAPI_LN, 0.75); c.set_line_width(3.5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        bx, by = x1 + dx * 8 + nx * k * 7, y1 + dy * 8 + ny * k * 7
        c.move_to(bx, by); c.line_to(bx + dx * 12, by + dy * 12); c.stroke()
    glint(c, x1 - 7, y1 - 8, 8, 5, -0.5, 0.45)

def _calc(c, gt):
    c.save(); c.translate(0, 152); c.rotate(-0.07); c.scale(1.05, 1.05)
    rrect(c, -64, -70, 128, 150, 20); c.set_source_rgba(0, 0, 0, 0.25); c.fill()
    rrect(c, -66, -78, 128, 150, 20); c.set_source(_clay(c, -66, -78, 62, 72, hx("#2E3036"), 0.3, 0.3)); c.fill_preserve(); _ol(c, 4)
    rrect(c, -52, -64, 100, 40, 9); c.set_source(_vgrad(-64, -24, [(0, lit(LIMAO, 0.35)), (1, lit(LIMAO, -0.15))])); c.fill()
    dig = ["R$", "123", "0,1%", "CBS"][int(gt * 1.2) % 4]
    font(c, "black", 24); c.set_source_rgb(*TINTA); c.move_to(42 - tw(c, dig), -34); c.show_text(dig); c.new_path()
    act = int(gt * 7) % 9
    for k in range(9):
        bx, by = -34 + (k % 3) * 32, -2 + (k // 3) * 26
        col = IMPOSTO if k == 8 else hx("#D8D8D2")
        if k == act: col = lit(col, 0.6)
        c.arc(bx, by, 10, 0, 2 * math.pi); c.set_source(_clay(c, bx - 10, by - 10, bx + 10, by + 10, col, 0.3, 0.3)); c.fill()
    glint(c, -40, -55, 20, 8, -0.3, 0.35)
    c.restore()

def _nota(c, gt):
    sw = math.sin(gt * 2.2) * 0.05
    c.save(); c.translate(222, -92); c.rotate(0.14 + sw)
    w, h = 118, 150
    c.new_path(); c.move_to(-w / 2, -h / 2); c.line_to(w / 2, -h / 2); c.line_to(w / 2, h / 2)
    for k in range(8):
        xx = w / 2 - (k + 0.5) * w / 8; c.line_to(xx, h / 2 - (10 if k % 2 == 0 else 0))
    c.line_to(-w / 2, h / 2); c.close_path()
    c.save(); c.translate(6, 8); c.set_source_rgba(0, 0, 0, 0.18); c.fill_preserve(); c.restore()
    c.set_source(_vgrad(-h / 2, h / 2, [(0, BRANCO), (1, hx("#ECEAE2"))])); c.fill_preserve()
    c.set_source_rgb(*TINTA); c.set_line_width(3.5); c.stroke()
    font(c, "black", 26); c.set_source_rgb(*TINTA); c.move_to(-w / 2 + 12, -h / 2 + 32); c.show_text("NF-e"); c.new_path()
    for k, (ww, col) in enumerate([(84, CINZA), (64, CINZA), (90, IMPOSTO), (54, CINZA)]):
        rrect(c, -w / 2 + 12, -h / 2 + 50 + k * 20, ww, 8, 4); c.set_source_rgba(*col, 0.8); c.fill()
    rrect(c, -w / 2 + 10, h / 2 - 34, 70, 14, 5); c.set_source_rgb(*LIMAO); c.fill()
    c.restore()

def _rim(c, shape, col=(1.0, 0.86, 0.6)):
    """luz de contorno (rim light) âmbar na borda de cima/direita da forma."""
    for dx, dy, a in ((-16, 12, 0.10), (-10, 7, 0.12), (-5, 3, 0.16)):
        c.save(); c.new_path(); shape(); c.clip()
        c.new_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-700, -700, 1400, 1400)
        c.save(); c.translate(dx, dy); shape(); c.restore()
        c.set_source_rgba(*col, a); c.fill(); c.restore()

def capi(c, cx, cy, sc, gt, mood="neutral", **kw):
    """Desenha a Capi. cy = centro do corpo; os pés ficam em cy + 212*sc; topo da cabeça em cy - 185*sc.
    Opções: shake, arms_up, wave, look=(dx,dy) para onde fica o texto, talk (None = lê a narração),
    prop="point"|"calc"|"nota", hop (pulinhos), react (0..1, "pop" ao mudar de humor)."""
    CUR["capi_box"] = (cx, cy, sc)
    if CUR.get("sem_capi"): return
    mb = CUR.get("mat_base")
    if mb is not None:            # a Capi não encolhe junto com o conteúdo
        c.save(); c.set_matrix(mb); _capi(c, cx, cy, sc, gt, mood, **kw); c.restore()
    else:
        _capi(c, cx, cy, sc, gt, mood, **kw)

def _capi(c, cx, cy, sc, gt, mood="neutral", shake=0.0, arms_up=False, wave=False,
          look=(-1.0, -0.6), talk=None, prop=None, hop=False, react=0.0):
    lt = CUR["lt"]
    entra = CUR["scene"] > 0 or lt < 1
    q = prog(lt, 0.02, 0.62) if entra else 1.0
    if q <= 0: return
    ent = 0.55 + 0.45 * eb(q)
    jump = math.sin(math.pi * q) * 120 if q < 1 else 0.0           # entra pulando...
    spin = math.cos(2 * math.pi * eo(q)) if q < 1 else 1.0          # ...e dando um rodopio
    if abs(spin) < 0.12: spin = 0.12 if spin >= 0 else -0.12
    land = math.sin(math.pi * clamp((lt - 0.62) / 0.22)) if (entra and 0.62 < lt < 0.84) else 0.0
    E = EXPR.get(mood, EXPR["neutral"])
    if talk is None: vis = viseme_at(gt); talk = talk_at(gt)
    else: vis = 0 if talk < 0.12 else (1 if talk < 0.45 else 2)
    # atenção: olha para o elemento que acabou de entrar
    att = clamp(1.3 - (lt - CUR["last_evt"])) if CUR["last_evt"] > -1 else 0.0
    sacc = random.Random(int(gt / 1.7)).uniform(-1, 1)
    lx = look[0] * 7 * att + sacc * 3 * (1 - att); ly = look[1] * 6 * att
    if mood == "think": lx, ly = 6, -8
    if mood == "doubt": lx, ly = -7, -6
    # corpo: respiração, pulinho, susto
    bob = math.sin(gt * 2 * math.pi * 0.7)
    lift = 0.0; sy = 1 - bob * 0.014
    if hop:
        ph = (gt * 1.5) % 1.0; hh = 4 * ph * (1 - ph)
        lift = 75 * hh; sy = 0.9 + 0.17 * hh
    sx = 1 / math.sqrt(max(0.5, sy))
    shk = math.sin(gt * 60) * 10 * shake
    pop_s = 1 + 0.08 * math.sin(clamp(react) * math.pi)
    c.save()
    c.translate(cx + shk, cy); c.scale(sc * ent * pop_s, sc * ent * pop_s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    # sombra de contato no chão (diminui quando ela pula)
    k = 1 - clamp((lift + jump) / 240) * 0.6
    soft(c, 0, 214, 160 * k, 32 * k, (0, 0, 0), 0.32 * k)
    soft(c, 0, 214, 95 * k, 15 * k, (0, 0, 0), 0.24 * k)
    c.translate(0, -lift - jump)
    c.scale(spin, 1)
    sway = math.sin(gt * 0.9) * 0.03
    c.translate(0, 212); c.rotate(sway)
    c.scale((sx if hop else 1 + bob * 0.014) * (1 + 0.1 * land), sy * (1 - 0.13 * land)); c.translate(0, -212)
    # pernas
    for lx0 in (-62, 62):
        _blob(c, lx0, 188, 64, 52, 26); c.set_source(_clay(c, lx0 - 32, 162, lx0 + 32, 214, CAPI_MD)); c.fill_preserve(); _ol(c)
        c.set_source_rgba(*CAPI_LN, 0.7); c.set_line_width(3.5)
        for tx in (-9, 9): c.move_to(lx0 + tx, 214); c.line_to(lx0 + tx, 202); c.stroke()
        soft(c, lx0, 168, 34, 10, CAPI_LN, 0.4)                     # oclusão onde a perna encontra o corpo
    # ajeitar os óculos de vez em quando (idle)
    livre = not (wave or arms_up or prop)
    tg = gt % 7.3; ajeita = math.sin(math.pi * clamp((tg - 6.2) / 0.9)) if (livre and tg > 6.2) else 0.0
    # braços de trás
    if wave:
        a = math.sin(gt * 2 * math.pi * 2.2) * 0.5
        _arm(c, -105, 110, -140, 175)
        _arm(c, 105, 100, 105 + math.cos(-0.75 + a) * 115, 100 + math.sin(-0.75 + a) * 115)
    elif arms_up:
        f = math.sin(gt * 2 * math.pi * 1.6) * 10
        _arm(c, -100, 105, -170, 15 + f); _arm(c, 100, 105, 170, 15 - f)
    elif prop == "point":
        _arm(c, 105, 110, 140, 175)
    elif prop == "nota":
        _arm(c, -105, 110, -140, 175)
    elif prop != "calc":
        if ajeita <= 0: _arm(c, -105, 110, -140, 175)
        _arm(c, 105, 110, 140, 175)
    # corpo
    _blob(c, 0, 128, 240, 164, 78); c.set_source(_clay(c, -120, 46, 120, 210, CAPI_CL, 0.3, 0.45)); c.fill_preserve(); _ol(c)
    _rim(c, lambda: _blob(c, 0, 128, 240, 164, 78))
    soft(c, 0, 150, 70, 42, CAPI_BR, 0.85)                         # barriga
    soft(c, 0, 62, 120, 30, CAPI_LN, 0.35)                          # sombra da cabeça no corpo
    glint(c, -70, 92, 26, 12, -0.4, 0.35)
    # ---- cabeça (gira um pouquinho em volta do pescoço) ----
    tilt = E["tilt"] + math.sin(gt * 0.8) * 0.025 + look[0] * att * 0.04
    if mood == "laugh": tilt += math.sin(gt * 16) * 0.05
    c.save(); c.translate(lx * 0.5, 70); c.rotate(tilt); c.scale(1.13, 1.13); c.translate(0, -70)   # cabeça maior (chibi)
    if mood == "laugh": c.translate(0, -abs(math.sin(gt * 16)) * 6)
    # animação secundária: orelhas e topete seguem o corpo com atraso
    lag = math.sin(gt * 2 * math.pi * 0.7 - 1.1) * 0.08 + (math.cos(math.pi * q) * 0.35 if q < 1 else 0) + land * 0.25
    if hop: lag += math.cos(((gt * 1.5) % 1.0) * 2 * math.pi) * 0.18
    wig = math.sin(gt * 2 * math.pi * 0.35) ** 20 * 0.35 + lag
    if mood in ("shock", "eita"): wig = 0.25 + math.sin(gt * 30) * 0.06
    for s in (-1, 1):
        c.save(); c.translate(s * 108, -128); c.rotate(s * (0.5 + wig))
        c.save(); c.scale(0.8, 1.0); c.arc(0, 0, 23, 0, 2 * math.pi); c.restore()
        c.set_source(_clay(c, -18, -23, 18, 23, CAPI_MD)); c.fill_preserve(); _ol(c)
        c.save(); c.scale(0.8, 1.0); c.arc(0, 3, 10, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*CAPI_ES); c.fill()
        c.restore()
    _blob(c, 0, -35, 264, 232, 86)
    c.set_source(_clay(c, -132, -151, 132, 81, mix(CAPI_CL, CAPI_MD, 0.25), 0.4, 0.45)); c.fill_preserve(); _ol(c)
    _rim(c, lambda: _blob(c, 0, -35, 264, 232, 86))
    c.save(); _blob(c, 0, -35, 264, 232, 86); c.clip()
    for s in (-1, 1): soft(c, s * 104, -126, 30, 20, CAPI_LN, 0.28)          # oclusão das orelhas
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(3)               # textura de pelo
    for k, (fx, fy, a_) in enumerate(_FUR):
        c.set_source_rgba(*CAPI_ES, 0.22 if k % 2 else 0.14)
        c.move_to(fx, fy); c.line_to(fx + math.cos(a_) * 11, fy + math.sin(a_) * 11); c.stroke()
    c.restore()
    glint(c, -72, -112, 40, 17, -0.45, 0.5)
    glint(c, 92, -60, 10, 26, 0.2, 0.18)
    # topete (balança com atraso)
    c.set_source_rgb(*CAPI_LN); c.set_line_width(7)
    for k, (dx, h) in enumerate(((-14, 22), (0, 30), (14, 22))):
        a_ = -math.pi / 2 + dx * 0.02 + lag * (1.1 + 0.3 * k) + math.sin(gt * 3 + k) * 0.05
        c.move_to(dx, -149); c.curve_to(dx, -149 - h * 0.5, dx + math.cos(a_) * h * 0.6, -149 + math.sin(a_) * h * 0.6,
                                        dx + math.cos(a_) * h, -149 + math.sin(a_) * h); c.stroke()
    # bochechas (coram mais quando ri ou fica bravo)
    blush = {"laugh": 1.0, "wink": 0.9, "angry": 0.9, "happy": 0.85, "star": 0.85}.get(mood, 0.65)
    bcol = mix(ROSA, ALERTA, 0.45) if mood == "angry" else ROSA
    for s in (-1, 1): soft(c, s * 102, -18, 32, 18, bcol, blush)
    # focinho
    _blob(c, 0, 22, 198, 110, 50); c.set_source(_clay(c, -99, -33, 99, 77, CAPI_FO, 0.3, 0.35)); c.fill_preserve(); _ol(c, 5)
    glint(c, -34, -6, 34, 10, -0.15, 0.4)
    for s in (-1, 1):
        c.save(); c.translate(s * 34, 2); c.rotate(s * 0.35); c.scale(1.5, 0.6); c.arc(0, 0, 10, 0, 2 * math.pi)
        c.set_source_rgb(*CAPI_LN); c.fill(); c.restore()
    _mouth(c, E["mouth"], vis, gt)
    _eyes(c, E["eyes"], lx, ly, gt, mood, -6 * ajeita)
    _brows(c, E["br"], gt, mood, talk)
    _fx_head(c, E["fx"], gt, lt)
    c.restore()  # cabeça
    # gravata borboleta limão (massinha)
    c.save(); c.translate(0, 98)
    for s in (-1, 1):
        c.new_path(); c.move_to(0, 0); c.line_to(s * 46, -23); c.curve_to(s * 55, -10, s * 55, 10, s * 46, 23); c.close_path()
        c.set_source(_clay(c, min(0, s * 55), -23, max(0, s * 55), 23, LIMAO, 0.4, 0.3)); c.fill_preserve()
        c.set_source_rgb(*TINTA); c.set_line_width(5); c.stroke()
    _blob(c, 0, 0, 26, 28, 9); c.set_source(_clay(c, -13, -14, 13, 14, LIMAO, 0.5, 0.3)); c.fill_preserve(); c.set_source_rgb(*TINTA); c.stroke()
    glint(c, -26, -8, 12, 5, -0.4, 0.6)
    c.restore()
    # braços da frente e objetos
    if ajeita > 0:                                   # ajeita os óculos com a patinha
        ex, ey = -140 + (-112 + 140) * ajeita, 175 + (-80 - 175) * ajeita
        _arm(c, -118, 110, ex, ey)
    if prop == "point":
        jab = att * math.sin(clamp(lt - CUR["last_evt"]) * math.pi) * 14
        ex, ey = -215 - jab, 10 - jab * 0.5
        _arm(c, -100, 105, ex, ey, paw=False)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(ex, ey); c.line_to(ex - 34, ey - 22); c.set_line_width(20); c.set_source_rgba(*CAPI_LN, 0.92); c.stroke()
        c.move_to(ex, ey); c.line_to(ex - 34, ey - 22); c.set_line_width(11); c.set_source_rgb(*CAPI_MD); c.stroke()
        _paw(c, ex + 34, ey + 22, ex, ey)
    elif prop == "calc":
        _calc(c, gt)
        tap = abs(math.sin(gt * 11)) * 6
        _arm(c, -108, 112, -80, 196); _arm(c, 108, 112, 80, 186 - tap)
    elif prop == "nota":
        _nota(c, gt)
        _arm(c, 100, 100, 172, -20 + math.sin(gt * 2.2) * 6)
    # efeitos em volta (não giram com a cabeça)
    if mood in ("star",) or arms_up:
        for k, (px, py, rr) in enumerate([(-190, -170, 20), (185, -150, 16), (150, -255, 12), (-150, -265, 11)]):
            tw_ = 0.5 + 0.5 * math.sin(gt * 7 + k * 1.7)
            _sparkle(c, px, py, rr * (0.5 + 0.7 * tw_), 0.4 + 0.6 * tw_)
    c.restore()

def _mouth(c, kind, vis, gt):
    o = (0.0, 0.35, 0.8, 0.6)[vis]
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def opening(w, h, y=46, smile=0.0):
        c.save(); c.translate(0, y)
        c.new_path(); c.move_to(-w, -h * 0.35 + smile * 4)
        c.curve_to(-w * 0.5, -h * 0.5, w * 0.5, -h * 0.5, w, -h * 0.35 + smile * 4)
        c.curve_to(w * 0.9, h * 0.8, -w * 0.9, h * 0.8, -w, -h * 0.35 + smile * 4); c.close_path()
        c.set_source_rgb(*hx("#3B1A12")); c.fill_preserve()
        c.save(); c.clip()
        soft(c, 0, h * 0.55, w * 0.75, h * 0.5, hx("#F27C8F"), 1.0)          # língua
        if h > 14:                                                            # dentinhos de capivara
            for s in (-1, 1):
                rrect(c, s * 1 - (9 if s < 0 else -1) , -h * 0.5, 9, min(13, h * 0.4), 3); c.set_source_rgb(1, 1, 1); c.fill()
        c.restore()
        c.set_source_rgb(*CAPI_LN); c.set_line_width(5); c.stroke()
        c.restore()
    talking = vis > 0
    if kind == "laugh":
        opening(34 + 4 * o, 38 + 6 * math.sin(gt * 16) ** 2, 44, 1); return
    if kind == "o":
        c.save(); c.translate(0, 48); s = 0.85 + 0.5 * o; c.scale(0.8 * s, 1.05 * s)
        c.arc(0, 0, 15, 0, 2 * math.pi); c.set_source_rgb(*hx("#3B1A12")); c.fill_preserve()
        c.set_source_rgb(*CAPI_LN); c.set_line_width(5); c.stroke(); c.restore(); return
    if kind == "grimace":
        hh = 16 + 10 * o
        rrect(c, -30, 40 - hh / 2, 60, hh, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve()
        c.set_source_rgb(*CAPI_LN); c.set_line_width(4.5); c.stroke()
        c.move_to(-30, 40); c.line_to(30, 40); c.stroke()
        for xx in (-15, 0, 15): c.move_to(xx, 40 - hh / 2); c.line_to(xx, 40 + hh / 2); c.stroke()
        return
    if vis == 3:                                   # "o"
        c.save(); c.translate(0, 48); c.scale(0.85, 1.1)
        c.arc(0, 0, 17, 0, 2 * math.pi); c.set_source_rgb(*hx("#3B1A12")); c.fill_preserve()
        c.save(); c.clip(); soft(c, 0, 12, 13, 8, hx("#F27C8F"), 1.0); c.restore()
        c.set_source_rgb(*CAPI_LN); c.set_line_width(5); c.stroke(); c.restore(); return
    if talking or kind == "open":
        v = vis if talking else 1
        wide = kind in ("smile", "open")
        w, h = ((22, 15), (31, 36))[min(v, 2) - 1]
        opening(w + (8 if wide else 0), h, 44, 1 if wide else 0); return
    c.set_source_rgb(*CAPI_LN); c.set_line_width(6)
    if kind == "smile":
        c.new_path(); c.move_to(-26, 36); c.curve_to(-13, 64, 13, 64, 26, 36); c.close_path()
        c.set_source_rgb(*hx("#3B1A12")); c.fill_preserve(); c.set_source_rgb(*CAPI_LN); c.stroke()
        c.save(); c.translate(0, 53); c.scale(1, 0.5); c.arc(0, 0, 10, 0, math.pi); c.set_source_rgb(*ROSA); c.fill(); c.restore()
    elif kind == "flat":
        c.new_path(); c.move_to(-16, 48); c.line_to(16, 42); c.stroke()
    elif kind == "side":
        c.new_path(); c.move_to(-20, 46); c.curve_to(-8, 40, 4, 52, 20, 40); c.stroke()
    elif kind == "frown":
        c.new_path(); c.move_to(-22, 52); c.curve_to(-10, 38, 10, 38, 22, 52); c.stroke()
    else:
        c.new_path(); c.move_to(-22, 40); c.curve_to(-11, 52, 0, 52, 0, 42); c.curve_to(0, 52, 11, 52, 22, 40); c.stroke()

def _eyes(c, kind, lx, ly, gt, mood, gdy=0.0):
    ey = EYE_Y; bl = _blink(gt)
    if kind in ("dot", "small", "wide", "wink") and bl > 0.6:
        c.set_source_rgb(*CAPI_LN); c.set_line_width(8)
        for s in (-1, 1):
            c.new_path(); c.move_to(s * 50 - 14, ey + 2); c.curve_to(s * 50 - 5, ey + 8, s * 50 + 5, ey + 8, s * 50 + 14, ey + 2); c.stroke()
    else:
        for s in (-1, 1):
            k = kind
            if kind == "wink": k = "dot" if s < 0 else "arc"
            x0 = s * 50
            if k in ("dot", "small"):
                er = 17 if k == "dot" else 12
                c.save(); c.translate(x0 + lx, ey + ly); c.scale(0.9, 1.08 * (1 - bl * 0.8))
                g = cairo.RadialGradient(0, er * 0.4, 1, 0, 0, er)
                g.add_color_stop_rgb(0, *mix(CAPI_ES, TINTA, 0.3)); g.add_color_stop_rgb(1, *hx("#140C06"))
                c.arc(0, 0, er, 0, 2 * math.pi); c.set_source(g); c.fill(); c.restore()
                c.arc(x0 + lx + 6, ey + ly - 7, 6.5, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
                c.arc(x0 + lx - 6, ey + ly + 6, 3, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
                c.arc(x0 + lx + 9, ey + ly + 3, 1.6, 0, 2 * math.pi); c.set_source_rgba(1, 0.85, 0.5, 0.8); c.fill()
            elif k == "wide":
                c.save(); c.translate(x0, ey); c.scale(1, 1 - bl * 0.8)
                c.arc(0, 0, 22, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve()
                c.set_source_rgb(*CAPI_LN); c.set_line_width(4); c.stroke()
                c.arc(lx * 0.5, ly * 0.5, 8, 0, 2 * math.pi); c.set_source_rgb(*CAPI_LN); c.fill()
                c.arc(lx * 0.5 + 3, ly * 0.5 - 3, 2.5, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
                c.restore()
            elif k == "arc":
                c.set_source_rgb(*CAPI_LN); c.set_line_width(9)
                c.new_sub_path(); c.arc(x0, ey + 8, 15, math.pi * 1.1, math.pi * 1.9); c.stroke()
            elif k == "xd":
                c.set_source_rgb(*CAPI_LN); c.set_line_width(8)
                c.new_path(); c.move_to(x0 - s * 14, ey - 12); c.line_to(x0 + s * 10, ey); c.line_to(x0 - s * 14, ey + 12); c.stroke()
            elif k == "star":
                pul = 1 + 0.15 * math.sin(gt * 10 + s)
                _star(c, x0, ey, 24 * pul, 5, 0.48, gt * 1.5 * s)
                c.set_source(_clay(c, x0 - 24, ey - 24, x0 + 24, ey + 24, hx("#FFD84A"), 0.5, 0.2)); c.fill_preserve()
                c.set_source_rgb(*CAPI_LN); c.set_line_width(3.5); c.stroke()
    # óculos redondos de contador (com reflexo que passa pela lente)
    c.save(); c.translate(0, gdy)
    c.set_line_width(6)
    sweep = ((gt * 0.45) % 2.6 - 0.8) * 90
    for s in (-1, 1):
        c.new_sub_path(); c.arc(s * 50, ey, 33, 0, 2 * math.pi)
        c.set_source_rgba(0.85, 0.95, 1, 0.16); c.fill_preserve()
        c.save(); c.clip()
        c.save(); c.translate(s * 50 + sweep, ey); c.rotate(0.6)
        c.rectangle(-9, -60, 12, 120); c.set_source_rgba(1, 1, 1, 0.38); c.fill()
        c.rectangle(8, -60, 5, 120); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
        c.restore(); c.restore()
        glint(c, s * 50 - 14, ey - 16, 10, 6, -0.6, 0.55)
        c.new_sub_path(); c.arc(s * 50, ey, 33, 0, 2 * math.pi)
        c.set_source_rgb(*TINTA); c.stroke()
    c.new_path(); c.move_to(-17, ey - 4); c.curve_to(-6, ey - 12, 6, ey - 12, 17, ey - 4); c.set_source_rgb(*TINTA); c.stroke()
    for s in (-1, 1):                                  # brilho da armação
        c.new_sub_path(); c.arc(s * 50, ey, 33, math.pi * 1.05, math.pi * 1.45)
        c.set_source_rgba(1, 0.9, 0.7, 0.55); c.set_line_width(2.2); c.stroke()
    c.restore()

def _brows(c, br, gt, mood, talk):
    talk = talk if isinstance(talk, float) else 0.0
    by = EYE_Y - 47
    lift = -4 * clamp(talk) if mood in ("neutral", "happy") else 0     # sobem um pouco quando fala
    if mood == "doubt": lift += math.sin(gt * 3) * 3
    c.set_source_rgb(*CAPI_LN); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for s, (dy, ang) in zip((-1, 1), br):
        c.save(); c.translate(s * 50, by + dy + lift); c.rotate(-s * ang)
        c.new_path(); c.move_to(-17, 3); c.curve_to(-6, -4, 6, -4, 17, 3); c.stroke()
        c.restore()

def _fx_head(c, fx, gt, lt):
    if fx == "excl":
        a = eo(prog(lt % 99, 0, 0.3))
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(9); c.set_source_rgb(*ALERTA)
        for ang in (-0.55, 0, 0.55):
            r0 = 190 + 8 * math.sin(gt * 20); r1 = r0 + 34 * a
            c.move_to(math.sin(ang) * r0, -40 - math.cos(ang) * r0); c.line_to(math.sin(ang) * r1, -40 - math.cos(ang) * r1); c.stroke()
    elif fx == "sweat":
        t = (gt % 1.6) / 1.6
        _drop(c, 128, -120 + t * 60, 1.15, clamp(1.6 - t * 1.6))
    elif fx == "tears":
        for s in (-1, 1):
            t = (gt * 1.3 + (0.5 if s > 0 else 0)) % 1
            _drop(c, s * 92, EYE_Y + 10 + t * 40, 0.55, clamp(1.2 - t))
    elif fx == "spark1":
        tw_ = 0.5 + 0.5 * math.sin(gt * 8)
        _sparkle(c, 112, EYE_Y - 30, 14 + 8 * tw_, 1.0)
    elif fx == "vein":
        c.save(); c.translate(98, -128); s = 1 + 0.12 * math.sin(gt * 12); c.scale(s, s)
        c.set_source_rgb(*ALERTA); c.set_line_width(6)
        for a in range(4):
            c.save(); c.rotate(a * math.pi / 2); c.new_path(); c.move_to(4, -16); c.curve_to(4, -6, 6, -4, 16, -4); c.stroke(); c.restore()
        c.restore()
    elif fx == "q":
        y = -235 + math.sin(gt * 3) * 8
        ball(c, 150, y, 36, LIMAO, TINTA, 4)
        text(c, "?", 150, y + 20, 56, TINTA, "black", anchor="c", depth=False)
    elif fx == "dots":
        for k in range(3):
            a = clamp(math.sin(gt * 4 - k * 0.7) * 0.5 + 0.6)
            ball(c, 130 + k * 34, -200 - k * 26, 9 + k * 4, BRANCO, TINTA, 3)

notinha = capi  # as cenas antigas chamam notinha()

# ---------------- CAPI 2.0 (3D): troca o desenho em vetor pelos sprites de kit/capi2 ----------------
# Para voltar à Capi antiga: CAPI=1 python3 kit/produzir.py ...
_capi_vetor = _capi
if os.environ.get("CAPI", "2") != "1":
    import mascote
    _capi = mascote.desenha
else:
    def _capi(c, *a, estado=None, desde=9.0, **k): _capi_vetor(c, *a, **k)

# ---------------- estúdio 3D: fundo, esferas, chão espelhado, vinheta ----------------
M = 28  # margem do fundo para o movimento de câmera (parallax)
_ST = {}

def _np(surf):
    return np.ndarray((surf.get_height(), surf.get_width(), 4), np.uint8, buffer=surf.get_data())

def _sphere(r, col, blur=0.0):
    pad = int(r * 0.2 + blur * 3 + 6); s = int(2 * r + 2 * pad)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, s, s); c = cairo.Context(surf)
    x = y = s / 2
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.42, r * 0.04, x, y, r)
    g.add_color_stop_rgb(0, *lit(col, 0.7)); g.add_color_stop_rgb(0.5, *col); g.add_color_stop_rgb(0.92, *lit(col, -0.22))
    g.add_color_stop_rgb(1, *lit(col, -0.08))   # luz de contorno (rim light)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()
    glint(c, x - r * 0.36, y - r * 0.42, r * 0.34, r * 0.2, -0.6, 0.85)
    glint(c, x + r * 0.4, y + r * 0.5, r * 0.25, r * 0.1, -0.6, 0.25)
    surf.flush()
    if blur > 0:
        a = _np(surf); a[:] = cv2.GaussianBlur(a, (0, 0), blur); surf.mark_dirty()
    return surf

def _studio():
    if _ST: return _ST
    BW, BH = W + 2 * M, H + 2 * M
    yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
    xx -= M; yy -= M
    pap = np.array(PAPEL, np.float32)
    # parede: luz suave de estúdio vindo de cima, cantos mais escuros
    d = np.sqrt(((xx - W * 0.52) / 900) ** 2 + ((yy - H * 0.36) / 1100) ** 2)
    light = np.clip(1 - d, 0, 1) ** 1.5
    quente = np.array([1.0, 0.86, 0.62], np.float32)
    wall = pap[None, None, :] * (0.935 + 0.05 * light[..., None]) + (quente - pap) * 0.10 * light[..., None]
    # feixe de luz quente vindo do alto à esquerda, caindo sobre a Capi
    ux, uy = 0.42, 1.0; nn = math.hypot(ux, uy); ux, uy = ux / nn, uy / nn
    px_, py_ = W * 0.1, -200.0
    dd = np.abs((xx - px_) * uy - (yy - py_) * ux)
    beam = (np.exp(-(dd / 150) ** 2) * 0.8 + np.exp(-(dd / 320) ** 2) * 0.35) * np.clip(1.15 - yy / 1700, 0, 1)
    wall = wall + (quente * 1.06 - wall) * 0.16 * beam[..., None]
    # chão: um pouco mais escuro, quente, escurece para a frente; poça de luz onde o feixe bate
    t = np.clip((yy - FY) / (H - FY), 0, 1)[..., None]
    floor = pap * 0.9 * (1 - 0.08 * t) + np.array([0.012, 0.004, -0.012], np.float32) * (1 - t)
    pool = np.exp(-(((xx - 830) / 330) ** 2 + ((yy - FY - 60) / 90) ** 2))[..., None]
    fl = floor + (1 - pap) * 0.25 * light[..., None] * 0.5 + (quente - floor) * 0.22 * pool
    # junção parede/chão arredondada (estúdio infinito) com uma faixa de sombra
    k = np.clip((yy - (FY - 50)) / 70, 0, 1)[..., None]; k = k * k * (3 - 2 * k)
    img = wall * (1 - k) + fl * k
    band = np.exp(-((yy - FY - 6) / 16) ** 2)[..., None]
    img *= 1 - 0.035 * band
    rgb = np.clip(img * 255, 0, 255).astype(np.uint8)
    arr = np.empty((BH, BW, 4), np.uint8); arr[..., 0] = rgb[..., 2]; arr[..., 1] = rgb[..., 1]; arr[..., 2] = rgb[..., 0]; arr[..., 3] = 255
    bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, BW, BH)
    _np(bg)[:] = arr; bg.mark_dirty()
    c = cairo.Context(bg); c.translate(M, M)
    # grade de pontos na parede (some perto do chão) e linhas de piso em perspectiva
    for y in range(40, FY - 40, 60):
        al = 0.05 * clamp((FY - 80 - y) / 300)
        c.set_source_rgba(*CAPI_ES, al * 1.1)
        for x in range(40, W, 60):
            c.arc(x, y, 2.6, 0, 2 * math.pi); c.fill()
    vx, vy = W / 2, FY - 620
    c.set_line_width(2)
    for xb in range(-1800, W + 1900, 150):
        tt = (FY - vy) / (H + 200 - vy)
        c.move_to(vx + (xb - vx) * tt, FY); c.line_to(xb, H + 200)
    g = cairo.LinearGradient(0, FY, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(0.4, 0, 0, 0, 0.045); g.add_color_stop_rgba(1, 0, 0, 0, 0.06)
    c.set_source(g); c.stroke()
    z = 1.0
    for i in range(12):
        y = FY + 14 * z + 8 * i * i; z *= 1.0
        if y > H + 20: break
        c.move_to(-50, y); c.line_to(W + 50, y)
        c.set_source_rgba(0, 0, 0, 0.012 + 0.004 * i); c.stroke()
    bg.flush()
    _ST["bg"] = bg
    pastel = mix(DESTAQUE, PAPEL, 0.2)
    # esferas: (x, y, raio, profundidade p/ parallax, desfoque, alpha, flutua, camada)
    specs = [
        (1015, 905, 40, 0.25, 5.0, 0.6, 16, "far"),
        (965, 1210, 46, 0.6, 0.0, 1.0, 18, "mid"),
        (150, FY - 74, 74, 1.0, 0.0, 1.0, 0, "floor"), (1000, FY - 34, 34, 1.0, 0.0, 1.0, 0, "floor"),
        (70, 1845, 135, 1.7, 14.0, 0.95, 10, "near"), (1050, 175, 100, 1.5, 12.0, 0.9, 10, "near"),
    ]
    _ST["spheres"] = [(x, y, r, dp, al, fl, layer, _sphere(r, pastel if layer != "near" else mix(DESTAQUE, PAPEL, 0.08), b))
                      for (x, y, r, dp, b, al, fl, layer) in specs]
    # ao longe, desfocadas e bem sutis: moedas (giram) e notas fiscais (flutuam)
    _ST["longe"] = [(130, 640, "moeda", 0.9, 0.55), (955, 520, "nota", 0.4, 0.42), (880, 1030, "moeda", 1.3, 0.5),
                    (70, 1180, "nota", 0.5, 0.38), (600, 455, "moeda", 0.7, 0.4)]
    _ST["spr_moeda"] = _moeda_sprite(); _ST["spr_nota"] = _nota_sprite()
    # poeira dourada (partículas flutuando para cima)
    rp = random.Random(5)
    _ST["poeira"] = [(rp.uniform(0, W), rp.uniform(0, H), rp.uniform(14, 40), rp.choice((0, 0, 0, 1, 1, 2)), rp.uniform(0, 6.3))
                     for _ in range(42)]
    _ST["spr_po"] = [_glow_sprite(r) for r in (4, 7, 12)]
    _ST["bokeh"] = [(rp.uniform(0, W), rp.uniform(0, H), rp.uniform(8, 18), rp.uniform(0, 6.3)) for _ in range(5)]
    _ST["spr_bokeh"] = _glow_sprite(46, 0.35, ring=True)
    # reflexo do chão: força por linha (mais forte colado na base, some para a frente)
    R = H - FY
    f = 0.36 * (1 - np.arange(R, dtype=np.float32) / R) ** 1.4
    Mk = np.zeros((R, W, 4), np.uint8); Mk[..., :3] = (f * 255).astype(np.uint8)[:, None, None]
    Inv = np.full((R, W, 4), 255, np.uint8); Inv[..., :3] = (255 - (f * 255).astype(np.uint8))[:, None, None]
    _ST["refl"] = (Mk, Inv)
    # vinheta
    d = np.sqrt(((xx[M:M + H, M:M + W] - W / 2) / (W * 0.75)) ** 2 + ((yy[M:M + H, M:M + W] - H * 0.47) / (H * 0.62)) ** 2)
    v = (1 - 0.17 * np.clip(d - 0.45, 0, 1) ** 1.4 * 1.6)
    v = np.clip(v, 0.8, 1)
    Vg = np.full((H, W, 4), 255, np.uint8); Vg[..., :3] = (v * 255).astype(np.uint8)[..., None]
    _ST["vig"] = Vg
    return _ST

def _glow_sprite(r, a=1.0, ring=False):
    s = int(r * 4); sfc = cairo.ImageSurface(cairo.FORMAT_ARGB32, s, s); c = cairo.Context(sfc)
    g = cairo.RadialGradient(s / 2, s / 2, 0, s / 2, s / 2, s / 2)
    if ring:
        g.add_color_stop_rgba(0, 1, 0.9, 0.7, 0.35 * a); g.add_color_stop_rgba(0.42, 1, 0.85, 0.6, 0.45 * a)
        g.add_color_stop_rgba(0.5, 1, 0.8, 0.5, 0.2 * a); g.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
    else:
        g.add_color_stop_rgba(0, 1, 0.97, 0.85, a); g.add_color_stop_rgba(0.22, 1, 0.82, 0.45, 0.8 * a)
        g.add_color_stop_rgba(1, 1, 0.75, 0.35, 0)
    c.rectangle(0, 0, s, s); c.set_source(g); c.fill()
    return sfc

def _moeda_sprite(r=46):
    s = int(r * 2.8); sfc = cairo.ImageSurface(cairo.FORMAT_ARGB32, s, s); c = cairo.Context(sfc)
    x = y = s / 2
    c.arc(x, y + 5, r, 0, 2 * math.pi); c.set_source_rgb(*lit(DESTAQUE, -0.35)); c.fill()
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.35, 2, x, y, r)
    g.add_color_stop_rgb(0, *lit(DESTAQUE, 0.55)); g.add_color_stop_rgb(0.6, *DESTAQUE); g.add_color_stop_rgb(1, *lit(DESTAQUE, -0.2))
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.arc(x, y, r * 0.78, 0, 2 * math.pi); c.set_source_rgba(*lit(DESTAQUE, -0.3), 0.8); c.set_line_width(4); c.stroke()
    text(c, "R$", x, y + 13, 36, lit(DESTAQUE, -0.4), "black", anchor="c", depth=False)
    sfc.flush(); a = _np(sfc); a[:] = cv2.GaussianBlur(a, (0, 0), 4.5); sfc.mark_dirty()
    return sfc

def _nota_sprite(w=96, h=124):
    s = int(max(w, h) * 1.5); sfc = cairo.ImageSurface(cairo.FORMAT_ARGB32, s, s); c = cairo.Context(sfc)
    x0, y0 = (s - w) / 2, (s - h) / 2
    c.new_path(); c.move_to(x0, y0); c.line_to(x0 + w, y0); c.line_to(x0 + w, y0 + h)
    for k in range(6): c.line_to(x0 + w - (k + 0.5) * w / 6, y0 + h - (8 if k % 2 == 0 else 0))
    c.line_to(x0, y0 + h); c.close_path(); c.set_source_rgb(1, 0.99, 0.96); c.fill()
    for k, (ww, col) in enumerate([(50, TINTA), (70, CINZA), (60, CINZA), (76, IMPOSTO), (44, DESTAQUE)]):
        rrect(c, x0 + 10, y0 + 14 + k * 20, ww, 8, 4); c.set_source_rgba(*col, 0.75); c.fill()
    sfc.flush(); a = _np(sfc); a[:] = cv2.GaussianBlur(a, (0, 0), 4.0); sfc.mark_dirty()
    return sfc

def _draw_longe(c, gt):
    st = _studio(); ox, oy = CUR["cam"]
    for k, (x, y, kind, vel, al) in enumerate(st["longe"]):
        spr = st["spr_" + kind]; w = spr.get_width()
        px = x + ox * 0.5 + math.cos(gt * 0.3 + k) * 10; py = y + oy * 0.5 + math.sin(gt * 0.45 + k * 2) * 16
        c.save(); c.translate(px, py)
        if kind == "moeda": c.scale(max(0.08, abs(math.cos(gt * vel + k))), 1)      # moeda girando
        else: c.rotate(math.sin(gt * vel + k) * 0.25)
        c.set_source_surface(spr, -w / 2, -w / 2); c.paint_with_alpha(al); c.restore()
    sp = st["spr_po"]
    for x, y, vel, k, ph in st["poeira"]:                                  # poeira dourada subindo
        yy = (y - gt * vel) % (H + 80) - 40; xx = x + math.sin(gt * 0.6 + ph) * 14 + ox * 0.3
        a = 0.35 + 0.45 * (0.5 + 0.5 * math.sin(gt * 2.1 + ph * 3))
        w = sp[k].get_width(); c.set_source_surface(sp[k], xx - w / 2, yy - w / 2); c.paint_with_alpha(a)

def _draw_spheres(c, gt, layers):
    st = _studio(); ox, oy = CUR["cam"]
    for i, (x, y, r, dp, al, fl, layer, spr) in enumerate(st["spheres"]):
        if layer not in layers: continue
        px = x + ox * dp * 2 + math.cos(gt * 0.5 + i) * fl * 0.6
        py = y + oy * dp * 2 + math.sin(gt * 0.8 + i * 2) * fl
        s = spr.get_width()
        c.set_source_surface(spr, px - s / 2, py - s / 2); c.paint_with_alpha(al)

def background(c, gt):
    """estúdio: parede com luz, chão brilhante, esferas em camadas (parallax)."""
    st = _studio(); ox, oy = CUR["cam"]
    c.set_source_surface(st["bg"], -M - ox * 0.35, -M - oy * 0.35); c.paint()
    _draw_longe(c, gt)
    _draw_spheres(c, gt, ("far", "mid", "floor"))

def finish(surf, c, gt):
    """pós-produção do quadro: reflexo no chão espelhado e esferas em primeiro plano (desfocadas)."""
    st = _studio(); surf.flush()
    a = _np(surf); R = H - FY
    src = cv2.flip(a[FY - R:FY], 0)
    sm = cv2.resize(src, (W // 2, R // 2), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), 1.6)
    up = cv2.resize(sm, (W, R), interpolation=cv2.INTER_LINEAR)
    Mk, Inv = st["refl"]
    a[FY:H] = cv2.add(cv2.multiply(a[FY:H], Inv, scale=1 / 255), cv2.multiply(up, Mk, scale=1 / 255))
    surf.mark_dirty()
    _draw_spheres(c, gt, ("near",))
    ox, oy = CUR["cam"]; bk = st["spr_bokeh"]; w = bk.get_width()               # bokeh quente na frente
    for x, y, vel, ph in st["bokeh"]:
        yy = (y - gt * vel) % (H + 200) - 100; xx = x + math.sin(gt * 0.4 + ph) * 20 + ox * 1.6
        c.set_source_surface(bk, xx - w / 2, yy - w / 2); c.paint_with_alpha(0.55 + 0.3 * math.sin(gt + ph))

def vignette(surf):
    st = _studio(); surf.flush(); a = _np(surf)
    cv2.multiply(a, st["vig"], dst=a, scale=1 / 255); surf.mark_dirty()

# ---------------- legenda estilo TikTok ----------------
CAP_SIZE = 62
CAP_H = 100

def cap_palavras(TL):
    """[(cena, [(palavra, início, fim), ...]) por frase]. Usa os tempos reais (ElevenLabs) se houver;
    senão divide a frase pelas palavras proporcional ao número de letras."""
    import re
    out = []
    for k, cena in enumerate(TL):
        for s in cena["sents"]:
            if s.get("words"):
                ws = [(w, float(a), float(b)) for w, a, b in s["words"]]
            else:
                pal = s["text"].split()
                t0 = s["start"] + 0.05; t1 = s["start"] + max(0.2, s["dur"] - 0.12)
                pe = [len(re.sub(r"\W", "", p)) + 1.5 for p in pal]; tot = sum(pe); t = t0; ws = []
                for p, q in zip(pal, pe):
                    d = (t1 - t0) * q / tot; ws.append((p, t, t + d)); t += d
            out.append((k, ws))
    return out

def cap_blocos(frases, maxw=860):
    """agrupa em blocos de 2 a 4 palavras que cabem na largura; quebra na pontuação."""
    sfc = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8); c = cairo.Context(sfc); font(c, "black", CAP_SIZE)
    res = []
    for k, ws in frases:
        cur = []
        for w in ws:
            cand = cur + [w]
            if cur and (len(cand) > 4 or tw(c, " ".join(x[0].upper() for x in cand)) + 20 * len(cand) > maxw):
                res.append((k, cur)); cur = [w]
            else: cur = cand
            if w[0][-1] in ",.!?:;" and len(cur) >= 2: res.append((k, cur)); cur = []
        if cur:
            if len(cur) == 1 and res and res[-1][0] == k and len(res[-1][1]) < 4 and res[-1][1][-1][0][-1] not in ".!?":
                res[-1] = (k, res[-1][1] + cur)
            else: res.append((k, cur))
    out = []
    for n, (k, ws) in enumerate(res):
        a = ws[0][1] - 0.08
        nxt = res[n + 1][1][0][1] - 0.08 if n + 1 < len(res) else 1e9
        out.append((k, a, min(nxt, ws[-1][2] + 0.45), ws))
    return out

def legenda(c, gt, blocos, cy, cena):
    for k, a, b, ws in blocos:
        if k == cena and a <= gt < b: break
    else: return
    pal = [w[0].upper() for w in ws]
    font(c, "black", CAP_SIZE); sp = tw(c, " ") + 20
    wd = [tw(c, w) for w in pal]; total = sum(wd) + sp * (len(pal) - 1)
    xs = []; x = W / 2 - total / 2
    for w in wd: xs.append(x); x += w + sp
    base = cy + CAP_SIZE * 0.36
    q = prog(gt, a, 0.16); s = (0.8 + 0.2 * eb(q)) * min(1.0, 940 / (total + 40))
    c.save(); c.translate(W / 2, cy); c.scale(s, s); c.translate(-W / 2, -cy)
    cur = max([j for j, w in enumerate(ws) if w[1] <= gt + 0.02] or [-1])
    if cur >= 0:   # bloco limão 3D desliza de palavra em palavra
        tq = eo(prog(gt, ws[cur][1], 0.1)); pv = max(0, cur - 1)
        hx_ = xs[pv] + (xs[cur] - xs[pv]) * tq if cur > 0 else xs[cur]
        hw = wd[pv] + (wd[cur] - wd[pv]) * tq if cur > 0 else wd[cur]
        pad = 14; bx, by, bw, bh = hx_ - pad, cy - CAP_SIZE * 0.62, hw + 2 * pad, CAP_SIZE * 1.18
        soft(c, bx + bw / 2, by + bh / 2, bw * 0.8, bh * 1.2, LIMAO, 0.35)
        rrect(c, bx + 2, by + 9, bw, bh, 16); c.set_source_rgba(0, 0, 0, 0.25); c.fill()
        rrect(c, bx, by + 7, bw, bh, 16); c.set_source_rgb(*lit(LIMAO, -0.32)); c.fill()
        rrect(c, bx, by, bw, bh, 16)
        c.set_source(_vgrad(by, by + bh, [(0, lit(LIMAO, 0.35)), (0.45, LIMAO), (1, lit(LIMAO, -0.06))])); c.fill()
        rrect(c, bx + 2, by + 2, bw - 4, bh - 4, 14); c.set_source_rgba(*TINTA, 1); c.set_line_width(4); c.stroke()
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for j, (w, x) in enumerate(zip(pal, xs)):
        if j == cur:
            ps = 1 + 0.08 * math.sin(math.pi * prog(gt, ws[j][1], 0.16))
            c.save(); c.translate(x + wd[j] / 2, cy); c.scale(ps, ps); c.translate(-(x + wd[j] / 2), -cy)
            c.move_to(x, base); c.set_source_rgb(*TINTA); c.show_text(w); c.new_path(); c.restore()
            continue
        c.move_to(x + 2, base + 7); c.text_path(w)
        c.set_source_rgba(0, 0, 0, 0.28); c.set_line_width(12); c.stroke_preserve(); c.fill()
        c.move_to(x, base); c.text_path(w)
        c.set_source_rgb(*TINTA); c.set_line_width(12); c.stroke_preserve()
        c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()

# ---------------- troca de cena: giro 3D do quadro inteiro ----------------
def _giro_bg():
    if "giro" in _ST: return _ST["giro"]
    sfc = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sfc)
    g = cairo.RadialGradient(W / 2, H * 0.45, 40, W / 2, H * 0.45, H * 0.75)
    g.add_color_stop_rgb(0, *lit(LIMAO, 0.4)); g.add_color_stop_rgb(0.5, *LIMAO); g.add_color_stop_rgb(1, *lit(LIMAO, -0.3))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_source_rgba(*TINTA, 0.08)
    for y in range(30, H, 60):
        for x in range(30, W, 60): c.arc(x, y, 3, 0, 2 * math.pi); c.fill()
    text(c, "CAPI FISCAL", W / 2, H / 2 + 25, 72, TINTA, "black", anchor="c", depth=False, a=0.85)
    sfc.flush(); _ST["giro"] = _np(sfc).copy()
    return _ST["giro"]

def giro_quadro(surf, ang, axis="y"):
    """gira o quadro pronto em 3D (como um cartão) sobre um fundo limão."""
    if abs(ang) < 0.3: return
    surf.flush(); a = _np(surf)
    th = math.radians(ang); sh = 1 - 0.12 * abs(math.sin(th))
    dst = _proj([(-W / 2 * sh, -H / 2 * sh), (W / 2 * sh, -H / 2 * sh), (W / 2 * sh, H / 2 * sh), (-W / 2 * sh, H / 2 * sh)],
                W / 2, H / 2, th, axis, 2600.0)
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, H], [0, H]]), np.float32(dst))
    wp = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    k = 0.6 + 0.4 * abs(math.cos(th))
    wp = cv2.multiply(wp, (k, k, k, 1.0))
    inv = 255 - wp[..., 3]
    a[:] = cv2.add(cv2.multiply(_giro_bg(), cv2.merge([inv, inv, inv, inv]), scale=1 / 255), wp)
    surf.mark_dirty()

def wipe(c, cover):
    """cover: 0..1 (entrando de baixo) ou -1..0 (saindo por cima). Cortina limão com volume e sombra."""
    if cover == 0: return
    if cover > 0: y0, y1 = H * (1 - cover), H
    else: y0, y1 = 0, H * (1 + cover)
    if y1 - y0 < 1: return
    edge = y0 if cover > 0 else y1
    # sombra que a cortina projeta no conteúdo
    sh = 70
    g = cairo.LinearGradient(0, edge, 0, edge - sh if cover > 0 else edge + sh)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.22); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, edge - sh if cover > 0 else edge, W, sh); c.set_source(g); c.fill()
    c.rectangle(0, y0, W, y1 - y0)
    c.set_source(_vgrad(y0, y1, [(0, lit(LIMAO, 0.25)), (0.5, LIMAO), (1, lit(LIMAO, -0.12))])); c.fill()
    e0 = y0 if cover > 0 else y1 - 18
    c.rectangle(0, e0, W, 18); c.set_source_rgb(*TINTA); c.fill()
    my = (y0 + y1) / 2
    if y1 - y0 > 300:
        text(c, "REFORMA TRIBUTÁRIA", W / 2, my + 20, 56, TINTA, "black", anchor="c", depth=False)

# ---------------- render ----------------
GIRO_IN, GIRO_OUT = 0.34, 0.2
FIT_TOP = 430

def _medir(i, TL, SCENES, start, end, dur, n):
    """desenha o fim da cena sem a Capi para saber até onde vai o conteúdo; devolve o ajuste que faz
    o conteúdo caber acima da legenda e da cabeça da Capi."""
    ms = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); mc = cairo.Context(ms)
    gt = max(start, end - 0.3); lt = gt - CUR["start"]
    CUR.update(lt=lt, sem_capi=True, last_evt=-9.0, mat_base=None, capi_box=None); FX.clear()
    if i == n - 1: SCENES[i](mc, lt, gt, dur)
    else: SCENES[i](mc, lt, gt)
    FX.clear(); CUR["sem_capi"] = False
    ms.flush(); al = np.ascontiguousarray(_np(ms)[..., 3])
    x, y, w, h = cv2.boundingRect(al)
    bx = CUR.get("capi_box")
    ctop = (bx[1] - 274 * bx[2]) if bx else FY - 40      # 274: folga para o "?" e os sinais em volta da cabeça
    on = CUR.get("legenda", True) and (CUR.get("legenda_cenas") or [True] * n)[i]
    if on:
        cap_cy = min(1400, ctop - 26 - CAP_H / 2); rb = cap_cy - CAP_H / 2 - 22
    else:
        cap_cy = None; rb = ctop - 26
    fit = (1.0, y, y)
    if h > 0 and y + h > rb:
        s = min(1.0, max(0.62, (rb - FIT_TOP) / h))
        nt = max(FIT_TOP, min(y, rb - s * h))
        fit = (s, y, nt)
    return fit, cap_cy

def render_scene(i, TL, SCENES, header, preview_times=None, last_fade=True):
    n = len(TL)
    start = 0.0 if i == 0 else TL[i]["start"]
    end = TL[i + 1]["start"] if i + 1 < n else TL[i]["end"]
    dur = end - start
    nfr = round(end * FPS) - round(start * FPS)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    CUR["scene"] = i; CUR["start"] = TL[i]["start"] if i > 0 else 0.0
    if i > 0: log("whoosh", -0.18)
    (fs, ftop, fnt), cap_cy = _medir(i, TL, SCENES, start, end, dur, n)
    blocos = cap_blocos(cap_palavras(TL)) if cap_cy else []
    ax_in = "y" if i % 2 else "x"; ax_out = "y" if (i + 1) % 2 else "x"
    def draw(f):
        gt = start + f / FPS
        lt = gt - CUR["start"]
        CUR["lt"] = lt; CUR["last_evt"] = -9.0
        CUR["cam"] = (math.sin(gt * 0.37) * 7, math.cos(gt * 0.29) * 5)   # câmera "na mão", bem leve
        FX.clear()
        background(c, gt); header(c, gt)
        c.save()
        z = 1 + 0.022 * eo(clamp(lt / dur))
        ox, oy = CUR["cam"]
        c.translate(W / 2 + ox, H * 0.55 + oy); c.scale(z, z); c.translate(-W / 2, -H * 0.55)
        CUR["mat_base"] = c.get_matrix()
        if fs != 1 or fnt != ftop:
            c.translate(W / 2, fnt); c.scale(fs, fs); c.translate(-W / 2, -ftop)
        if i == n - 1: SCENES[i](c, lt, gt, dur)
        else: SCENES[i](c, lt, gt)
        for fn, args in FX: fn(c, *args)
        c.restore(); CUR["mat_base"] = None
        finish(surf, c, gt)
        if cap_cy: legenda(c, gt, blocos, cap_cy, i)
        vignette(surf)
        if i > 0 and lt < GIRO_IN: giro_quadro(surf, -84 * (1 - eb(lt / GIRO_IN)), ax_in)
        if i < n - 1 and lt > dur - GIRO_OUT: giro_quadro(surf, 84 * ((lt - (dur - GIRO_OUT)) / GIRO_OUT) ** 2, ax_out)
        if i == n - 1 and last_fade:
            fa = clamp((lt - (dur - 0.5)) / 0.5)
            if fa > 0: c.set_source_rgba(*BG, fa); c.paint()
    if preview_times is not None:
        for t in preview_times:
            draw(int((t - start) * FPS)); surf.write_to_png(f"prev_{i}_{t:.1f}.png")
        return
    tmp = f"sc{i}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(nfr):
        draw(f); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, f"sc{i}.mp4")
        json.dump(EVENTS, open(f"sc{i}.events.json", "w"))
