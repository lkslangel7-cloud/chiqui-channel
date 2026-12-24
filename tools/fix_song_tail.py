"""노래 끝의 튀는 잡음을 지우고 깨끗한 울림으로 바꾼다 (2026-12-24, 29화 우산).
사용: python3 -I tools/fix_song_tail.py 원본 출력 목소리끝(초) [지울 틈 시작 끝]
목소리끝 뒤의 원본 소리는 0.1초에 걸쳐 지우고, 그 앞 1.5초를 울림(잔향 약 1초)으로 만들어 채운다."""
import subprocess, sys, wave
import numpy as np
SR = 48000
src, out, end = sys.argv[1], sys.argv[2], float(sys.argv[3])
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
g = np.ones(len(x)); t = np.arange(len(x)) / SR
g = np.interp(t, [0, end, end + .1, t[-1] + 1], [1, 1, 0, 0])
if len(sys.argv) > 5:
    a, b = float(sys.argv[4]), float(sys.argv[5])
    g *= np.interp(t, [0, a, a + .006, b - .006, b, t[-1] + 1], [1, 1, 0, 0, 1, 1])
y = x * g[:, None]
i0, i1 = int((end - 1.5) * SR), int((end + .1) * SR)
n = int(1.3 * SR); rng = np.random.default_rng(3); L = len(y) + n; wet = np.zeros((L, 2))
for c in range(2):
    ir = rng.standard_normal(n) * 10 ** (-3 * np.arange(n) / SR / 1.0)      # 1초에 -60dB
    F = np.fft.rfft(ir); f = np.fft.rfftfreq(n, 1 / SR); ir = np.fft.irfft(F / (1 + (f / 2500) ** 2) * (f > 120), n); ir /= np.sqrt((ir ** 2).sum())
    m = 1 << int(np.ceil(np.log2(i1 - i0 + n))); w = np.fft.irfft(np.fft.rfft(y[i0:i1, c], m) * np.fft.rfft(ir, m), m)[: i1 - i0 + n]
    wet[i0:i0 + len(w), c] = w
wet = wet[:len(y)] * np.interp(t, [0, end - .25, end - .05, t[-1] - .3, t[-1]], [0, 0, 1, 1, 0])[:, None] * 0.16
y = np.clip(y + wet, -.99, .99)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype("<i2").tobytes())
print("ok", out, len(y) / SR)
