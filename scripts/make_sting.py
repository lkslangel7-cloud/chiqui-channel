"""(2026-11-30, 사용자: 핑크퐁·베베핀처럼 짧은 인트로) 3초 채널 로고 인트로(sting)를 만든다. 크레딧 0.
- 그림: branding/banner_chars_cutout.png(다섯 친구) + "치키 타운 / Chiqui Town" 글자가 통통 튀며 나타남, 반짝이
- 소리: 1화 오프닝 끝 줄 "치키치키 출발!"(아이들 합창)
사용: python3 -I scripts/make_sting.py [ko|en|es]  → branding/sting_ko.mp4 (2560x1440, 3초)
"""
import math, random, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = Path(__file__).resolve().parent.parent
LANG = sys.argv[1] if len(sys.argv) > 1 else "ko"
TITLE = {"ko": ("치키 타운", "Chiqui Town"), "en": ("Chiqui Town", ""), "es": ("Chiqui Town", "Español")}[LANG]
W, H, FPS, DUR = 2560, 1440, 30, 3.0
FONT = str(R / "remotion/public/fonts/Jua.ttf")
OUT = R / f"branding/sting_{LANG}.mp4"

bg0 = Image.open(R / "branding/banner_chars_cutout.png").convert("RGB").resize((W, H), Image.LANCZOS)

def title_img(scale):
    s1 = max(1, int(250 * scale)); s2 = max(1, int(118 * scale))
    f1, f2 = ImageFont.truetype(FONT, s1), ImageFont.truetype(FONT, s2)
    sw1, sw2 = max(1, int(18 * scale)), max(1, int(10 * scale))
    w1 = int(f1.getlength(TITLE[0])) + 2 * sw1; h1 = s1 + 2 * sw1
    w2 = int(f2.getlength(TITLE[1])) + 2 * sw2 if TITLE[1] else 0; h2 = s2 + 2 * sw2 if TITLE[1] else 0
    gap = int(10 * scale)
    img = Image.new("RGBA", (max(w1, w2) + 40, h1 + gap + h2 + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    x1 = (img.width - w1) // 2 + sw1
    ds.text((x1 + 8, sw1 + 14), TITLE[0], font=f1, fill=(70, 40, 15, 110), stroke_width=sw1, stroke_fill=(70, 40, 15, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(1, int(8 * scale)))))
    d = ImageDraw.Draw(img)
    d.text((x1, sw1), TITLE[0], font=f1, fill=(255, 138, 36), stroke_width=sw1, stroke_fill=(255, 255, 255))
    if TITLE[1]:
        d.text(((img.width - w2) // 2 + sw2, h1 + gap), TITLE[1], font=f2, fill=(255, 255, 255), stroke_width=sw2, stroke_fill=(74, 140, 210))
    return img

def ease_pop(t):  # 0.25초에 나타나 0.55초에 1.18배, 0.8초에 1.0, 그 뒤 살짝 통통
    if t < 0.25: return 0
    if t < 0.55: u = (t - 0.25) / 0.3; return 1.18 * (1 - (1 - u) ** 3)
    if t < 0.8: u = (t - 0.55) / 0.25; return 1.18 - 0.18 * (1 - (1 - u) ** 2)
    return 1.0 + 0.025 * math.sin((t - 0.8) * 2 * math.pi * 1.6)

random.seed(7)
SPARKS = [(random.uniform(0, 2 * math.pi), random.uniform(380, 760), random.uniform(16, 34), random.choice([(255, 255, 255), (255, 236, 140), (255, 190, 220)])) for _ in range(22)]
CX, CY = W // 2, 330

def star(d, x, y, r, col, a):
    pts = [(x + (r if i % 2 == 0 else r * 0.42) * math.cos(i * math.pi / 5 - math.pi / 2), y + (r if i % 2 == 0 else r * 0.42) * math.sin(i * math.pi / 5 - math.pi / 2)) for i in range(10)]
    d.polygon(pts, fill=col + (a,))

cache = {}
proc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-ss", "17.9", "-t", "2.46", "-i", str(R / "episodes/ep01/audio/songs/opening.wav"),
                         "-filter_complex", "[1:a]afade=t=out:st=2.06:d=0.4,adelay=300|300,apad,atrim=0:3[a]", "-map", "0:v", "-map", "[a]",
                         "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(DUR), str(OUT)],
                        stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    t = i / FPS
    z = 1.0 + 0.04 * t / DUR
    bw, bh = int(W * z), int(H * z)
    oy = min(bh - H, (bh - H) // 2 + int(8 * t))  # 살짝 아래로 흐르되 화면 밖으로 안 나가게
    fr = bg0.resize((bw, bh), Image.BILINEAR).crop(((bw - W) // 2, oy, (bw - W) // 2 + W, oy + H)).convert("RGBA")
    s = round(ease_pop(t), 3)
    if s > 0.02:
        ti = cache.get(s) or cache.setdefault(s, title_img(s))
        fr.alpha_composite(ti, (CX - ti.width // 2, max(0, CY - ti.height // 2)))
    if 0.5 < t < 1.6:  # 반짝이 퍼짐
        u = (t - 0.5) / 1.1; d = ImageDraw.Draw(fr)
        for ang, dist, r, col in SPARKS:
            x = CX + math.cos(ang) * dist * (0.4 + 0.6 * u); y = CY + math.sin(ang) * dist * 0.45 * (0.4 + 0.6 * u)
            star(d, x, y, r * (1 - 0.5 * u), col, int(255 * (1 - u)))
    proc.stdin.write(fr.convert("RGB").tobytes())
proc.stdin.close(); proc.wait()
print("done", OUT)
