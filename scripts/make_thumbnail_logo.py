"""제목 없는 썸네일(1280x720): 장면 그림을 얼굴 쪽으로 확대 + 왼쪽 아래에 채널 이름 「치키 타운」만 (2026-12-22, 사용자).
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
f = ImageFont.truetype(F, 118); xy = (44, 706); t = "치키 타운"
sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).text((xy[0] + 4, xy[1] - 12), t, font=f, anchor="lb", fill=(50, 30, 10, 170), stroke_width=14, stroke_fill=(50, 30, 10, 170))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
ImageDraw.Draw(im).text((xy[0], xy[1] - 18), t, font=f, anchor="lb", fill=(255, 138, 36), stroke_width=14, stroke_fill=(255, 255, 255))
im.convert("RGB").save(out); print("ok", out)
