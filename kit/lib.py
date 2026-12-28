import json, math, subprocess, sys, os, random
import numpy as np
import cv2
import cairocffi as cairo

W, H, FPS = 1080, 1920, 30
FY = 1610          # linha do chão espelhado (estúdio 3D): a Capi pisa aqui e tudo acima reflete abaixo

# ---------------- PALETA DA SÉRIE ----------------
# Cada cor tem um papel fixo, igual em todos os episódios.
def hx(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
PAPEL   = hx("#F6F5F0")   # fundo
TINTA   = hx("#121212")   # texto principal
CINZA   = hx("#6B6A66")   # texto de apoio
LIMAO   = hx("#C6F432")   # cor da marca / palavra-chave
IMPOSTO = hx("#FF7A45")   # tudo que é imposto
CREDITO = hx("#1FA055")   # crédito / jeito certo
ALERTA  = hx("#E5383B")   # erro / cuidado
BRANCO  = (1, 1, 1)
ROSA    = hx("#FF9EB0")
AZUL    = hx("#7FB2FF")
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

def slide(c, lt, t0, fn, dy=60, d=0.45):
    """entra subindo e "vindo da profundidade" (cresce de leve até o tamanho certo)."""
    p = prog(lt, t0, d)
    if p <= 0: return
    log("tick", t0)
    c.save(); c.translate(0, dy * (1 - eo(p)))
    if p < 1:
        s = 0.94 + 0.06 * eo(p)
        c.translate(W / 2, H * 0.45); c.scale(s, s); c.translate(-W / 2, -H * 0.45)
    c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(eo(p * 1.4))
    c.restore()

CONF_COLS = [LIMAO, IMPOSTO, CREDITO, TINTA, AZUL]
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
_TALK = {"env": None}
def talk_at(gt):
    """abertura da boca (0..1) no instante gt, lida do volume do narr.wav da pasta atual."""
    if _TALK["env"] is None:
        _TALK["env"] = np.zeros(1, np.float32)
        try:
            import soundfile as sf
            v, sr = sf.read("narr.wav", dtype="float32")
            if v.ndim > 1: v = v.mean(axis=1)
            hop = sr / FPS; n = int(len(v) / hop) + 1
            e = np.zeros(n, np.float32)
            for i in range(n):
                a = v[int(i * hop): int(i * hop + hop * 1.3)]
                if len(a): e[i] = math.sqrt(float(np.mean(a * a)) + 1e-12)
            ref = np.percentile(e[e > 1e-4], 95) if np.any(e > 1e-4) else 1.0
            db = 20 * np.log10(e / ref + 1e-9)
            o = np.clip((db + 30) / 24, 0, 1)
            sm = np.zeros_like(o)
            for i in range(n):  # abre rápido, fecha um pouco mais devagar
                sm[i] = o[i] if i == 0 or o[i] > sm[i - 1] else sm[i - 1] * 0.45 + o[i] * 0.55
            _TALK["env"] = sm
        except Exception:
            pass
    e = _TALK["env"]; i = int(round(gt * FPS))
    return float(e[i]) if 0 <= i < len(e) else 0.0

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

def _blob(c, cx, cy, w, h, r):
    rrect(c, cx - w / 2, cy - h / 2, w, h, r)

def _clay(c, x0, y0, x1, y1, base, hi=0.38, lo=0.42):
    """gradiente de massinha: luz de cima/esquerda, sombra embaixo/direita."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    g = cairo.RadialGradient(cx - rx * 0.32, cy - ry * 0.45, 0, cx - rx * 0.08, cy - ry * 0.1, max(rx, ry) * 1.25)
    g.add_color_stop_rgb(0, *lit(base, hi)); g.add_color_stop_rgb(0.5, *base); g.add_color_stop_rgb(1, *lit(base, -lo))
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
    g = cairo.LinearGradient(0, -24, 0, 26); g.add_color_stop_rgba(0, *lit(AZUL, 0.5), a); g.add_color_stop_rgba(1, *lit(AZUL, -0.2), a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*lit(AZUL, -0.55), a); c.set_line_width(3); c.stroke()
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
    if paw:
        c.arc(x1, y1, 22, 0, 2 * math.pi); c.set_source(_clay(c, x1 - 22, y1 - 22, x1 + 22, y1 + 22, CAPI_MD)); c.fill_preserve(); _ol(c, 5)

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

def capi(c, cx, cy, sc, gt, mood="neutral", shake=0.0, arms_up=False, wave=False,
         look=(-1.0, -0.6), talk=None, prop=None, hop=False, react=0.0):
    """Desenha a Capi. cy = centro do corpo; os pés ficam em cy + 212*sc.
    look: para onde fica o texto (ela olha quando algo novo aparece); talk: abertura da boca (None = lê a narração)."""
    lt = CUR["lt"]
    ent = eb(prog(lt, 0.0, 0.45)) if CUR["scene"] > 0 or lt < 1 else 1
    if ent <= 0: return
    E = EXPR.get(mood, EXPR["neutral"])
    if talk is None: talk = talk_at(gt)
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
    k = 1 - clamp(lift / 120) * 0.5
    soft(c, 0, 214, 150 * k, 30 * k, (0, 0, 0), 0.30 * k)
    soft(c, 0, 214, 90 * k, 14 * k, (0, 0, 0), 0.22 * k)
    c.translate(0, -lift)
    c.translate(0, 212); c.scale(sx if hop else 1 + bob * 0.014, sy); c.translate(0, -212)
    # pernas
    for lx0 in (-62, 62):
        _blob(c, lx0, 188, 64, 52, 26); c.set_source(_clay(c, lx0 - 32, 162, lx0 + 32, 214, CAPI_MD)); c.fill_preserve(); _ol(c)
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
        _arm(c, -105, 110, -140, 175); _arm(c, 105, 110, 140, 175)
    # corpo
    _blob(c, 0, 128, 240, 164, 78); c.set_source(_clay(c, -120, 46, 120, 210, CAPI_CL, 0.3, 0.45)); c.fill_preserve(); _ol(c)
    soft(c, 0, 150, 70, 42, CAPI_BR, 0.85)                         # barriga
    soft(c, 0, 62, 120, 30, CAPI_LN, 0.35)                          # sombra da cabeça no corpo
    glint(c, -70, 92, 26, 12, -0.4, 0.35)
    # ---- cabeça (gira um pouquinho em volta do pescoço) ----
    tilt = E["tilt"] + math.sin(gt * 0.8) * 0.025 + look[0] * att * 0.04
    if mood == "laugh": tilt += math.sin(gt * 16) * 0.05
    c.save(); c.translate(lx * 0.5, 70); c.rotate(tilt); c.translate(0, -70)
    if mood == "laugh": c.translate(0, -abs(math.sin(gt * 16)) * 6)
    wig = math.sin(gt * 2 * math.pi * 0.35) ** 20 * 0.35
    if mood in ("shock", "eita"): wig = 0.25 + math.sin(gt * 30) * 0.06
    for s in (-1, 1):
        c.save(); c.translate(s * 108, -128); c.rotate(s * (0.5 + wig))
        c.save(); c.scale(0.8, 1.0); c.arc(0, 0, 23, 0, 2 * math.pi); c.restore()
        c.set_source(_clay(c, -18, -23, 18, 23, CAPI_MD)); c.fill_preserve(); _ol(c)
        c.save(); c.scale(0.8, 1.0); c.arc(0, 3, 10, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*CAPI_ES); c.fill()
        c.restore()
    _blob(c, 0, -35, 264, 232, 86)
    c.set_source(_clay(c, -132, -151, 132, 81, mix(CAPI_CL, CAPI_MD, 0.25), 0.4, 0.45)); c.fill_preserve(); _ol(c)
    glint(c, -72, -112, 40, 17, -0.45, 0.5)
    glint(c, 92, -60, 10, 26, 0.2, 0.18)
    # topete
    c.set_source_rgb(*CAPI_LN); c.set_line_width(7)
    for dx, h in ((-14, 22), (0, 30), (14, 22)):
        c.move_to(dx, -149); c.line_to(dx + dx * 0.3, -149 - h); c.stroke()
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
    _mouth(c, E["mouth"], talk, gt)
    _eyes(c, E["eyes"], lx, ly, gt, mood)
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
    if prop == "point":
        jab = att * math.sin(clamp(lt - CUR["last_evt"]) * math.pi) * 14
        ex, ey = -215 - jab, 10 - jab * 0.5
        _arm(c, -100, 105, ex, ey, paw=False)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(ex, ey); c.line_to(ex - 34, ey - 22); c.set_line_width(20); c.set_source_rgba(*CAPI_LN, 0.92); c.stroke()
        c.move_to(ex, ey); c.line_to(ex - 34, ey - 22); c.set_line_width(11); c.set_source_rgb(*CAPI_MD); c.stroke()
        c.arc(ex, ey, 22, 0, 2 * math.pi); c.set_source(_clay(c, ex - 22, ey - 22, ex + 22, ey + 22, CAPI_MD)); c.fill_preserve(); _ol(c, 5)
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

def _mouth(c, kind, talk, gt):
    o = clamp(talk)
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
    talking = o > 0.08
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
    if talking or kind == "open":
        oo = max(o, 0.55) if kind == "open" else o
        wide = kind in ("smile", "open")
        opening(20 + 14 * oo + (8 if wide else 0), 8 + 30 * oo, 44, 1 if wide else 0); return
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

def _eyes(c, kind, lx, ly, gt, mood):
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
                er = 15 if k == "dot" else 11
                c.save(); c.translate(x0 + lx, ey + ly); c.scale(0.9, 1.08 * (1 - bl * 0.8))
                c.arc(0, 0, er, 0, 2 * math.pi); c.set_source_rgb(*CAPI_LN); c.fill(); c.restore()
                c.arc(x0 + lx + 6, ey + ly - 6, 5.5, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
                c.arc(x0 + lx - 5, ey + ly + 6, 2.5, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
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

def _brows(c, br, gt, mood, talk):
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
    wall = pap[None, None, :] * (0.955 + 0.03 * light[..., None]) + (1 - pap) * 0.55 * light[..., None]
    # chão: um pouco mais escuro e frio, escurece para a frente
    t = np.clip((yy - FY) / (H - FY), 0, 1)[..., None]
    floor = pap * 0.905 * (1 - 0.07 * t) + np.array([0.0, 0.004, 0.01], np.float32) * (1 - t)
    fl = floor + (1 - pap) * 0.25 * light[..., None] * 0.5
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
        c.set_source_rgba(0, 0, 0, al)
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
    pastel = mix(LIMAO, PAPEL, 0.25)
    # esferas: (x, y, raio, profundidade p/ parallax, desfoque, alpha, flutua, camada)
    specs = [
        (1015, 905, 44, 0.25, 5.0, 0.7, 16, "far"), (110, 980, 30, 0.25, 4.0, 0.65, 12, "far"),
        (690, 455, 20, 0.2, 3.5, 0.55, 10, "far"),
        (965, 1210, 52, 0.6, 0.0, 1.0, 18, "mid"),
        (150, FY - 74, 74, 1.0, 0.0, 1.0, 0, "floor"), (1000, FY - 34, 34, 1.0, 0.0, 1.0, 0, "floor"),
        (70, 1845, 135, 1.7, 14.0, 0.95, 10, "near"), (1050, 175, 100, 1.5, 12.0, 0.9, 10, "near"),
    ]
    _ST["spheres"] = [(x, y, r, dp, al, fl, layer, _sphere(r, pastel if layer != "near" else mix(LIMAO, PAPEL, 0.1), b))
                      for (x, y, r, dp, b, al, fl, layer) in specs]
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

def vignette(surf):
    st = _studio(); surf.flush(); a = _np(surf)
    cv2.multiply(a, st["vig"], dst=a, scale=1 / 255); surf.mark_dirty()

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
        if i == n - 1: SCENES[i](c, lt, gt, dur)
        else: SCENES[i](c, lt, gt)
        for fn, args in FX: fn(c, *args)
        c.restore()
        finish(surf, c, gt)
        if i > 0 and lt < 0.28: wipe(c, -eo(lt / 0.28))
        if i < n - 1 and lt > dur - 0.18: wipe(c, eo((lt - (dur - 0.18)) / 0.18))
        if i == n - 1 and last_fade:
            fa = clamp((lt - (dur - 0.5)) / 0.5)
            if fa > 0: c.set_source_rgba(*BG, fa); c.paint()
        vignette(surf)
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
