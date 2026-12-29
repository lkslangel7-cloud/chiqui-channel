"""35화: 12번 장면의 공을 카메라가 멈춘 다른 장면(S06·S05·S07)의 횡단보도에 얹는다 (2026-12-29, 사용자 지적: 빨간불에 공이 사라져 주워 온 것처럼 보임).
쓰기: python3 scripts/add_ball_ep35.py  → clips/ep35_s06_ball.mp4 등"""
import subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
C = Path(__file__).resolve().parent.parent / "episodes/ep35/clips"
PLACE = {"s06": (687, 525, 1.05), "s05": (741, 535, 1.10), "s07": (656, 520, 1.0)}   # 공 가운데 x, y, 크기 배율 (1280x720)
with tempfile.TemporaryDirectory() as T:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "8", "-i", str(C / "ep35_s12.mp4"), "-frames:v", "1", f"{T}/f.png"], check=True)
    ball = Image.open(f"{T}/f.png").convert("RGB").crop((718, 487, 798, 567))          # 공 가운데 = (758, 527.5)
    S = 4; m = Image.new("L", (80 * S, 80 * S)); ImageDraw.Draw(m).ellipse([10.5 * S, 11 * S, 69.5 * S, 70 * S], fill=255)
    ball.putalpha(m.resize((80, 80), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6)))
    for s, (x, y, k) in PLACE.items():
        o = Image.new("RGBA", (1280, 720), (0, 0, 0, 0)); sh = Image.new("L", (1280, 720))
        d = ImageDraw.Draw(sh); d.ellipse([x - 33 * k, y + 19 * k, x + 27 * k, y + 35 * k], fill=120)
        o.paste((110, 60, 30, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(4)))
        b = ball.resize((round(80 * k),) * 2, Image.LANCZOS); o.alpha_composite(b, (round(x - 40 * k), round(y - 40.5 * k)))
        o.save(f"{T}/{s}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(C / f"ep35_{s}.mp4"), "-i", f"{T}/{s}.png", "-filter_complex", "[0:v][1:v]overlay=format=auto,format=yuv420p[v]",
                        "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "12", "-preset", "medium", str(C / f"ep35_{s}_ball.mp4")], check=True)
