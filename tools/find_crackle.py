"""노래에서 '지지직·딱딱' 튀는 잡음 찾기 (2026-12-24, 29화 우산 노래 끝에서 사용자가 발견).
조용한 곳(0.1초 소리 크기 -30dB 아래)에서 아주 짧게 튀는 소리를 센다. 1초에 8번 넘게 모인 곳만 알린다.
사용: python3 -I tools/find_crackle.py 노래.wav [노래2.wav …]"""
import subprocess, sys
import numpy as np
SR = 48000
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    d = np.abs(np.diff(x, 2)); n = SR // 10; hits = []
    for b in range(0, len(d) - n, n):
        s, q = x[b:b + n], d[b:b + n]
        if np.sqrt((s ** 2).mean()) > 0.032: continue
        last = -999
        for i in np.where(q > max(12 * np.median(q), 0.0015))[0]:
            if i - last > 240: hits.append((b + i) / SR)
            last = i
    h = np.array(hits); out = []
    for t in range(int(len(x) / SR) + 1):
        c = int(((h >= t) & (h < t + 1)).sum())
        if c >= 8: out.append(f"{t}초 {c}번")
    print(f, f"{len(x)/SR:.1f}초 →", ", ".join(out) or "없음")
