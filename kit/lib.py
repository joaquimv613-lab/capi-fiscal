import json, math, subprocess, sys, os, random
import cairocffi as cairo

W, H, FPS = 1080, 1920, 30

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
CAPI_CL = hx("#C98E5E"); CAPI_MD = hx("#A96C40"); CAPI_ES = hx("#7E4B2A"); CAPI_LN = hx("#3A2414")
CAPI_BR = hx("#E8C39A")
# nomes antigos (cenas)
BG, INK, GRAY, LIME, ORANGE, GREEN, RED, WHITE, PINK = PAPEL, TINTA, CINZA, LIMAO, IMPOSTO, CREDITO, ALERTA, BRANCO, ROSA

# ---------------- estado de render ----------------
CUR = {"start": 0.0, "lt": 0.0, "scene": 0}
EVENTS = []; _EVK = set()
def log(kind, t0):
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

def shadow(c, x, y, w, h, r, a=1.0):
    for i, al in enumerate([0.05, 0.04, 0.03]):
        e = 6 + i * 10
        rrect(c, x - e / 2, y + 14 + i * 6 - e / 2, w + e, h + e, r + e / 2)
        c.set_source_rgba(0, 0, 0, al * a); c.fill()

def card(c, x, y, w, h, r=44, fill=WHITE, a=1.0):
    shadow(c, x, y, w, h, r, a)
    rrect(c, x, y, w, h, r); c.set_source_rgba(*fill, a); c.fill()

def font(c, weight, size):
    c.select_font_face({"black": "Inter Black", "xb": "Inter ExtraBold", "sb": "Inter SemiBold"}[weight])
    c.set_font_size(size)
def tw(c, s): return c.text_extents(s)[4]

def text(c, s, x, y, size, col=INK, weight="black", anchor="l", a=1.0):
    font(c, weight, size); w = tw(c, s)
    if anchor == "c": x -= w / 2
    elif anchor == "r": x -= w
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
    p = prog(lt, t0, d)
    if p <= 0: return
    log("tick", t0)
    c.save(); c.translate(0, dy * (1 - eo(p)))
    c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(eo(p * 1.4))
    c.restore()

CONF_COLS = [LIMAO, IMPOSTO, CREDITO, TINTA, hx("#7FB2FF")]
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
        c.save(); c.translate(px, py); c.rotate(rnd.uniform(0, 6) + age * rnd.uniform(-9, 9))
        s = rnd.uniform(12, 22)
        rrect(c, -s / 2, -s / 4, s, s / 2, 4)
        c.set_source_rgba(*CONF_COLS[k % len(CONF_COLS)], a); c.fill(); c.restore()

def highlight_word(c, lt, t0, s, x, y, size, col=INK, hl=LIME, weight="black", anchor="l", burst=True):
    font(c, weight, size); w = tw(c, s)
    if anchor == "c": x -= w / 2
    p = eo(prog(lt, t0, 0.35))
    if p > 0:
        log("ding", t0)
        pad = size * 0.12
        rrect(c, x - pad, y - size * 0.78, (w + 2 * pad) * p, size * 0.98, 14)
        c.set_source_rgb(*hl); c.fill()
    font(c, weight, size)
    c.move_to(x, y); c.set_source_rgb(*col); c.show_text(s); c.new_path()
    if burst and p > 0: FX.append((confetti, (lt, t0 + 0.12, x + w + 10, y - size * 0.4)))

FX = []  # efeitos desenhados por cima, no fim do quadro

def pill(c, s, x, y, size=34, bg=INK, fg=WHITE, anchor="l", a=1.0):
    font(c, "xb", size)
    w = tw(c, s); ph = size * 1.9; pw = w + size * 1.4
    if anchor == "c": x -= pw / 2
    rrect(c, x, y, pw, ph, ph / 2); c.set_source_rgba(*bg, a); c.fill()
    c.move_to(x + size * 0.7, y + ph / 2 + size * 0.36); c.set_source_rgba(*fg, a); c.show_text(s)
    return pw, ph

# ---------------- MASCOTE: CAPI, a capivara contadora ----------------
def _blob(c, cx, cy, w, h, r):
    rrect(c, cx - w / 2, cy - h / 2, w, h, r)

def _fur(c, x0, y0, x1, y1):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgb(0, *CAPI_CL); g.add_color_stop_rgb(1, *CAPI_MD)
    return g

def capi(c, cx, cy, sc, gt, mood="neutral", shake=0.0, arms_up=False, wave=False):
    lt = CUR["lt"]
    ent = eb(prog(lt, 0.0, 0.45)) if CUR["scene"] > 0 or lt < 1 else 1
    if ent <= 0: return
    c.save()
    bob = math.sin(gt * 2 * math.pi * 0.7)
    sx = math.sin(gt * 60) * 10 * shake
    c.translate(cx + sx, cy + bob * 8)
    c.scale(sc * ent, sc * ent)
    # squash & stretch
    c.translate(0, 200); c.scale(1 + bob * 0.015, 1 - bob * 0.015); c.translate(0, -200)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    LW = 8
    # sombra no chão
    c.save(); c.translate(0, 212); c.scale(1, 0.2)
    c.arc(0, 0, 135, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 0.11); c.fill(); c.restore()
    # pernas
    for lx in (-62, 62):
        _blob(c, lx, 188, 62, 52, 26); c.set_source(_fur(c, 0, 160, 0, 215)); c.fill_preserve()
        c.set_source_rgb(*CAPI_LN); c.set_line_width(LW); c.stroke()
    # braços (atrás do corpo)
    def arm(x0, y0, x1, y1):
        c.set_line_width(46); c.set_source_rgb(*CAPI_LN); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
        c.set_line_width(46 - 2 * LW); c.set_source_rgb(*CAPI_MD); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    if wave:
        a = math.sin(gt * 2 * math.pi * 2.2) * 0.5
        arm(-105, 110, -140, 175)
        ex, ey = 105 + math.cos(-0.75 + a) * 115, 100 + math.sin(-0.75 + a) * 115
        arm(105, 100, ex, ey)
    elif arms_up:
        f = math.sin(gt * 2 * math.pi * 1.6) * 10
        arm(-100, 105, -170, 15 + f); arm(100, 105, 170, 15 - f)
    else:
        arm(-105, 110, -140, 175); arm(105, 110, 140, 175)
    # corpo
    _blob(c, 0, 128, 236, 160, 76); c.set_source(_fur(c, -100, 50, 100, 210)); c.fill_preserve()
    c.set_source_rgb(*CAPI_LN); c.set_line_width(LW); c.stroke()
    c.save(); c.translate(0, 145); c.scale(1, 0.62); c.arc(0, 0, 72, 0, 2 * math.pi)
    c.set_source_rgba(*CAPI_BR, 0.9); c.fill(); c.restore()
    # orelhas (balançam)
    wig = math.sin(gt * 2 * math.pi * 0.35) ** 20 * 0.35
    for s in (-1, 1):
        c.save(); c.translate(s * 108, -128); c.rotate(s * (0.5 + wig))
        c.save(); c.scale(0.8, 1.0); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*CAPI_MD); c.fill_preserve(); c.set_source_rgb(*CAPI_LN); c.set_line_width(LW); c.stroke()
        c.save(); c.scale(0.8, 1.0); c.arc(0, 3, 10, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*CAPI_ES); c.fill()
        c.restore()
    # cabeça (caixinha arredondada, bem capivara)
    _blob(c, 0, -35, 262, 230, 84)
    c.set_source(_fur(c, -120, -150, 120, 80)); c.fill_preserve()
    c.set_source_rgb(*CAPI_LN); c.set_line_width(LW); c.stroke()
    # brilho de massinha
    c.save(); c.translate(-78, -105); c.rotate(-0.5); c.scale(1.6, 0.7)
    c.arc(0, 0, 18, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.45); c.fill(); c.restore()
    # topete
    c.set_source_rgb(*CAPI_LN); c.set_line_width(7)
    for dx, h in ((-14, 22), (0, 30), (14, 22)):
        c.move_to(dx, -148); c.line_to(dx + dx * 0.3, -148 - h); c.stroke()
    # focinho
    _blob(c, 0, 22, 196, 108, 50); c.set_source_rgb(*hx("#93603B")); c.fill_preserve()
    c.set_source_rgb(*CAPI_LN); c.set_line_width(6); c.stroke()
    for s in (-1, 1):
        c.save(); c.translate(s * 34, 2); c.rotate(s * 0.35); c.scale(1.5, 0.6); c.arc(0, 0, 10, 0, 2 * math.pi)
        c.set_source_rgb(*CAPI_LN); c.fill(); c.restore()
    # boca
    c.set_source_rgb(*CAPI_LN); c.set_line_width(6)
    if mood == "shock":
        c.save(); c.translate(0, 48); c.scale(0.8, 1.05); c.arc(0, 0, 13, 0, 2 * math.pi); c.fill(); c.restore()
    elif mood == "happy":
        c.new_path(); c.move_to(-26, 36); c.curve_to(-13, 64, 13, 64, 26, 36); c.close_path()
        c.fill_preserve(); c.stroke()
        c.save(); c.translate(0, 53); c.scale(1, 0.5); c.arc(0, 0, 10, 0, math.pi); c.set_source_rgb(*ROSA); c.fill(); c.restore()
    elif mood == "think":
        c.new_path(); c.move_to(-16, 48); c.line_to(16, 42); c.stroke()
    else:
        c.new_path(); c.move_to(-22, 40); c.curve_to(-11, 52, 0, 52, 0, 42); c.curve_to(0, 52, 11, 52, 22, 40); c.stroke()
    # bochechas
    for s in (-1, 1):
        c.save(); c.translate(s * 104, -20); c.scale(1.3, 0.75); c.arc(0, 0, 16, 0, 2 * math.pi)
        c.set_source_rgba(*ROSA, 0.75); c.fill(); c.restore()
    # olhos
    ey = -78; blink = (gt % 3.4) > 3.27
    if mood == "happy":
        c.set_source_rgb(*CAPI_LN); c.set_line_width(9)
        for s in (-1, 1):
            c.new_sub_path(); c.arc(s * 50, ey + 8, 15, math.pi * 1.1, math.pi * 1.9); c.stroke()
    elif blink:
        c.set_source_rgb(*CAPI_LN); c.set_line_width(8)
        for s in (-1, 1):
            c.new_path(); c.move_to(s * 50 - 14, ey); c.line_to(s * 50 + 14, ey); c.stroke()
    else:
        er = 20 if mood == "shock" else 15
        lk = (5, -6) if mood == "think" else (0, 0)
        for s in (-1, 1):
            c.save(); c.translate(s * 50 + lk[0], ey + lk[1]); c.scale(0.9, 1.08)
            c.arc(0, 0, er, 0, 2 * math.pi); c.set_source_rgb(*CAPI_LN); c.fill(); c.restore()
            c.arc(s * 50 + lk[0] + 6, ey + lk[1] - 7, 5.5, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    # óculos redondos de contador
    c.set_source_rgb(*TINTA); c.set_line_width(6)
    for s in (-1, 1):
        c.new_sub_path(); c.arc(s * 50, ey, 33, 0, 2 * math.pi); c.stroke()
        c.new_sub_path(); c.arc(s * 50, ey, 33, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.12); c.fill()
        c.set_source_rgb(*TINTA)
    c.new_path(); c.move_to(-17, ey - 4); c.curve_to(-6, ey - 12, 6, ey - 12, 17, ey - 4); c.stroke()
    # gravata borboleta verde-limão
    c.save(); c.translate(0, 98)
    for s in (-1, 1):
        c.new_path(); c.move_to(0, 0); c.line_to(s * 44, -22); c.curve_to(s * 52, -10, s * 52, 10, s * 44, 22); c.close_path()
        c.set_source_rgb(*LIMAO); c.fill_preserve(); c.set_source_rgb(*TINTA); c.set_line_width(5); c.stroke()
    _blob(c, 0, 0, 24, 26, 9); c.set_source_rgb(*LIMAO); c.fill_preserve(); c.set_source_rgb(*TINTA); c.stroke()
    c.restore()
    c.restore()

notinha = capi  # as cenas antigas chamam notinha()

# ---------------- fundo e transição ----------------
def background(c, gt):
    c.set_source_rgb(*BG); c.paint()
    off = (gt * 12) % 60
    c.set_source_rgba(0, 0, 0, 0.045)
    for yy in range(40, H + 60, 60):
        for xx in range(40, W, 60):
            c.arc(xx, yy - off, 2.6, 0, 2 * math.pi); c.fill()
    for i, (bx, by, br) in enumerate([(160, 1500, 90), (950, 620, 60), (880, 1480, 40)]):
        y = by + math.sin(gt * 0.9 + i * 2) * 18
        x = bx + math.cos(gt * 0.6 + i) * 12
        c.arc(x, y, br, 0, 2 * math.pi); c.set_source_rgba(*LIME, 0.28); c.fill()

def wipe(c, cover):
    """cover: 0..1 (entrando de baixo) ou -1..0 (saindo por cima)"""
    if cover == 0: return
    if cover > 0: y0, y1 = H * (1 - cover), H
    else: y0, y1 = 0, H * (1 + cover)
    if y1 - y0 < 1: return
    c.rectangle(0, y0, W, y1 - y0); c.set_source_rgb(*LIMAO); c.fill()
    edge = y0 if cover > 0 else y1 - 18
    c.rectangle(0, edge, W, 18); c.set_source_rgb(*TINTA); c.fill()
    # mini logo no meio da cortina
    my = (y0 + y1) / 2
    if y1 - y0 > 300:
        text(c, "REFORMA TRIBUTÁRIA", W / 2, my + 20, 56, TINTA, "black", anchor="c")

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
        CUR["lt"] = lt
        FX.clear()
        background(c, gt); header(c, gt)
        c.save()
        z = 1 + 0.018 * clamp(lt / dur)
        c.translate(W / 2, H * 0.55); c.scale(z, z); c.translate(-W / 2, -H * 0.55)
        if i == n - 1: SCENES[i](c, lt, gt, dur)
        else: SCENES[i](c, lt, gt)
        for fn, args in FX: fn(c, *args)
        c.restore()
        if i > 0 and lt < 0.28: wipe(c, -eo(lt / 0.28))
        if i < n - 1 and lt > dur - 0.18: wipe(c, eo((lt - (dur - 0.18)) / 0.18))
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
