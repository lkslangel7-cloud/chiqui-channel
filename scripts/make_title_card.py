"""제목 카드 3초 영상 (2026-12-19, 베베핀식 오프닝: 맛보기 → 로고 → 제목 카드 → 본편).
python3 -I scripts/make_title_card.py epXX "제목" "치키 타운 N화" S05 [글자색 r,g,b]
→ episodes/epXX/images/title_card.png, clips/title_card.mp4(내레이션 audio/ko/00_title_narr.wav ×1.4, 0.3초 뒤 + 1화 배경음악 0.15 — 12-21 27화 "쉬"가 음악에 묻혀 낮춤), clips/title_card.srt"""
import sys, glob, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = Path(__file__).resolve().parent.parent
ep, title, lab, scene = sys.argv[1:5]
col = tuple(int(c) for c in sys.argv[5].split(",")) if len(sys.argv) > 5 else (200, 40, 40)
E = R / "episodes" / ep
W, H = 2560, 1440
bg = Image.open(glob.glob(str(E / "images/web" / f"{scene}_*"))[0]).convert("RGB").resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))
bg = Image.blend(bg, Image.new("RGB", (W, H), (255, 255, 255)), 0.25).convert("RGBA")
F = str(R / "remotion/public/fonts/Jua.ttf")
f = ImageFont.truetype(F, 230); tw = f.getlength(title)
bw, bh = int(tw + 260), 520; x0, y0 = (W - bw) // 2, (H - bh) // 2 + 40
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0 + 14, y0 + 22, x0 + bw + 14, y0 + bh + 22), radius=90, fill=(60, 30, 10, 120))
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
d = ImageDraw.Draw(bg)
d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=90, fill=(255, 250, 235, 255), outline=(255, 140, 40, 255), width=22)
d.text((W / 2, y0 + bh / 2 + 10), title, font=f, fill=col, anchor="mm")
f2 = ImageFont.truetype(F, 96); lw = f2.getlength(lab)
d.rounded_rectangle((W / 2 - lw / 2 - 50, y0 - 90, W / 2 + lw / 2 + 50, y0 + 40), radius=60, fill=(255, 140, 40, 255), outline=(255, 255, 255, 255), width=8)
d.text((W / 2, y0 - 25), lab, font=f2, fill=(255, 255, 255), anchor="mm")
bg.convert("RGB").save(E / "images/title_card.png")
fc = ("[0:v]scale=2560:1440,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=90:s=2560x1440:fps=30,format=yuv420p[v];"
      "[1:a]volume=1.4,adelay=300|300,aresample=44100,aformat=channel_layouts=stereo[n];[2:a]volume=0.15,aresample=44100,aformat=channel_layouts=stereo[b];"
      "[n][b]amix=inputs=2:normalize=0:duration=longest,atrim=0:3.0[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "3.0", "-i", str(E / "images/title_card.png"), "-i", str(E / "audio/ko/00_title_narr.wav"),
                "-ss", "0", "-t", "3.0", "-i", str(R / "episodes/ep01/audio/songs/bgm.wav"), "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-c:a", "aac", "-b:a", "192k", "-t", "3.0", str(E / "clips/title_card.mp4")], check=True)
(E / "clips/title_card.srt").write_text(f"1\n00:00:00,300 --> 00:00:02,400\n{title}\n", encoding="utf-8")
print("ok", E / "clips/title_card.mp4")
