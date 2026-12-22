"""제목 없는 썸네일(1280x720): 장면 그림을 얼굴 쪽으로 확대 + 왼쪽 아래에 치키 얼굴 + 채널 이름 「치키 타운」만 (2026-12-22, 사용자).
오른쪽 아래는 재생 시간 배지 자리라 비운다.
사용법: python3 -I scripts/make_thumbnail_logo.py <장면 png> <출력 png> [가운데x 0~1=0.45] [가운데y 0~1=0.31] [보이는 너비 0~1=0.62] [모음집 시간 "12분"]
        python3 -I scripts/make_thumbnail_logo.py --all   (episodes/thumbnails_logo.json의 것을 모두 → episodes/thumbnails_logo/)"""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = Path(__file__).resolve().parent.parent
F = str(R / "remotion/public/fonts/Jua.ttf")
S = 3  # 크게 그려서 줄인다 (테두리 매끈하게)


def logo():
    """치키 얼굴(branding/chiqui_cutout.png의 머리, 흰 테두리) + 채널 이름. 한 번만 그려서 다시 쓴다."""
    L = Image.new("RGBA", (1280 * S, 720 * S), (0, 0, 0, 0))
    head = Image.open(R / "branding/chiqui_cutout.png").convert("RGBA").crop((0, 0, 283, 250))
    hw = 190 * S
    head = head.resize((hw, round(hw * 250 / 283)), Image.LANCZOS)
    hx, hy = 30 * S, 696 * S - head.height
    m = Image.new("L", L.size, 0)
    m.paste(head.getchannel("A").point(lambda v: 255 if v > 110 else 0), (hx, hy))
    ring = m.resize((1280, 720), Image.LANCZOS).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1.5))
    ring = ring.point(lambda v: min(255, max(0, (v - 90) * 4))).resize(L.size, Image.LANCZOS)
    L.paste((255, 255, 255, 255), (0, 0), ring)
    L.alpha_composite(head, (hx, hy))
    ImageDraw.Draw(L).text((232 * S, 690 * S), "치키 타운", font=ImageFont.truetype(F, 100 * S), anchor="lb",
                           fill=(255, 138, 36), stroke_width=12 * S, stroke_fill=(255, 255, 255))
    return L.resize((1280, 720), Image.LANCZOS)


def badge(dur):
    """모음집 시간: 오른쪽 위 노란 알 모양 + 큰 숫자 + 「분」."""
    L = Image.new("RGBA", (1280 * S, 720 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    x0, y0, x1, y1 = [v * S for v in (1034, 24, 1252, 242)]
    d.ellipse((x0, y0, x1, y1), fill=(255, 255, 255))
    d.ellipse((x0 + 10 * S, y0 + 10 * S, x1 - 10 * S, y1 - 10 * S), fill=(255, 214, 40))
    c = (x0 + x1) // 2
    d.text((c, y0 + 88 * S), dur.replace("분", ""), font=ImageFont.truetype(F, 124 * S), anchor="mm", fill=(232, 74, 28), stroke_width=7 * S, stroke_fill=(255, 255, 255))
    d.text((c, y0 + 170 * S), "분", font=ImageFont.truetype(F, 62 * S), anchor="mm", fill=(232, 74, 28), stroke_width=6 * S, stroke_fill=(255, 255, 255))
    return L.resize((1280, 720), Image.LANCZOS)


LOGO = logo()


def make(src, out, cx=0.45, cy=0.31, z=0.62, dur=None):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    cw = min(w * z, w, h * 16 / 9)
    ch = cw * 9 / 16
    x = min(max(cx * w - cw / 2, 0), w - cw)
    y = min(max(cy * h - ch / 2, 0), h - ch)
    im = im.crop((round(x), round(y), round(x + cw), round(y + ch))).resize((1280, 720), Image.LANCZOS).convert("RGBA")
    for L in [LOGO] + ([badge(dur)] if dur else []):
        sh = Image.new("RGBA", im.size, (50, 30, 10, 0))
        sh.putalpha(L.getchannel("A").point(lambda v: int(v * 0.6)))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (4, 7))
        im.alpha_composite(L)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    im.convert("RGB").save(out)
    print("ok", out)


if __name__ == "__main__":
    if sys.argv[1] == "--all":
        for j in json.loads((R / "episodes/thumbnails_logo.json").read_text(encoding="utf-8")):
            g = sorted(R.glob(j["src"]))
            if not g:
                print("그림 없음", j["out"], j["src"])
                continue
            make(g[0], R / "episodes/thumbnails_logo" / j["out"], *j["crop"], j.get("dur"))
    else:
        a = sys.argv[3:]
        make(sys.argv[1], sys.argv[2], *([float(v) for v in a[:3]] + [0.45, 0.31, 0.62][len(a[:3]):]), a[3] if len(a) > 3 else None)
