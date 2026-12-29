"""Capi 2.0: a mascote 3D (feita no Blender) usada nos vídeos, em sprites já renderizados.

Os sprites ficam em kit/capi2/ (veja kit/capi2/gera.py). Aqui eles ganham movimento: entra pulando com giro
360° de verdade, respira, pisca, reage e fala com a boca no som de cada palavra (A, E, I, O, U, M/B/P, F/V).
"""
import json, math, os, random, re, unicodedata
import numpy as np
import cairocffi as cairo

PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "capi2")
RES = 800; PE = 747; ALTURA = 619           # tamanho do sprite, linha dos pés e altura da Capi dentro dele
BOCAS = ["a", "e", "i", "o", "u", "mbp", "fv", "w", "sorriso"]
ESTADOS = json.load(open(PASTA + "/estados.json"))
META = json.load(open(PASTA + "/sprites.json")) if os.path.exists(PASTA + "/sprites.json") else {}
LOOP = {"tchau": 7, "comemora": 7}          # poses com animação própria (quadros)
DE_MOOD = {"neutral": "normal", "happy": "feliz", "shock": "susto", "think": "pensando", "doubt": "duvida",
           "laugh": "rindo", "wink": "piscadinha", "eita": "eita", "star": "estrelinhas", "angry": "bravo"}
DE_PROP = {"point": "apontando", "calc": "calculadora", "nota": "nota"}

# ---------------- sprites ----------------
_CACHE = {}
def _sprite(nome):
    if nome not in _CACHE:
        from PIL import Image
        a = np.asarray(Image.open(f"{PASTA}/sprites/{nome}.webp").convert("RGBA")).astype(np.uint16)
        al = a[..., 3:4]; h, w = a.shape[:2]
        b = np.empty((h, w, 4), np.uint8); b[..., :3] = (a[..., 2::-1] * al + 127) // 255; b[..., 3] = a[..., 3]
        _CACHE[nome] = cairo.ImageSurface.create_for_data(bytearray(b.tobytes()), cairo.FORMAT_ARGB32, w, h)
    return _CACHE[nome]

_MONTADO = {}
def _montado(nome, boca, pisca):
    """corpo + boca + olhos num sprite só (fica em cache)."""
    ch = (nome, boca, pisca)
    if ch not in _MONTADO:
        m = META.get(nome, {}); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, RES, RES); c = cairo.Context(s)
        c.set_source_surface(_sprite(nome), 0, 0); c.paint()
        c.set_operator(cairo.OPERATOR_SOURCE)
        if boca and "boca" in m:
            x0, y0, x1, y1 = m["boca"]; j = BOCAS.index(boca)
            c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_surface(_sprite(nome + "_b"), x0 - j * (x1 - x0), y0); c.fill()
        if pisca and "pisca" in m:
            x0, y0, x1, y1 = m["pisca"]
            c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_surface(_sprite(nome + "_p"), x0, y0); c.fill()
        s.flush(); _MONTADO[ch] = s
    return _MONTADO[ch]

# ---------------- palavra -> boca ----------------
_U = "zero um dois três quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove".split()
_D = "- - vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()
_C = "- cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos".split()
def _extenso(n):
    if n < 20: return _U[n]
    if n < 100: return _D[n // 10] + (" e " + _U[n % 10] if n % 10 else "")
    if n == 100: return "cem"
    if n < 1000: return _C[n // 100] + (" e " + _extenso(n % 100) if n % 100 else "")
    if n < 1000000:
        m, r = divmod(n, 1000); return ("" if m == 1 else _extenso(m) + " ") + "mil" + (" e " + _extenso(r) if r else "")
    return "milhões"
_LETRA = {"A": "a", "B": "bê", "C": "cê", "D": "dê", "E": "e", "F": "efe", "I": "i", "L": "ele", "M": "eme", "N": "ene",
          "O": "o", "P": "pê", "R": "erre", "S": "esse", "T": "tê", "U": "u", "V": "vê"}
_SOLETRA = {"CBS", "IBS", "ICMS", "NCM"}

def sons(palavra):
    """lista de (boca, peso) de uma palavra em português."""
    p = palavra.strip(".,;:!?()\"'“”"); q = p.replace("-", "")
    if q in _SOLETRA or re.fullmatch(r"([A-Z]-)+[A-Z]", p): p = " ".join(_LETRA.get(l, "e") for l in q)
    p = re.sub(r"(\d)\.(\d{3})", r"\1\2", p).replace("R$", "").replace("%", " por cento").replace(",", " vírgula ")
    p = re.sub(r"\d+", lambda m: " " + _extenso(int(m.group())) + " ", p).lower()
    p = "".join(ch for ch in unicodedata.normalize("NFD", p) if not unicodedata.combining(ch))
    out = []
    for w in p.split():
        w = re.sub(r"[^a-z]", "", w); w = re.sub(r"([qg])u(?=[ei])", r"\1", w)
        if len(w) > 2: w = re.sub(r"o(s?)$", r"u\1", w); w = re.sub(r"e(s?)$", r"i\1", w)
        for ch in w:
            if ch in "aeiou": s = (ch, 1.0)
            elif ch in "mbp": s = ("mbp", 0.55)
            elif ch in "fv": s = ("fv", 0.6)
            elif ch in "szxcj": s = ("i", 0.3)
            elif ch in "tdnlrg": s = ("e", 0.22)
            else: continue
            if out and out[-1][0] == s[0]: out[-1] = (s[0], out[-1][1] + s[1] * 0.5)
            else: out.append(s)
    return out or [("e", 1.0)]

_FALA = None
def _fala():
    """linha do tempo das bocas [(início, fim, boca)] a partir do tl.json da pasta atual."""
    global _FALA
    if _FALA is None:
        _FALA = []
        try:
            for cena in json.load(open("tl.json")):
                for s in cena["sents"]:
                    for w, t0, t1 in s.get("words", []):
                        t1 = min(t1, t0 + 0.13 * max(3, len(w)) + 0.15)       # o fim da palavra às vezes inclui a pausa
                        ss = sons(w); mx = max(1, int((t1 - t0) / 0.075))       # no máximo ~13 trocas por segundo
                        while len(ss) > mx: ss.pop(min(range(len(ss)), key=lambda k: ss[k][1]))
                        tot = sum(p for _, p in ss); t = t0
                        for b, p in ss: d = (t1 - t0) * p / tot; _FALA.append((t, t + d, b)); t += d
        except Exception: pass
    return _FALA

def boca_em(gt, nativa, talk=None):
    """boca no instante gt; None = a boca da própria expressão."""
    if talk is not None: return None if talk < 0.12 else ("e" if talk < 0.45 else "a")
    import bisect, lib
    F = _fala()
    if not F:                                                                   # sem tempos: usa só o volume da voz
        return [None, "e", "a", "o"][lib.viseme_at(gt)]
    gt += 0.03                                                                  # boca um tiquinho adiantada parece mais natural
    k = bisect.bisect_right(F, (gt, 1e9, "")) - 1
    if k >= 0 and gt < F[k][1]: return F[k][2]
    antes = gt - F[k][1] if k >= 0 else 9; depois = F[k + 1][0] - gt if k + 1 < len(F) else 9
    if antes + depois < 0.13: return F[k][2]
    if antes + depois < 0.5: return "sorriso" if nativa in ("d", "a", "e", "sorriso") else "w"
    if depois < 9 and nativa in ("d", "a", "e"): return "sorriso"
    return None

# ---------------- desenho ----------------
def desenha(c, cx, cy, sc, gt, mood="neutral", shake=0.0, arms_up=False, wave=False, look=(-1.0, -0.6), talk=None,
            prop=None, hop=False, react=0.0, estado=None, desde=9.0):
    """mesma assinatura da Capi antiga. Os pés ficam em cy + 212*sc. estado = nome em capi2/estados.json;
    desde = segundos desde que a expressão mudou (mostra a boca da expressão antes de voltar a falar)."""
    import lib
    from lib import CUR, prog, eb, eo, clamp, soft
    lt = CUR["lt"]
    est = estado or DE_PROP.get(prop) or ("tchau" if wave else "comemora" if arms_up else DE_MOOD.get(mood, "normal"))
    if est not in ESTADOS: est = "normal"
    entra = CUR["scene"] > 0 or lt < 1
    q = prog(lt, 0.02, 0.7) if entra else 1.0
    if q <= 0: return
    ent = 0.55 + 0.45 * eb(clamp(q * 1.3))
    pulo = math.sin(math.pi * q) * 62 if q < 1 else 0.0
    pouso = math.sin(math.pi * clamp((lt - 0.7) / 0.24)) if (entra and 0.7 < lt < 0.94) else 0.0
    att = clamp(1.3 - (lt - CUR["last_evt"])) if CUR["last_evt"] > -1 else 0.0
    vol = lib.talk_at(gt) if talk is None else 0.0
    bob = math.sin(gt * 2 * math.pi * 0.55)
    sy = 1 - bob * 0.011 + vol * 0.012; lift = 0.0
    if hop:
        ph = (gt * 1.5) % 1.0; hh = 4 * ph * (1 - ph); lift = 70 * hh; sy = 0.92 + 0.14 * hh
    r = clamp(react); troca = math.sin(math.pi * r)                             # "pop" quando muda de expressão
    sy *= (1 - 0.13 * pouso) * (1 + 0.09 * troca * math.cos(math.pi * r))
    sx = (1 + 0.1 * pouso) / math.sqrt(max(0.5, sy))
    # qual quadro
    ang = 1 - (1 - q) ** 2.2
    if q < 0.93 and "giro_00" in META:
        s = _montado(f"giro_{int(ang * 24) % 24:02d}", None, False)
    else:
        e = ESTADOS[est]; nome = est
        if est in LOOP: nome = f"{est}_{int((gt * 24 / 14 % 1) * LOOP[est])}"
        b = None if desde < 0.45 and e["mouth"] not in ("d", "a", "e", "w", "sorriso") else boca_em(gt, e["mouth"], talk)
        n = int(gt // 3.6); f = random.Random(n * 7 + 1).uniform(0.4, 3.2); tt = gt - n * 3.6 - f
        s = _montado(nome, b, talk is None and 0 <= tt < 0.12)
    c.save()
    c.translate(cx + math.sin(gt * 60) * 10 * shake, cy + 212 * sc)            # origem nos pés
    c.scale(sc * ent, sc * ent)
    k = 1 - clamp((lift + pulo) / 240) * 0.6
    soft(c, 0, 2, 150 * k, 26 * k, (0, 0, 0), 0.30 * k); soft(c, 0, 2, 92 * k, 13 * k, (0, 0, 0), 0.24 * k)
    c.translate(0, -lift - pulo)
    c.rotate(math.sin(gt * 0.9) * 0.012 + look[0] * att * 0.02 + (math.sin(gt * 2 * math.pi * 1.1) * 0.012 * vol))
    z = 462 / ALTURA
    c.scale(sx * z, sy * z); c.translate(-RES / 2, -PE)
    c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    c.restore()
