"""Folha com todas as expressões e gestos da Capi 2.0 (para conferir o personagem e escolher o humor no roteiro).

uso: python3 kit/expressoes.py [saida.png]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import mascote

def main(path):
    LISTA = list(mascote.ESTADOS)
    cols, cw, ch = 7, 400, 470
    rows = math.ceil(len(LISTA) / cols)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * cw + 40, rows * ch + 140); c = cairo.Context(surf)
    c.set_source_rgb(*PAPEL); c.paint()
    text(c, "CAPI 2.0 · HUMORES DO ROTEIRO", 40, 90, 60, TINTA)
    CUR.update(scene=1, lt=5, last_evt=-9.0, cam=(0.0, 0.0))
    for k, nome in enumerate(LISTA):
        x0, y0 = 20 + (k % cols) * cw, 120 + (k // cols) * ch
        card(c, x0 + 12, y0 + 10, cw - 24, ch - 30, 30)
        capi(c, x0 + cw / 2, y0 + 375 - 212 * 0.6, 0.6, 0.9, estado=nome, talk=0.0)
        pill(c, nome, x0 + cw / 2, y0 + ch - 84, 26, anchor="c",
             bg=LIMAO if k % 2 == 0 else TINTA, fg=TINTA if k % 2 == 0 else BRANCO)
    surf.write_to_png(path)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "capi_expressoes.png")
