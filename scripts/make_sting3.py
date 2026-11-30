"""(2026-11-30) 로고 인트로 3판: Kling 3.0으로 만든 치키 윙크 영상(branding/sting_wink_kling_bc1c37b6.mp4, 7.5크레딧) 1.0~4.0초 + 오른쪽 "치키 타운" 로고 톡.
0.6~0.8초는 두 눈을 다 감고(깜빡) 눈이 이상해서 1.0초부터 쓴다(한쪽 눈 윙크 + 손 흔들기, 다리 4개, 배경·크기 고정 확인).
소리: 1화 오프닝 끝 "치키치키 출발!"(2.1초).
사용: python3 -I scripts/make_sting3.py → branding/sting3_ko.mp4 (2560x1440, 3초)
"""
import math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = Path(__file__).resolve().parent.parent
SRC = R / "branding/sting_wink_kling_bc1c37b6.mp4"
OUT = R / "branding/sting3_ko.mp4"
W, H, FPS, START, DUR = 2560, 1440, 30, 1.4, 3.0  # (2026-11-30 사용자: 3초로)
# (2026-11-30 사용자: 윙크로 시작하면 이상, 눈 뜬 채 시작해서 윙크) 1.4~4.4초를 거꾸로 재생: 눈 뜸·팔 내림 → 팔 들고 0.6초쯤 윙크 → 윙크한 채 손 흔들기
REVERSE = True
FONT = str(R / "remotion/public/fonts/Jua.ttf")
LX, LY = 1800, 640

def out_back(u, s=1.7): u -= 1; return u * u * ((s + 1) * u + s) + 1
def logo_scale(t):
    if t < 0.15: return 0
    if t < 0.45: return out_back((t - 0.15) / 0.3)
    return 1 + 0.018 * math.sin((t - 0.45) * 2 * math.pi * 2.2)

def logo(scale):
    s1, s2 = max(1, int(280 * scale)), max(1, int(124 * scale))
    f1, f2 = ImageFont.truetype(FONT, s1), ImageFont.truetype(FONT, s2)
    sw1, sw2 = max(1, int(20 * scale)), max(1, int(11 * scale))
    t1, t2 = "치키 타운", "Chiqui Town"
    w = int(max(f1.getlength(t1), f2.getlength(t2))) + 2 * sw1 + 60
    img = Image.new("RGBA", (w, s1 + s2 + 4 * sw1 + 80), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    x1 = (w - f1.getlength(t1)) / 2; x2 = (w - f2.getlength(t2)) / 2; y2 = s1 + 2 * sw1 + 6
    ds.text((x1 + 10, sw1 + 16), t1, font=f1, fill=(20, 60, 120, 110), stroke_width=sw1, stroke_fill=(20, 60, 120, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(1, int(10 * scale)))))
    d = ImageDraw.Draw(img)
    d.text((x1, sw1), t1, font=f1, fill=(255, 138, 36), stroke_width=sw1, stroke_fill=(255, 255, 255))
    d.text((x2, y2), t2, font=f2, fill=(255, 255, 255), stroke_width=sw2, stroke_fill=(214, 92, 10))
    return img

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(START), "-t", str(DUR), "-i", str(SRC),
                        "-vf", ("reverse," if REVERSE else "") + f"fps={FPS},scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-ss", "17.9", "-t", "2.1", "-i", str(R / "episodes/ep01/audio/songs/opening.wav"),
                        "-filter_complex", f"[1:a]afade=t=out:st=1.85:d=0.25,adelay=200|200,apad,atrim=0:{DUR}[a]", "-map", "0:v", "-map", "[a]",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(DUR), str(OUT)],
                       stdin=subprocess.PIPE)
cache, i = {}, 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    fr = Image.frombytes("RGB", (W, H), buf).convert("RGBA"); t = i / FPS
    s = round(logo_scale(t), 3)
    if s > 0.03:
        lg = cache.get(s) or cache.setdefault(s, logo(s))
        fr.alpha_composite(lg, (int(LX - lg.width / 2), int(LY - lg.height / 2)))
    enc.stdin.write(fr.convert("RGB").tobytes()); i += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("done", OUT, i, "frames")
