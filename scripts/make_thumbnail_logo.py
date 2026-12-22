"""제목 없는 썸네일(1280x720): 장면 그림을 얼굴 쪽으로 확대 + 왼쪽 아래에 치키 얼굴 + 채널 이름 「치키 타운」만 (2026-12-22, 사용자).
오른쪽 아래는 재생 시간 배지 자리라 비운다.
사용법: python3 -I scripts/make_thumbnail_logo.py <장면 png> <출력 png> [가운데x 0~1=0.45] [가운데y 0~1=0.31] [보이는 너비 0~1=0.62]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = str(Path(__file__).resolve().parent.parent / "remotion/public/fonts/Jua.ttf")
src, out = sys.argv[1:3]
cx, cy, z = [float(a) for a in sys.argv[3:6]] + [0.45, 0.31, 0.62][len(sys.argv[3:6]):]
im = Image.open(src).convert("RGB"); w, h = im.size
cw = w * z; ch = cw * 9 / 16
x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
im = im.crop((round(x), round(y), round(x + cw), round(y + ch))).resize((1280, 720), Image.LANCZOS).convert("RGBA")
# 로고: 치키 얼굴(branding/chiqui_cutout.png의 머리, 흰 테두리) + 채널 이름
R = Path(__file__).resolve().parent.parent
S = 3  # 크게 그려서 줄인다 (테두리 매끈하게)
L = Image.new("RGBA", (1280 * S, 720 * S), (0, 0, 0, 0))
head = Image.open(R / "branding/chiqui_cutout.png").convert("RGBA").crop((0, 0, 283, 250))
hw = 190 * S; head = head.resize((hw, round(hw * 250 / 283)), Image.LANCZOS)
hx, hy = 30 * S, 696 * S - head.height
m = Image.new("L", L.size, 0); m.paste(head.getchannel("A").point(lambda v: 255 if v > 110 else 0), (hx, hy))
ring = m.resize((1280, 720), Image.LANCZOS).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: min(255, max(0, (v - 90) * 4))).resize(L.size, Image.LANCZOS)
L.paste((255, 255, 255, 255), (0, 0), ring); L.alpha_composite(head, (hx, hy))
f = ImageFont.truetype(F, 100 * S)
ImageDraw.Draw(L).text((232 * S, 690 * S), "치키 타운", font=f, anchor="lb", fill=(255, 138, 36), stroke_width=12 * S, stroke_fill=(255, 255, 255))
L = L.resize((1280, 720), Image.LANCZOS)
sh = Image.new("RGBA", im.size, (50, 30, 10, 0)); sh.putalpha(L.getchannel("A").point(lambda v: int(v * 0.6)))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (4, 7)); im.alpha_composite(L)
im.convert("RGB").save(out); print("ok", out)
