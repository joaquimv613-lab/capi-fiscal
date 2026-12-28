#!/usr/bin/env bash
# Prepara a máquina para produzir os vídeos da série (rodar uma vez por sessão).
set -e
KIT="$(cd "$(dirname "$0")" && pwd)"
M="$HOME/.cache/capi-fiscal"; mkdir -p "$M"
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi pillow numpy opencv-python-headless 2>&1 | grep -v -i warn || true
mkdir -p "$HOME/.fonts" && cp "$KIT"/fonts/*.otf "$HOME/.fonts/" && fc-cache -f >/dev/null 2>&1 || true
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s "$M/kokoro.onnx" ] || curl -sL -m 300 -o "$M/kokoro.onnx" "$B/kokoro-v1.0.int8.onnx"
[ -s "$M/voices.bin" ]  || curl -sL -m 300 -o "$M/voices.bin"  "$B/voices-v1.0.bin"
command -v ffmpeg >/dev/null || { echo "ERRO: ffmpeg não encontrado"; exit 1; }
python3 -c "import kokoro_onnx, cairocffi, soundfile, cv2" && ls -la "$M" && echo "SETUP OK"
