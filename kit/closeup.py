"""Close da Capi em alta resolução no estúdio (para conferir o personagem).

uso: python3 kit/closeup.py [saida.png] [humor]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

def main(path, mood="happy"):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    CUR.update(scene=1, lt=5, last_evt=-9.0, cam=(0.0, 0.0), mat_base=None)
    background(c, 1.0)
    sc = 2.3
    capi(c, W / 2, FY - 212 * sc, sc, 1.0, mood, talk=0.0, look=(0, 0))
    finish(surf, c, 1.0); vignette(surf)
    surf.write_to_png(path + ".tmp.png")
    from PIL import Image
    Image.open(path + ".tmp.png").convert("RGB").crop((0, 560, W, 1760)).save(path)
    os.remove(path + ".tmp.png")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "capi_closeup.png", sys.argv[2] if len(sys.argv) > 2 else "happy")
