"""Folha com todas as expressões e gestos da Capi (para conferir o personagem).

uso: python3 kit/expressoes.py [saida.png]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

# (nome no roteiro, rosto, opções)
LISTA = [
    ("normal", "neutral", {}), ("normal falando", "neutral", {"talk": 0.8}), ("feliz", "happy", {}),
    ("susto", "shock", {}), ("pensando", "think", {}), ("duvida", "doubt", {}),
    ("rindo", "laugh", {}), ("piscadinha", "wink", {}), ("eita", "eita", {}),
    ("estrelinhas", "star", {}), ("bravo", "angry", {}), ("comemora", "happy", {"arms_up": True}),
    ("tchau", "happy", {"wave": True}), ("apontando", "happy", {"prop": "point"}),
    ("calculadora", "happy", {"prop": "calc"}), ("nota", "happy", {"prop": "nota"}),
]

def main(path):
    cols, cw, ch = 4, 540, 600
    rows = math.ceil(len(LISTA) / cols)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * cw, rows * ch + 120); c = cairo.Context(surf)
    c.set_source_rgb(*PAPEL); c.paint()
    text(c, "CAPI · EXPRESSÕES E GESTOS", 40, 85, 60, TINTA)
    CUR.update(scene=1, lt=5, last_evt=-9.0, cam=(0.0, 0.0))
    for k, (nome, mood, op) in enumerate(LISTA):
        x0, y0 = (k % cols) * cw, 120 + (k // cols) * ch
        card(c, x0 + 20, y0 + 10, cw - 40, ch - 40, 36)
        soft(c, x0 + cw / 2, y0 + 480, 190, 30, (0, 0, 0), 0.0)
        op = dict(op); op.setdefault("talk", 0.0)
        capi(c, x0 + cw / 2 + (60 if op.get("prop") == "point" else 0) - (40 if op.get("prop") == "nota" else 0),
             y0 + 470 - 212 * 0.95, 0.95, 0.9, mood, **op)
        pill(c, nome.upper(), x0 + cw / 2, y0 + ch - 105, 28, anchor="c",
             bg=LIMAO if k % 2 == 0 else TINTA, fg=TINTA if k % 2 == 0 else BRANCO)
    surf.write_to_png(path)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "capi_expressoes.png")
