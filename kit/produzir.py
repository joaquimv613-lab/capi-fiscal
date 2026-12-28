"""Gera um episódio completo a partir do roteiro em JSON.

uso: python3 kit/produzir.py episodios/epXX-slug.json [--previa] [--narracao audio.mp3 --palavras palavras.json]
     python3 kit/produzir.py episodios/epXX-slug.json --texto-elevenlabs   (imprime o texto pra mandar ao ElevenLabs)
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

PRONUNCIA_EL = [(r"\bIBS\b", "I-B-S"), (r"\bICMS\b", "I-C-M-S"), (r"\bCBS\b", "C-B-S")]

def texto_elevenlabs(ep):
    """Texto único da narração para o ElevenLabs (frases na ordem, separadas por espaço)."""
    fr = [f for c in ep["cenas"] for f in c["fala"]]
    out = []
    for f in fr:
        for a, b in PRONUNCIA_EL: f = re.sub(a, b, f)
        out.append(f)
    return out

def narrar_externa(ep, out, audio, palavras):
    """Usa a narração do ElevenLabs (mp3 + tempos das palavras) em vez da voz local."""
    import numpy as np, soundfile as sf
    LEAD = 0.35
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", audio, "-ac", "1", "-ar", "24000", f"{out}/_el.wav"], check=True)
    a, sr = sf.read(f"{out}/_el.wav"); os.remove(f"{out}/_el.wav")
    words = [w for w in json.load(open(palavras)) if w.get("type", "word") == "word"]
    frases = texto_elevenlabs(ep)
    ntok = [len(f.split()) for f in frases]
    total_audio = len(a) / sr
    wsp = None
    if sum(ntok) == len(words):
        spans, k, wsp = [], 0, []
        for n in ntok:
            spans.append((words[k]["start"], words[k + n - 1]["end"]))
            wsp.append([(LEAD + w["start"], LEAD + w["end"]) for w in words[k:k + n]]); k += n
    else:  # contagem não bateu: divide pelo tamanho do texto
        print(f"AVISO: {len(words)} palavras no áudio x {sum(ntok)} no roteiro; usando proporção", file=sys.stderr)
        tot = sum(len(f) for f in frases); t = 0; spans = []
        for f in frases:
            d = total_audio * len(f) / tot; spans.append((t, t + d)); t += d
    tl, k = [], 0
    for cena in ep["cenas"]:
        sents = []
        for frase in cena["fala"]:
            s, e = spans[k]; k += 1
            sent = {"text": frase, "start": LEAD + s, "dur": e - s}
            pal = frase.split()
            if wsp and len(wsp[k - 1]) == len(pal):   # tempos reais de cada palavra (legenda)
                sent["words"] = [[w, round(t0, 3), round(t1, 3)] for w, (t0, t1) in zip(pal, wsp[k - 1])]
            sents.append(sent)
        tl.append({"start": sents[0]["start"], "end": 0, "sents": sents})
    for i in range(len(tl) - 1):
        tl[i]["end"] = tl[i + 1]["start"]
    tl[0]["start"] = LEAD if tl[0]["start"] < LEAD else tl[0]["start"]
    tl[-1]["end"] = LEAD + total_audio + 1.0
    full = np.concatenate([np.zeros(int(sr * LEAD)), a, np.zeros(int(sr * 1.0))]).astype(np.float32)
    sf.write(f"{out}/narr.wav", full, sr)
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

def _arg(nome):
    return os.path.abspath(sys.argv[sys.argv.index(nome) + 1]) if nome in sys.argv else None

def main():
    epf = os.path.abspath(sys.argv[1]); previa = "--previa" in sys.argv
    ep = json.load(open(epf)); slug = ep["slug"]
    if "--texto-elevenlabs" in sys.argv:
        print(" ".join(texto_elevenlabs(ep))); return
    out = os.path.abspath(os.path.join(os.path.dirname(epf), "..", "saida", slug))
    os.makedirs(out, exist_ok=True)
    for f in glob.glob(f"{out}/sc*"): os.remove(f)
    audio, palavras = _arg("--narracao"), _arg("--palavras")
    tl = narrar_externa(ep, out, audio, palavras) if audio and palavras else narrar(ep, out)
    try:
        import capi3d; capi3d.preparar()     # sprites 3D da Capi (cache em ~/.cache/capi-fiscal/capi3d)
    except Exception as e:
        print("AVISO: Capi 3D indisponível, usando o desenho vetorial:", e, file=sys.stderr)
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
