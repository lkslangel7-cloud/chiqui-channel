"""비 오는 장면의 무지개를 하늘색으로 덮어 지운다 (2026-12-23, 29화 S02·S06: 비가 오는데 무지개가 떠 있었음). 크레딧 0.
python3 -I scripts/remove_rainbow.py in.mp4 out.mp4 x0,y0,x1,y1(무지개가 있는 네모, 0~1) [--test 프레임간격 out.png]
프레임마다 바깥 테두리(분홍 띠)를 원으로 맞추고 시간에 따라 매끈하게 한 뒤, 띠 안의 하늘 화소만 주변 하늘색(2차식) + 위쪽 하늘의 잔무늬로 바꾼다. 나무·언덕은 그대로."""
import subprocess, sys
import numpy as np
from scipy import ndimage as nd
src, dst, box = sys.argv[1:4]
W, H = 1280, 720
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
V = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy(); N = len(V)
b = [float(v) for v in box.split(",")]; x0, y0, x1, y1 = int(b[0]*W), int(b[1]*H), int(b[2]*W), int(b[3]*H)
yy, xx = np.mgrid[y0:y1, x0:x1].astype(float)

def fg(p):  # 앞의 나무·언덕·바위: 초록·갈색이거나, 하늘보다 덜 파란 회색 바위
    q = nd.gaussian_filter(p, (0.7, 0.7, 0)); lum = q.mean(2); r, g, bl = q[..., 0], q[..., 1], q[..., 2]
    m = (g > bl + 12) & (bl < 138) | (lum < 142) & (bl - r < GRAY) | (lum < 100) | (r > bl + 25) & (bl < 118)
    m &= ~((r > 185) & (bl > 90) & (lum > 155) & (r > g - 6))  # 무지개 노랑·주황
    lab, n = nd.label(m)  # 아래쪽에 이어진 덩어리만 앞의 것으로 본다
    if n:
        sz = nd.sum(m, lab, range(1, n + 1)); m = np.isin(lab, 1 + np.where(sz > 40)[0])
    return m

def circle(p):
    q = nd.gaussian_filter(p, (1.5, 1.5, 0)); pink = (q[..., 0] > q[..., 1] + 22) & (q[..., 0] > 165) & (q[..., 2] > 125)
    lab, n = nd.label(pink)
    if not n: return None
    k = 1 + np.argmax(nd.sum(pink, lab, range(1, n + 1))); m = lab == k
    c = np.where(m.any(0))[0]; t = m.argmax(0)[c].astype(float)
    keep = np.ones(len(c), bool)
    for _ in range(4):
        A = np.c_[c[keep], t[keep], np.ones(keep.sum())]; s = np.linalg.lstsq(A, -(c[keep]**2 + t[keep]**2), rcond=None)[0]
        cx, cy = -s[0]/2, -s[1]/2; R = np.sqrt(max(cx*cx + cy*cy - s[2], 1)); e = np.abs(np.hypot(c - cx, t - cy) - R); keep = e < max(1.5, 2*np.median(e))
    # 안쪽 끝: 중심 위 세로줄에서 하늘색으로 돌아오는 곳
    return cx + x0, cy + y0, R

P = [circle(V[i, y0:y1, x0:x1].astype(float)) for i in range(N)]
ok = [i for i in range(N) if P[i]]; T = np.arange(N); C = np.array([P[i] for i in ok])
fit = []
for k in range(3):
    v = C[:, k]; w = np.abs(v - nd.median_filter(v, 31)) < 6
    fit.append(np.polyval(np.polyfit(np.array(ok)[w], v[w], 3), T))
print("원", [tuple(round(f[i], 1) for f in fit) for i in (0, N//2, N-1)], "흔들림", [round(float(np.std(C[:, k] - fit[k][ok])), 2) for k in range(3)])

def fix(i):
    p = V[i, y0:y1, x0:x1].astype(float); cx, cy, R = (f[i] for f in fit); d = np.hypot(xx - cx, yy - cy)
    th = R * THICK; ring = (d < R + 7) & (d > R - th)
    F = nd.binary_fill_holes(fg(p)); q0 = nd.gaussian_filter(p, (1, 1, 0)); grass = F & (q0[..., 1] > q0[..., 2] + 25) & (q0[..., 1] > q0[..., 0] + 5)
    F |= np.cumsum(nd.binary_opening(grass, iterations=2) & (yy > cy - GRASS * R), 0) > 0  # 풀·나무 아래는 모두 땅
    F1 = nd.binary_dilation(F, iterations=3)
    s = (~F1 & ~((d < R + 9) & (d > R - th - 2))).astype(float)
    q = nd.median_filter(p, (7, 7, 1)); new = np.zeros_like(p); left = np.ones(ring.shape)
    for sg in (5, 9, 16, 28, 60):  # 가까운 하늘색부터, 모자라면 더 넓게
        w = nd.gaussian_filter(s, sg); c = nd.gaussian_filter(q * s[..., None], (sg, sg, 0)) / np.maximum(w, 1e-6)[..., None]
        u = left * (np.clip(w * 6, 0, 1) if sg < 60 else 1); new += c * u[..., None]; left = left - u
    new = nd.gaussian_filter(new, (4, 4, 0))
    up = int(R * 0.55); f = V[i].astype(float); a = f[max(0, y0-up):max(0, y0-up)+(y1-y0), x0:x1]
    new += np.clip(a - nd.gaussian_filter(a, (2.5, 2.5, 0)) - 5, 0, 25)
    edge = np.clip(np.minimum((R + 7 - d) / 4, (d - (R - th)) / 6), 0, 1) * np.clip((cy - LOW * R - yy) / 5, 0, 1)  # 무지개 발끝 아래(폭포 등)는 안 건드림
    keep = nd.gaussian_filter(F.astype(float), 0.8)
    a = edge * (1 - np.clip(keep * 1.6 - 0.3, 0, 1))
    V[i, y0:y1, x0:x1] = np.clip(p * (1 - a[..., None]) + new * a[..., None], 0, 255).astype(np.uint8)

GRASS = float(sys.argv[sys.argv.index("--grass") + 1]) if "--grass" in sys.argv else 0.6
LOW = float(sys.argv[sys.argv.index("--low") + 1]) if "--low" in sys.argv else 0.45
GRAY = float(sys.argv[sys.argv.index("--gray") + 1]) if "--gray" in sys.argv else 25
THICK = float(sys.argv[sys.argv.index("--thick") + 1]) if "--thick" in sys.argv else 0.37
if "--test" in sys.argv:
    step = int(sys.argv[sys.argv.index("--test") + 1]); from PIL import Image
    I = list(range(0, N, step)); m = 60; h, w = y1 - y0 + m, x1 - x0 + m; c = Image.new("RGB", (w * 3, h * ((len(I) + 2) // 3)))
    for j, i in enumerate(I):
        fix(i); c.paste(Image.fromarray(V[i, max(0, y0-m):y1, max(0, x0-m//2):x1+m//2]), (j % 3 * w, j // 3 * h))
    c.save(sys.argv[sys.argv.index("--test") + 2])
else:
    for i in range(N): fix(i)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", dst], input=V.tobytes(), check=True)
