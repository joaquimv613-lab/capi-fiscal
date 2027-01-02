"""Modelos de cena da série Capi Fiscal.

Cada cena do episódio (JSON) tem um "tipo" e os campos do modelo. Os elementos
aparecem ao longo da fala da cena; "em" (0 a 1) num elemento fixa o momento.
"""
import math, os
import numpy as np
from lib import *

COR = {"tinta": TINTA, "cinza": CINZA, "limao": DESTAQUE, "destaque": DESTAQUE, "imposto": IMPOSTO,
       "credito": CREDITO, "alerta": ALERTA, "branco": BRANCO}
# humor do roteiro -> rosto depois do momento forte; ANTES = rosto até lá; OBJETO = gesto/objeto na mão
HUMOR = {"normal": "neutral", "feliz": "happy", "susto": "shock", "pensando": "think",
         "comemora": "happy", "tchau": "happy", "piscadinha": "wink", "rindo": "laugh", "eita": "eita",
         "apontando": "happy", "calculadora": "happy", "nota": "happy", "estrelinhas": "star",
         "bravo": "angry", "duvida": "doubt"}
ANTES = {"susto": "think", "pensando": "neutral", "eita": "doubt", "duvida": "neutral", "bravo": "think",
         "estrelinhas": "happy", "rindo": "happy", "piscadinha": "happy", "comemora": "happy", "tchau": "happy"}
OBJETO = {"apontando": "point", "calculadora": "calc", "nota": "nota"}
# topo dos efeitos acima da cabeça (em unidades de escala da Capi, a partir do centro do corpo):
# "?" da dúvida e bolhas do pensando; os outros rostos ficam dentro dos 250 que o render já reserva
FX_TOPO = {"doubt": 330, "think": 280}
# Capi 2.0: o topo vem do próprio sprite (cabeça + "?", bolhas, sinais do susto, lâmpada...), medido uma vez
CAPI2 = os.environ.get("CAPI", "2") != "1"
_TOPO2 = {}


def topo_sprite(est):
    """topo do sprite do humor `est` da Capi 2.0, nas mesmas unidades do FX_TOPO (acima do centro do corpo)."""
    import mascote
    if est not in mascote.ESTADOS: est = "normal"
    if est not in _TOPO2:
        from PIL import Image
        nomes = [f"{est}_{k}" for k in range(mascote.LOOP[est])] if est in mascote.LOOP else [est]
        t = 0
        for n in nomes:
            al = np.asarray(Image.open(f"{mascote.PASTA}/sprites/{n}.webp").convert("RGBA"))[..., 3]
            ys = np.where((al > 20).any(axis=1))[0]
            if len(ys): t = max(t, (mascote.PE - ys[0]) * 462 / mascote.ALTURA - 212)
        _TOPO2[est] = t
    return _TOPO2[est]


def estado_capi2(estado, mood, prop=None, wave=False, arms_up=False):
    """o mesmo humor que kit/mascote.py desenha para esses argumentos."""
    import mascote
    return estado or mascote.DE_PROP.get(prop) or ("tchau" if wave else "comemora" if arms_up else mascote.DE_MOOD.get(mood, "normal"))
# Capi 2.0: humores que valem a cena inteira (gesto ou objeto na mão); os outros entram no momento forte da cena
CENA_TODA = {"tchau", "apontando", "calculadora", "nota", "lupa", "prazo", "imposto", "real", "grafico", "certo",
             "errado", "notebook", "cafe", "colete", "placa", "confiante", "normal"}
ANTES_2 = {"ideia": "pensando", "triste": "normal", "tonto": "duvida", "desconfiado": "pensando", "atencao": "normal"}
LX, RX = 90, 990
CW = RX - LX
MX = W / 2          # tudo centralizado no meio da tela


def cor(n, padrao=TINTA):
    return COR.get(n or "", padrao)


def fit(c, s, weight, maxsize, maxw, minsize=34):
    s = s.upper(); size = maxsize
    while size > minsize:
        font(c, weight, size)
        if tw(c, s) <= maxw: break
        size -= 2
    return size


def wrap(c, s, weight, size, maxw):
    s = s.upper(); font(c, weight, size)
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(c, t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


class Tempo:
    """Distribui os momentos de entrada dos elementos ao longo da fala."""
    def __init__(self, cena_tl, n):
        s = cena_tl["sents"]
        self.S = s[-1]["start"] + s[-1]["dur"] - cena_tl["start"]
        self.n = max(1, n)
        self.k = 0

    def proximo(self, el=None):
        if isinstance(el, dict) and "em" in el:
            t = float(el["em"]) * self.S
        else:
            t = 0.05 + (self.k / self.n) * 0.85 * self.S
        self.k += 1
        return max(0.05, t)


def capi_final(c, spec, lt, gt, S, padrao="baixo", alto=False):
    humor = spec.get("capi", "normal")
    mood_fim = HUMOR.get(humor, "neutral")
    t_at = S * 0.7
    ativo = lt > t_at
    mood = mood_fim if ativo else ANTES.get(humor, "neutral")
    pos = spec.get("capi_pos", padrao)
    look = (-1.0, -0.8)
    # a Capi é a protagonista: sempre em pé no chão; "centro" = grande, em primeiro plano
    if pos == "centro": sc = 1.25; x = W / 2; look = (-0.4, -1.0)
    else: sc = 0.84; x = 780
    y = FY - 212 * sc
    react = clamp((lt - t_at) / 0.35) if ativo else 0
    shake = clamp(1 - (lt - t_at) / 0.6) if (ativo and humor in ("susto", "eita")) else 0
    capi(c, x, y, sc, gt, mood, shake=shake, look=look, react=react if react < 1 else 0,
         arms_up=(ativo and humor == "comemora"), hop=(ativo and humor == "comemora"),
         wave=(humor == "tchau"), prop=OBJETO.get(humor),
         estado=humor if (ativo or humor in CENA_TODA) else ANTES_2.get(humor), desde=lt - t_at if ativo else 9.0)
    # o render põe a legenda logo acima da cabeça (topo = cy - 250*sc), mas o "?" da dúvida e as bolhas
    # do pensando passam disso e encostavam na legenda: sobe a "caixa" da Capi o que esses efeitos ocupam
    # (vale o rosto de antes e o de depois do momento forte, porque a legenda fica no mesmo lugar a cena toda).
    # Na Capi 2.0 os efeitos estão no sprite e têm outra altura (o susto e a lâmpada da ideia passam dos 250 e
    # o "?" fica mais baixo que no vetor), então o topo é medido no sprite; FX_TOPO vale só para a Capi antiga.
    if CAPI2:   # Capi 2.0: mede o sprite de antes e o de depois do momento forte
        antes = estado_capi2(humor if humor in CENA_TODA else ANTES_2.get(humor), ANTES.get(humor, "neutral"),
                             OBJETO.get(humor), humor == "tchau")
        depois = estado_capi2(humor, mood_fim, OBJETO.get(humor), humor == "tchau", humor == "comemora")
        # o render reserva 24 acima do topo (folga do vetor); no sprite 14 bastam para a respiração e o "pop"
        topo = max(topo_sprite(antes), topo_sprite(depois)) - 10
    else:
        topo = max(FX_TOPO.get(m, 250) for m in (mood_fim, ANTES.get(humor, "neutral")))
    if topo > 250: CUR["capi_box"] = (x, y - (topo - 250) * sc, sc)


def pill_topo(c, spec, lt):
    p = spec.get("selo")
    if not p: return
    txt = p["texto"] if isinstance(p, dict) else p
    col = cor(p.get("cor") if isinstance(p, dict) else None, TINTA)
    fg = TINTA if col == LIMAO else BRANCO
    pop(c, lt, 0.05, MX, 556, lambda: pill(c, txt.upper(), MX, 520, 36, bg=col, fg=fg, anchor="c"))


def bar3d(c, x, y, w, h, col):
    """barra com volume: face da frente com luz, lateral e topo em perspectiva."""
    d = min(22, w * 0.14)
    c.set_source_rgba(0, 0, 0, 0.10); rrect(c, x + 6, y + 10, w + d, h, 18); c.fill()
    c.new_path(); c.move_to(x + w - 4, y + 8); c.line_to(x + w + d, y - d + 8); c.line_to(x + w + d, y + h - d); c.line_to(x + w - 4, y + h); c.close_path()
    c.set_source_rgb(*lit(col, -0.3)); c.fill()
    c.new_path(); c.move_to(x + 10, y); c.line_to(x + 10 + d, y - d); c.line_to(x + w + d, y - d); c.line_to(x + w, y); c.close_path()
    c.set_source_rgb(*lit(col, 0.3)); c.fill()
    rrect(c, x, y, w, h, 18)
    g = cairo.LinearGradient(x, 0, x + w, 0)
    g.add_color_stop_rgb(0, *lit(col, 0.18)); g.add_color_stop_rgb(0.5, *col); g.add_color_stop_rgb(1, *lit(col, -0.1))
    c.set_source(g); c.fill()
    glint(c, x + w * 0.28, y + min(h, 300) * 0.3, w * 0.1, min(h, 300) * 0.25, 0, 0.35)


# ---------------- modelos ----------------

def m_gancho(spec, ctl):
    peq = spec.get("pequeno", [])
    gr = spec.get("grande", [])
    dest = spec.get("destaque")
    selo = spec.get("selo_meio")
    n = len(peq) + len(gr) + (1 if dest else 0) + (1 if selo else 0)
    T = Tempo(ctl, n)
    tp = [T.proximo() for _ in peq]
    ts = T.proximo() if selo else None
    tg = [T.proximo() for _ in gr]
    td = T.proximo({"em": spec.get("destaque_em", 0.8)}) if dest else None
    def f(c, lt, gt, *a):
        y = 560
        for s, t in zip(peq, tp):
            sz = fit(c, s.upper(), "xb", 64, CW)
            slide(c, lt, t, lambda s=s, y=y, sz=sz: text(c, s.upper(), MX, y, sz, CINZA, "xb", anchor="c")); y += 80
        if selo:
            yy = y - 20
            pop(c, lt, ts, MX, yy + 36, lambda: pill(c, selo.upper(), MX, yy, 38, bg=IMPOSTO, anchor="c")); y += 70
        y += 120
        allg = [g.upper() for g in gr] + ([dest.upper()] if dest else [])
        sz = min(fit(c, g, "black", 150, CW) for g in allg) if allg else 150
        for g, t in zip(gr, tg):
            slide(c, lt, t, lambda g=g, y=y: text(c, g.upper(), MX, y, sz, TINTA, anchor="c"), giro="x"); y += sz + 4
        if dest:
            slide(c, lt, td - 0.05, lambda y=y: highlight_word(c, lt, td + 0.1, dest.upper(), MX, y, sz, anchor="c"), dy=40, d=0.3)
        capi_final(c, spec, lt, gt, td or T.S * 0.8, padrao="centro")
    return f


def m_frase(spec, ctl):
    linhas = spec.get("linhas", [])
    dest = spec.get("destaque")
    cs = spec.get("card")
    n = len(linhas) + (1 if dest else 0) + (1 if cs else 0)
    T = Tempo(ctl, n)
    tc = T.proximo(cs) if cs else None
    tl = [T.proximo(l) for l in linhas]   # linha pode ser {"texto": ..., "em": 0.3} (docs/roteiro.md)
    linhas = [l["texto"] if isinstance(l, dict) else l for l in linhas]
    td = T.proximo({"em": spec.get("destaque_em", 0.75)}) if dest else None
    def f(c, lt, gt, *a):
        pill_topo(c, spec, lt)
        y = 760
        if cs:
            def crd():
                ccol = cor(cs.get("cor"), TINTA)
                card(c, LX, 640, CW, 330)
                text(c, cs.get("rotulo", "").upper(), MX, 730, 40, CINZA, "xb", anchor="c")
                vs = fit(c, cs.get("valor", ""), "black", 150, CW - 120)
                text(c, cs.get("valor", "").upper(), MX, 900, vs, ccol, anchor="c")
            slide(c, lt, tc, crd, giro="y")
            y = 1100
        mx = 110 if not cs else 92
        sz = min([fit(c, l.upper(), "black", mx, CW) for l in linhas] or [mx])
        for s, t in zip(linhas, tl):
            slide(c, lt, t, lambda s=s, y=y: text(c, s.upper(), MX, y, sz, cor(spec.get("cor_linhas"), TINTA), anchor="c")); y += sz + 16
        if dest:
            dc = spec.get("destaque_cor")
            hl, fg = (cor(dc), BRANCO) if dc in ("alerta", "credito", "imposto") else (LIMAO, TINTA)
            dsz = min(sz, mx)
            dl = wrap(c, dest.upper(), "black", dsz, CW - 30)
            while len(dl) > 2 and dsz > 60:
                dsz -= 4; dl = wrap(c, dest.upper(), "black", dsz, CW - 30)
            for k, d in enumerate(dl):
                yy = y + k * (dsz + 22)
                slide(c, lt, td + k * 0.15, lambda d=d, yy=yy, k=k: highlight_word(c, lt, td + 0.15 + k * 0.15, d, MX, yy, dsz, col=fg, hl=hl, anchor="c", burst=(k == len(dl) - 1)), dy=40)
        capi_final(c, spec, lt, gt, T.S, padrao="baixo", alto=bool(cs))
    return f


def badge_titulo(c, num, titulo, y=560):
    ex = 125 if num else 0
    sz = fit(c, titulo.upper(), "black", 72, CW - ex)
    font(c, "black", sz); tot = ex + tw(c, titulo.upper())
    x = MX - tot / 2
    if num:
        ball(c, x + 50, y, 50, TINTA)
        text(c, str(num), x + 50, y + 24, 66, LIMAO, "black", anchor="c", depth=False)
    text(c, titulo.upper(), x + ex, y + 26, sz)


def par_cabe(c, rot, wr, val, wv, maxsize, minsize=34):
    """tamanho para rótulo (à esquerda) e valor (à direita) caberem na linha do card sem encostar."""
    size = maxsize
    while size > minsize:
        font(c, wr, size); a = tw(c, rot) + size * 0.3     # folga do realce âmbar do total
        font(c, wv, size); b = tw(c, val)
        if a + b + 50 <= CW - 120: break
        size -= 2
    return size


def m_conta(spec, ctl):
    linhas = spec.get("linhas", [])
    nota = spec.get("nota")
    tit = spec.get("titulo")
    T = Tempo(ctl, len(linhas) + (1 if nota else 0))
    tl = [T.proximo(l) for l in linhas]
    tn = T.proximo() if nota else None
    rows_h = [150 if not l.get("total") else 165 for l in linhas]
    selo_e_tit = bool(tit and spec.get("selo"))
    ty = 680 if selo_e_tit else 560            # com selo, o título desce para baixo do selo (y=520)
    top = (ty + 120) if tit else 660
    # menor tamanho lado a lado do card: abaixo de 48 px a cena passa para o layout empilhado
    _c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))
    rv = [(l["rotulo"].upper(), l.get("valor", "").upper()) for l in linhas]
    sz_l = min([par_cabe(_c, r, "xb", v, "black", 62) for (r, v), l in zip(rv, linhas) if not l.get("total")] or [62])
    sz_t = min([par_cabe(_c, r, "black", v, "black", 70) for (r, v), l in zip(rv, linhas) if l.get("total")] or [70])
    # lado a lado pequeno demais (< 48 px): empilha rótulo em cima e valor embaixo, centralizados e maiores
    empilha = bool(linhas) and min(sz_l, sz_t) < 48
    limite = 1374 if nota else 1480            # fundo do card; a nota (≈116 px) fica acima de y≈1490
    if empilha:
        rs = min(fit(_c, r, "black" if l.get("total") else "xb", 46, CW - 120) for (r, v), l in zip(rv, linhas))
        vs = min(fit(_c, v, "black", 66, CW - 120) for r, v in rv)
        def alturas(rs, vs): return [rs + vs + 40 + (15 if l.get("total") else 0) for l in linhas]
        while top + sum(alturas(rs, vs)) + 40 > limite and vs > 50:
            vs -= 2; rs = min(rs, max(36, vs - 18))
        rows_h = alturas(rs, vs)
        h = sum(rows_h) + 40
    else:
        if selo_e_tit and nota:                # card desceu 120: encolhe as linhas se a nota passaria de y≈1490
            sobra = (top + sum(rows_h) + 80) - limite
            if sobra > 0:
                corte = min(25, -(-sobra // max(1, len(linhas))))
                rows_h = [rh - corte for rh in rows_h]
        h = sum(rows_h) + 80
    def f(c, lt, gt, *a):
        if tit:
            if selo_e_tit: pill_topo(c, spec, lt)
            slide(c, lt, 0.05, lambda: badge_titulo(c, spec.get("numero"), tit, y=ty))
        else:
            pill_topo(c, spec, lt)
        if tl and lt >= tl[0] - 0.15:
            slide(c, lt, tl[0] - 0.15, lambda: card(c, LX, top, CW, h), d=0.35, giro="y")
        y = top + (20 if empilha else 120)
        for k, (l, t, rh) in enumerate(zip(linhas, tl, rows_h)):
            col = cor(l.get("cor"), TINTA)
            def row(l=l, y=y, col=col, t=t, k=k, rh=rh):
                rot, val = l["rotulo"].upper(), l.get("valor", "").upper()
                if empilha:
                    tot = l.get("total")
                    if k:   # divisória entre as linhas (mais forte antes do total)
                        c.set_source_rgba(0, 0, 0, 0.15 if tot else 0.07); c.rectangle(LX + 60, y - 2, CW - 120, 4 if tot else 3); c.fill()
                    yr = y + 20 + (15 if tot else 0) + rs * 0.75; yv = yr + 12 + vs * 0.75
                    if tot:
                        highlight_word(c, lt, t + 0.2, rot, MX, yr, rs, anchor="c", burst=l.get("cor") != "alerta")
                    else:
                        text(c, rot, MX, yr, rs, TINTA, "xb", anchor="c")
                    text(c, val, MX, yv + 4, vs, col, "black", anchor="c")
                elif l.get("total"):
                    c.set_source_rgba(0, 0, 0, 0.15); c.rectangle(LX + 60, y - 90, CW - 120, 5); c.fill()
                    sz = par_cabe(c, rot, "black", val, "black", 70)
                    # o total respeita a "cor" do JSON; total de erro (alerta) não solta confete
                    highlight_word(c, lt, t + 0.2, rot, LX + 60, y + 15, sz, burst=l.get("cor") != "alerta")
                    text(c, val, RX - 60, y + 15, sz, col, "black", anchor="r")
                else:
                    sz = par_cabe(c, rot, "xb", val, "black", 62)
                    text(c, rot, LX + 60, y, sz, col, "xb")
                    text(c, val, RX - 60, y, sz, col, "black", anchor="r")
            if lt >= t: slide(c, lt, t, row, dy=30, giro="x")
            y += rh
        if nota:
            ncol = cor(spec.get("nota_cor"), CREDITO)
            pop(c, lt, tn, MX, top + h + 70, lambda: pill(c, nota.upper(), MX, top + h + 35, 40, bg=ncol, anchor="c"))
        capi_final(c, spec, lt, gt, T.S, padrao="topo" if tit else "baixo", alto=True)
    return f


def m_comparacao(spec, ctl):
    tit = spec.get("titulo", [])
    barras = spec.get("barras", [])[:3]
    T = Tempo(ctl, len(tit) + 1)
    tt = [T.proximo() for _ in tit]
    tb = T.proximo({"em": spec.get("barras_em", 0.6)})
    def f(c, lt, gt, *a):
        pill_topo(c, spec, lt)
        y = 700
        sz = min([fit(c, s.upper(), "black", 84, CW) for s in tit] or [84])
        for s, t in zip(tit, tt):
            slide(c, lt, t, lambda s=s, y=y: text(c, s.upper(), MX, y, sz, anchor="c")); y += sz + 16
        p = eo(prog(lt, tb, 0.9))
        if p > 0 and barras:
            n = len(barras); gap = 40; bw = (CW - 80 - gap * (n - 1)) / n
            base, maxh = 1470, 1470 - y - 40
            vmax = max(b["valor"] for b in barras)
            for k, b in enumerate(barras):
                x = LX + 40 + k * (bw + gap)
                h = max(40, maxh * b["valor"] / vmax) * p
                col = cor(b.get("cor"), CREDITO)
                bar3d(c, x, base - h, bw, h, col)
                txt = b.get("texto", str(b["valor"]))
                if p > 0.5:
                    s2 = fit(c, txt, "black", 64, bw - 20)
                    text(c, txt.upper(), x + bw / 2, base - h + s2 + 20, s2, BRANCO, "black", anchor="c", a=clamp((p - 0.5) * 2))
                s3 = fit(c, b.get("rotulo", ""), "xb", 44, bw + gap - 10, 26)
                text(c, b.get("rotulo", "").upper(), x + bw / 2, base + 60, s3, col, "xb", anchor="c")
        capi_final(c, spec, lt, gt, T.S, padrao="topo")
    return f


def m_passos(spec, ctl):
    passos = spec.get("passos", [])[:4]
    tit = spec.get("titulo"); risc = spec.get("riscado")
    T = Tempo(ctl, len(passos) + 1)
    tt = T.proximo()
    tp = [T.proximo(p) for p in passos]
    # 4 passos + riscado passavam de y≈1500 e o conteúdo não cabia acima da legenda (encostava nela):
    # só nesse caso os cartões ficam um pouco mais baixos e mais juntos, terminando em y≈1490
    y_ini = 700 + (110 if risc else 0) + (60 if tit else 0) + 40
    passo, ch = 175, 140
    if len(passos) > 1 and y_ini + (len(passos) - 1) * passo + ch > 1500:
        ch = 124; passo = max(ch + 24, (1490 - y_ini - ch) / (len(passos) - 1))
    def f(c, lt, gt, *a):
        pill_topo(c, spec, lt)
        y = 700
        if risc:
            def r():
                sz = fit(c, risc.upper(), "black", 92, CW - 40)
                x, w = text(c, risc.upper(), MX, y, sz, anchor="c")
                ps = eo(prog(lt, tt + 0.4, 0.35))
                if ps > 0:
                    c.set_source_rgb(*ALERTA); c.set_line_width(max(5, sz * 0.09)); c.set_line_cap(cairo.LINE_CAP_ROUND)
                    c.move_to(x - 10, y - sz * 0.35); c.line_to(x - 10 + (w + 20) * ps, y - sz * 0.35); c.stroke()
            slide(c, lt, 0.15, r); y += 110
        if tit:
            szt = fit(c, tit.upper(), "black", 92, CW)
            slide(c, lt, tt, lambda y=y: text(c, tit.upper(), MX, y, szt, ALERTA if risc else TINTA, anchor="c"), dy=30); y += 60
        y += 40
        labs = [(p["texto"] if isinstance(p, dict) else p).upper() for p in passos]
        s2 = min([fit(c, l, "xb", 54, CW - 190) for l in labs] or [54])   # mesmo tamanho em todos os passos
        for k, (p, t) in enumerate(zip(passos, tp)):
            lab = labs[k]
            fill = LIMAO if k == len(passos) - 1 else BRANCO
            def st(lab=lab, y=y, k=k, fill=fill):
                card(c, LX, y, CW, ch, 36, fill=fill)
                font(c, "xb", s2); gw = 84 + 26 + tw(c, lab); gx = MX - gw / 2     # bolinha + texto, centralizados
                ball(c, gx + 42, y + ch / 2, 42, TINTA)
                text(c, str(k + 1), gx + 42, y + ch / 2 + 20, 54, BRANCO, "black", anchor="c", depth=False)
                text(c, lab, gx + 110, y + ch / 2 + s2 * 0.36, s2, TINTA, "xb")
            if lt >= t: slide(c, lt, t, st, dy=40, giro="y" if k % 2 == 0 else "x")
            y += passo
        capi_final(c, spec, lt, gt, T.S, padrao="baixo", alto=True)
    return f


def m_linha_tempo(spec, ctl):
    itens = spec.get("itens", [])[:5]
    tit = spec.get("titulo")
    T = Tempo(ctl, len(itens) + 1)
    tt = T.proximo()
    ti = [T.proximo(i) for i in itens]
    def f(c, lt, gt, *a):
        pill_topo(c, spec, lt)
        y0 = 560
        if tit:
            szt = fit(c, tit.upper(), "black", 84, CW)
            slide(c, lt, tt, lambda: text(c, tit.upper(), MX, 700, szt, anchor="c")); y0 = 790
        step = min(150, (1480 - y0) / max(1, len(itens)))
        # largura do bloco (bolinha + ano + texto) para centralizar tudo
        s2 = min([fit(c, it["texto"], "xb", 44, CW - 330, 28) for it in itens] or [44])
        font(c, "black", 64); aw = max([tw(c, it["ano"].upper()) for it in itens] or [150])
        font(c, "xb", s2); tw_ = max([tw(c, it["texto"].upper()) for it in itens] or [0])
        bw = 67 + 28 + aw + 34 + tw_
        bx = MX - bw / 2 - 13
        # trilho
        if ti and lt >= ti[0]:
            last = max(k for k, t in enumerate(ti) if lt >= t)
            p = eo(prog(lt, ti[last], 0.4))
            yend = y0 + 40 + step * (last - 1 + p) if last > 0 else y0 + 40
            y1 = max(y0 + 40, yend)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(12); c.move_to(bx + 44, y0 + 46); c.line_to(bx + 44, y1 + 6); c.stroke()
            c.set_source_rgb(*TINTA); c.set_line_width(10); c.move_to(bx + 40, y0 + 40); c.line_to(bx + 40, y1); c.stroke()
            c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3); c.move_to(bx + 37, y0 + 40); c.line_to(bx + 37, y1); c.stroke()
        for k, (it, t) in enumerate(zip(itens, ti)):
            y = y0 + 40 + k * step
            col = cor(it.get("cor"), LIMAO)
            def row(it=it, y=y, col=col):
                ball(c, bx + 40, y, 27, col, TINTA, 6)
                text(c, it["ano"].upper(), bx + 95, y + 22, 64, TINTA, "black", depth=True)
                text(c, it["texto"].upper(), bx + 95 + aw + 34, y + 16, s2, CINZA, "xb")
            if lt >= t: slide(c, lt, t, row, dy=24, giro="x")
        capi_final(c, spec, lt, gt, T.S, padrao="topo")
    return f


def m_cta(spec, ctl):
    grande = spec.get("grande", "SEGUE")
    linhas = spec.get("linhas", [])
    prox = spec.get("proximo")
    T = Tempo(ctl, len(linhas) + 2)
    tg = T.proximo()
    tl = [T.proximo() for _ in linhas]
    tp = T.proximo() if prox else None
    def f(c, lt, gt, *a):
        sz = fit(c, grande.upper(), "black", 230, CW)
        pop(c, lt, tg, W / 2, 760, lambda: highlight_word(c, lt, tg + 0.2, grande.upper(), MX, 820, sz, anchor="c"))
        y = 960
        s2 = min([fit(c, l.upper(), "black", 76, CW) for l in linhas] or [76])
        for l, t in zip(linhas, tl):
            slide(c, lt, t, lambda l=l, y=y: text(c, l.upper(), MX, y, s2, anchor="c")); y += s2 + 14
        if prox:
            yy = y - 20
            def nxt():
                font(c, "xb", 42); fs = 42 if tw(c, prox.upper()) < 700 else 34
                font(c, "xb", fs); pw0 = tw(c, prox.upper()) + fs * 1.4
                px0 = MX - (pw0 + 120) / 2
                pw, ph = pill(c, prox.upper(), px0, yy, fs)
                ax = px0 + pw + 30; ay = yy + ph / 2 + math.sin(gt * 8) * 4
                c.set_source_rgb(*TINTA); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.move_to(ax, ay); c.line_to(ax + 60, ay); c.stroke()
                c.move_to(ax + 35, ay - 25); c.line_to(ax + 60, ay); c.line_to(ax + 35, ay + 25); c.stroke()
            pop(c, lt, tp, MX, yy + 45, nxt)
        capi(c, W / 2 + 20, FY - 212 * 1.1, 1.1, gt, "happy", wave=True, look=(-0.3, -1.0))
    return f


MODELOS = {"gancho": m_gancho, "frase": m_frase, "conta": m_conta, "comparacao": m_comparacao,
           "passos": m_passos, "linha_tempo": m_linha_tempo, "cta": m_cta}


def make_header(ep):
    selo = ep.get("selo", "").upper()
    def header(c, gt):
        font(c, "xb", 30)
        w1 = tw(c, "REFORMA TRIBUTÁRIA") + 42
        w2 = (tw(c, selo) + 42 + 14) if selo else 0
        x = W / 2 - (w1 + w2) / 2
        pill(c, "REFORMA TRIBUTÁRIA", x, 280, 30)
        if selo: pill(c, selo, x + w1 + 14, 280, 30, bg=LIMAO, fg=TINTA)
    return header


def build(ep, TL):
    CUR["legenda"] = ep.get("legenda_na_tela", True) is not False   # "legenda" do episódio é o texto do post
    CUR["legenda_cenas"] = [s.get("legenda", True) for s in ep["cenas"]]
    return [MODELOS[s["tipo"]](s, TL[i]) for i, s in enumerate(ep["cenas"])], make_header(ep)


def capa(ep, path):
    """Imagem de capa 1080x1920 (jpg)."""
    cp = ep.get("capa", {})
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    CUR["scene"] = 1; CUR["lt"] = 5; CUR["last_evt"] = -9.0; CUR["cam"] = (0.0, 0.0)
    background(c, 0); make_header(ep)(c, 0)
    linhas = [l.upper() for l in cp.get("linhas", [])]
    dest = cp.get("destaque", "").upper()
    allt = linhas + ([dest] if dest else [])
    sz = min([fit(c, s, "black", 160, CW) for s in allt] or [150])
    y = 640
    # o texto não pode encostar no topo da Capi (bolhas do pensando, "?" da dúvida, lâmpada...):
    # sobe o bloco até o limite seguro de cima (y=480) e, se ainda faltar espaço, diminui a letra
    if CAPI2:
        est = estado_capi2(cp.get("capi", "susto"), HUMOR.get(cp.get("capi", "susto"), "shock"), OBJETO.get(cp.get("capi")))
        lim = FY - 212 * 1.5 - topo_sprite(est) * 1.5 - 24
        def fundo(sz, y):
            return y + (len(linhas) - (0 if dest else 1)) * (sz + 8) + sz * 0.28
        while fundo(sz, y) > lim and sz > 70:
            y = max(480 + sz * 0.78, y - (fundo(sz, y) - lim))
            if fundo(sz, y) > lim: sz -= 4
    for l in linhas:
        text(c, l, W / 2, y, sz, anchor="c"); y += sz + 8
    if dest:
        highlight_word(c, 99, 0, dest, W / 2, y, sz, anchor="c", burst=False); y += sz
    capi(c, W / 2, FY - 212 * 1.5, 1.5, 0.3, HUMOR.get(cp.get("capi", "susto"), "shock"), talk=0,
         prop=OBJETO.get(cp.get("capi")), estado=cp.get("capi", "susto"))
    finish(surf, c, 0.3); vignette(surf)
    surf.write_to_png(path + ".png")
    import subprocess
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path + ".png", "-q:v", "3", path], check=True)
    os.remove(path + ".png")
