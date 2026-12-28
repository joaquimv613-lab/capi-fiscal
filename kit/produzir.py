"""Gera um episódio completo a partir do roteiro em JSON.

uso: python3 kit/produzir.py episodios/epXX-slug.json [--previa]
saída: saida/<slug>/<slug>.mp4, capa.jpg, contato.jpg (uma foto do fim de cada cena), resumo.json
--previa: só gera a narração e o contato.jpg, sem renderizar o vídeo (rápido, pra revisar o layout)
"""
import json, os, re, sys, subprocess, glob, shutil
from multiprocessing import Pool

KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KIT)
MODELOS_DIR = os.path.expanduser("~/.cache/capi-fiscal")
VOZ = "pm_alex"; VELOCIDADE = 0.9; PAUSA = 0.3

PRONUNCIA = [
    (r"R\$\s?([\d\.]+),(\d{2})", r"\1 reais e \2 centavos"),
    (r"R\$\s?1\b", "1 real"),
    (r"R\$\s?([\d\.]+)", r"\1 reais"),
    (r"\bIBS\b", "I-B-S"), (r"\bICMS\b", "I-C-M-S"), (r"\bPIS\b", "Pis"),
    (r"\b[Mm]arkup\b", "márcap"), (r"\bLC\b", "lei complementar"), (r"\bEC\b", "emenda constitucional"),
    (r"\bCFOP\b", "cê-fópi"), (r"\bCST\b", "cê-ésse-tê"), (r"\bIS\b", "Imposto Seletivo"),
]

def para_fala(t):
    for a, b in PRONUNCIA: t = re.sub(a, b, t)
    return t

def narrar(ep, out):
    import numpy as np, soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(f"{MODELOS_DIR}/kokoro.onnx", f"{MODELOS_DIR}/voices.bin")
    sr = 24000; parts = [np.zeros(int(sr * 0.35), dtype=np.float32)]; t = 0.35; tl = []
    for cena in ep["cenas"]:
        st = t; sents = []
        for frase in cena["fala"]:
            a, sr = k.create(para_fala(frase), voice=VOZ, speed=VELOCIDADE, lang="pt-br")
            d = len(a) / sr; sents.append({"text": frase, "start": t, "dur": d})
            parts += [a.astype(np.float32), np.zeros(int(sr * PAUSA), dtype=np.float32)]; t += d + PAUSA
        tl.append({"start": st, "end": t, "sents": sents})
    parts.append(np.zeros(int(sr * 1.0), dtype=np.float32)); t += 1.0; tl[-1]["end"] = t
    sf.write(f"{out}/narr.wav", np.concatenate(parts), sr)
    json.dump(tl, open(f"{out}/tl.json", "w"), ensure_ascii=False, indent=1)
    return tl

def _render(args):
    i, epf, out = args
    os.chdir(out)
    import engine, lib
    ep = json.load(open(epf)); TL = json.load(open("tl.json"))
    scenes, header = engine.build(ep, TL)
    lib.render_scene(i, TL, scenes, header)
    return i

def contato(ep, epf, out):
    os.chdir(out)
    import engine, lib
    TL = json.load(open("tl.json"))
    scenes, header = engine.build(ep, TL)
    fs = []
    for i in range(len(TL)):
        e = TL[i + 1]["start"] if i + 1 < len(TL) else TL[i]["end"]
        lib.render_scene(i, TL, scenes, header, [e - 0.35])
        fs += sorted(glob.glob(f"prev_{i}_*.png"))[-1:]
    from PIL import Image
    ims = [Image.open(f).convert("RGB").resize((360, 640)) for f in fs]
    g = Image.new("RGB", (360 * len(ims), 640), "white")
    for k, im in enumerate(ims): g.paste(im, (k * 360, 0))
    g.save("contato.jpg", quality=85)
    for f in glob.glob("prev_*.png"): os.remove(f)

def main():
    epf = os.path.abspath(sys.argv[1]); previa = "--previa" in sys.argv
    ep = json.load(open(epf)); slug = ep["slug"]
    out = os.path.abspath(os.path.join(os.path.dirname(epf), "..", "saida", slug))
    os.makedirs(out, exist_ok=True)
    for f in glob.glob(f"{out}/sc*"): os.remove(f)
    tl = narrar(ep, out)
    contato(ep, epf, out)
    if previa:
        print(json.dumps({"contato": f"{out}/contato.jpg", "duracao": round(tl[-1]["end"], 1)})); return
    n = len(ep["cenas"])
    with Pool(2) as p: p.map(_render, [(i, epf, out) for i in range(n)])
    os.chdir(out)
    sys.path.insert(0, KIT); import audio
    audio.mix("narr.wav", "sc*.events.json", "mix.wav")
    with open("list.txt", "w") as f:
        for i in range(n): f.write(f"file 'sc{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", "v.mp4"], check=True)
    final = f"{slug}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "v.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", final], check=True)
    import engine
    engine.capa(ep, f"{out}/capa.jpg")
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", final]))
    for f in glob.glob("sc*") + ["v.mp4", "list.txt", "mix.wav", "_v44.wav"]:
        if os.path.exists(f): os.remove(f)
    res = {"video": f"{out}/{final}", "capa": f"{out}/capa.jpg", "contato": f"{out}/contato.jpg", "duracao": round(dur, 1)}
    json.dump(res, open("resumo.json", "w"), indent=1); print(json.dumps(res))

if __name__ == "__main__":
    main()
