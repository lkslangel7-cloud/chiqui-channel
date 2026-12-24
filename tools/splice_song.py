"""노래 끝 후렴이 잘렸을 때, 온전한 첫 후렴을 박자에 맞춰 이어 붙인다 (2026-12-24, 33화).
사용: python3 tools/splice_song.py 원본.wav 출력.wav 자를곳(초) 이어갈곳(초) 끝(초) 끝줄임길이(초)"""
import sys, subprocess, numpy as np
src, out = sys.argv[1:3]; cut, src2, end, fo = map(float, sys.argv[3:7]); sr = 44100
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2)
n = lambda t: int(round(t * sr)); x = n(0.05); r = np.linspace(0, 1, x)[:, None]
b = a[n(src2):n(end)].copy(); y = np.concatenate([a[:n(cut)], a[n(cut):n(cut) + x] * (1 - r) + b[:x] * r, b[x:]])
f = n(fo); y[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(sr), "-i", "-", "-c:a", "pcm_s16le", out], input=y.astype(np.float32).tobytes(), check=True); print(out, round(len(y) / sr, 2))
