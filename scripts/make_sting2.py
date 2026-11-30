"""(2026-11-30) 로고 인트로 2판 — 베베핀·핑크퐁·코코멜론 앞부분(사용자 화면 녹화)을 보고 '움직이는 캐릭터 + 단색 배경 + 2초대'로. 크레딧 0.
치키(시트 앞모습 오려 낸 그림)가 위에서 통 떨어져 납작 → 노란 별이 펑 → 배경 하늘색(주황 치키가 잘 보이게) → "치키 타운" 로고 톡 → 치키 한 번 더 깡충.
소리: 1화 오프닝 끝 "치키치키 출발!"(아이들 합창, 2.1초).
사용: python3 -I scripts/make_sting2.py → branding/sting2_ko.mp4 (2560x1440, 2.4초)
"""
import math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = Path(__file__).resolve().parent.parent
W, H, FPS, DUR = 2560, 1440, 30, 2.4
FONT = str(R / "remotion/public/fonts/Jua.ttf")
OUT = R / "branding/sting2_ko.mp4"
chi0 = Image.open(R / "branding/chiqui_cutout.png").convert("RGBA")
CH = 880  # 치키 키
chi = chi0.resize((int(chi0.width * CH / chi0.height), CH), Image.LANCZOS)
CX, GROUND = 820, 1250  # 치키 발 자리
LX, LY = 1680, 640       # 로고 가운데

def lerp(a, b, u): return a + (b - a) * u
def clamp(u): return max(0.0, min(1.0, u))
def out_back(u, s=1.7): u -= 1; return u * u * ((s + 1) * u + s) + 1

def bg(t):
    img = Image.new("RGB", (W, H), (255, 255, 255))
    if t >= 0.42:
        u = clamp((t - 0.42) / 0.45)
        d = ImageDraw.Draw(img)
        if u >= 1:  # 주황 바탕 + 가운데 밝게
            img = Image.new("RGB", (W, H), (70, 170, 245))
            glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse((CX - 1100, 0 - 400, CX + 1700, H + 400), fill=120)
            img = Image.composite(Image.new("RGB", (W, H), (150, 215, 255)), img, glow.filter(ImageFilter.GaussianBlur(220)))
            return img
        r = lerp(80, 2600, u * u)  # 노란 별이 펑 커짐, 뒤에 주황이 따라옴
        rot = t * 1.2
        pts = [((CX + 200) + (r if i % 2 == 0 else r * 0.5) * math.cos(rot + i * math.pi / 5), (GROUND - 380) + (r if i % 2 == 0 else r * 0.5) * math.sin(rot + i * math.pi / 5)) for i in range(10)]
        if u > 0.35:
            rr = lerp(0, 2600, ((u - 0.35) / 0.65) ** 2)
            d.polygon(pts, fill=(255, 214, 60))
            d.ellipse((CX + 200 - rr, GROUND - 380 - rr, CX + 200 + rr, GROUND - 380 + rr), fill=(70, 170, 245))
        else:
            d.polygon(pts, fill=(255, 214, 60))
    return img

def chiqui_pose(t):
    """(발 y, 가로 배율, 세로 배율)"""
    if t < 0.32:  # 위에서 떨어짐
        u = clamp(t / 0.32); return lerp(-CH - 50, GROUND, u * u), 0.94, 1.08
    if t < 0.62:  # 납작 → 통통
        u = (t - 0.32) / 0.3; sq = math.sin(u * math.pi) * math.exp(-2.2 * u)
        return GROUND, 1 + 0.2 * sq, 1 - 0.22 * sq
    if 1.35 < t < 1.85:  # 한 번 더 깡충
        u = (t - 1.35) / 0.5; return GROUND - 170 * math.sin(u * math.pi), 1, 1 + 0.04 * math.sin(u * math.pi)
    return GROUND, 1, 1

def logo(scale):
    s1, s2 = max(1, int(270 * scale)), max(1, int(120 * scale))
    f1, f2 = ImageFont.truetype(FONT, s1), ImageFont.truetype(FONT, s2)
    sw1, sw2 = max(1, int(20 * scale)), max(1, int(11 * scale))
    t1, t2 = "치키 타운", "Chiqui Town"
    w = int(max(f1.getlength(t1), f2.getlength(t2))) + 2 * sw1 + 60
    img = Image.new("RGBA", (w, s1 + s2 + 4 * sw1 + 80), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    x1 = (w - f1.getlength(t1)) / 2; x2 = (w - f2.getlength(t2)) / 2; y2 = s1 + 2 * sw1 + 6
    ds.text((x1 + 10, sw1 + 16), t1, font=f1, fill=(120, 50, 0, 120), stroke_width=sw1, stroke_fill=(120, 50, 0, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(1, int(10 * scale)))))
    d = ImageDraw.Draw(img)
    d.text((x1, sw1), t1, font=f1, fill=(255, 255, 255), stroke_width=sw1, stroke_fill=(214, 92, 10))
    d.text((x2, y2), t2, font=f2, fill=(255, 232, 110), stroke_width=sw2, stroke_fill=(150, 70, 10))
    return img

def logo_scale(t):
    if t < 0.55: return 0
    if t < 0.85: return out_back(clamp((t - 0.55) / 0.3))
    return 1 + 0.018 * math.sin((t - 0.85) * 2 * math.pi * 2.2)

cache = {}
proc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-ss", "17.9", "-t", "2.1", "-i", str(R / "episodes/ep01/audio/songs/opening.wav"),
                         "-filter_complex", "[1:a]afade=t=out:st=1.85:d=0.25,adelay=150|150,apad,atrim=0:2.4[a]", "-map", "0:v", "-map", "[a]",
                         "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(DUR), str(OUT)],
                        stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    t = i / FPS
    fr = bg(t).convert("RGBA")
    fy, sx, sy = chiqui_pose(t)
    c = chi.resize((int(chi.width * sx), int(chi.height * sy)), Image.BILINEAR)
    # 그림자
    if fy > GROUND - 400:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); a = int(70 * (1 - (GROUND - fy) / 400))
        ImageDraw.Draw(sh).ellipse((CX - 230, GROUND - 30, CX + 230, GROUND + 30), fill=(90, 40, 0, max(0, a)))
        fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    fr.alpha_composite(c, (int(CX - c.width / 2), int(fy - c.height)))
    s = round(logo_scale(t), 3)
    if s > 0.03:
        lg = cache.get(s) or cache.setdefault(s, logo(s))
        fr.alpha_composite(lg, (int(LX - lg.width / 2), int(LY - lg.height / 2)))
    proc.stdin.write(fr.convert("RGB").tobytes())
proc.stdin.close(); proc.wait()
print("done", OUT)
