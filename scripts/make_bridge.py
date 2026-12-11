"""모음집 주제 바뀜 연결 장면 (크레딧 0): 다섯 친구 클립 + 이야기 배경음악 + 가운데 아래 큰 글자 상자.
사용법: python3 -I scripts/make_bridge.py <out.mp4> "<글자>" <bgm 시작초> <클립[:from:dur[:rev]]> ...
"""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = Path(__file__).resolve().parent.parent
F = str(R / "remotion/public/fonts/Jua.ttf")
W, H = 2560, 1440
out, text, bgm0, clips = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4:]

# 글자 상자 PNG
im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
f = ImageFont.truetype(F, 150)
tw = f.getlength(text)
pw, ph = tw + 160, 250
x0, y0 = (W - pw) / 2, H - ph - 110
sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((x0 + 8, y0 + 16, x0 + pw + 8, y0 + ph + 16), radius=125, fill=(60, 35, 10, 150))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(im)
d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius=125, fill=(255, 226, 60, 255), outline=(255, 255, 255, 255), width=14)
d.text((x0 + 80, y0 + 40), text, font=f, fill=(230, 90, 30), stroke_width=8, stroke_fill=(255, 255, 255))
tmp = Path(tempfile.mkdtemp())
im.save(tmp / "cap.png")

args, fc, total = [], [], 0.0
for i, c in enumerate(clips):
    p = c.split(":")
    src, fr, du = p[0], float(p[1]) if len(p) > 1 else 0.0, float(p[2]) if len(p) > 2 else None
    rev = len(p) > 3 and p[3] == "rev"
    if du is None:
        du = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(R / src)], capture_output=True, text=True).stdout) - fr
    args += ["-ss", str(fr), "-t", str(du), "-i", str(R / src)]
    fc.append(f"[{i}:v]scale={W}:{H}:flags=lanczos,fps=30,format=yuv420p,setsar=1{',reverse' if rev else ''},setpts=PTS-STARTPTS[c{i}]")
    total += du
n = len(clips)
fc.append("".join(f"[c{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[base]")
args += ["-loop", "1", "-t", str(total), "-i", str(tmp / "cap.png")]
fc.append(f"[{n}:v]format=rgba,fade=t=in:st=0.2:d=0.4:alpha=1,fade=t=out:st={total - 0.6}:d=0.4:alpha=1[cap]")
fc.append("[base][cap]overlay=0:0:format=auto,format=yuv420p[v]")
args += ["-ss", str(bgm0), "-t", str(total), "-i", str(R / "episodes/ep01/audio/songs/bgm.wav")]
fc.append(f"[{n + 1}:a]aresample=44100,volume=0.35,afade=t=in:d=0.5,afade=t=out:st={total - 0.6}:d=0.6[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", out], check=True)
print("ok", out, total)
