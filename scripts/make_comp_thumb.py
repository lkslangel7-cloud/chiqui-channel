"""모음집 썸네일 (2026-12-11, 사용자: 아기상어·뽀로로 모음 썸네일 느낌).
얼굴이 크게 보이게 장면을 확대 + 굵은 색 테두리 + 아래 왼쪽 주제 상자 + 위 오른쪽 치키 얼굴 시간 + 위 왼쪽 채널 로고.
사용법: python3 -I scripts/make_comp_thumb.py [--notext] [--only=16_22]   (아래 JOBS를 모두, 또는 이름이 맞는 것만 만든다)
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True
R = Path(__file__).resolve().parent.parent
F = str(R / "remotion/public/fonts/Jua.ttf")
W, H = 1280, 720
C = R / "episodes/compilations"
HEAD_CUT = 0.62  # chiqui_cutout.png 위쪽 이만큼이 머리

# (출력, 장면 그림, 확대 중심 x·y(0~1), 확대 배율, 주제 글자, 시간, 테두리 색, 상자 색, 글자 색)
JOBS = [
    ("thumbnail2_story_01_05.png", "episodes/ep01/images/thumb_frame.png", (0.40, 0.48), 1.30, "숫자·색깔", "12분", (255, 140, 40), (255, 226, 60), (40, 140, 60)),
    ("thumbnail2_songs_01_05.png", "episodes/ep05/images/web/S14_V3R*", (0.42, 0.42), 1.40, "숫자·색깔 동요", "6분", (90, 170, 240), (255, 226, 60), (230, 90, 30)),
    ("thumbnail2_story_06_10.png", "episodes/ep06/images/web/S03_*", (0.40, 0.42), 1.40, "손 씻기·정리", "12분", (70, 180, 90), (255, 226, 60), (40, 120, 200)),
    ("thumbnail2_songs_06_10.png", "episodes/ep06/images/web/S16_*", (0.42, 0.45), 1.35, "손 씻기 동요", "6분", (160, 110, 220), (255, 226, 60), (140, 70, 200)),
    ("thumbnail2_story_11_15.png", "episodes/ep11/images/web/S14_*", (0.48, 0.42), 1.40, "골고루 먹기", "12분", (255, 120, 90), (255, 226, 60), (40, 140, 60)),
    ("thumbnail2_songs_11_15.png", "episodes/ep12/images/web/S05_*", (0.47, 0.38), 1.55, "체조·기차 동요", "6분", (40, 170, 200), (255, 226, 60), (230, 90, 30)),
    ("thumbnail2_story_16_22.png", "episodes/ep16/images/web/S09_*", (0.47, 0.40), 1.40, "목욕·차례 지키기", "12분", (70, 170, 230), (255, 226, 60), (40, 120, 200)),
    ("thumbnail2_songs_16_22.png", "episodes/ep20/images/web/S14_*", (0.45, 0.50), 1.08, "목욕·빵집 동요", "5분", (255, 140, 40), (255, 226, 60), (230, 90, 30)),
    ("thumbnail2_story_19_26.png", "episodes/ep19/images/web/S14_*", (0.47, 0.42), 1.30, "첫눈·운동회", "13분", (120, 150, 230), (255, 226, 60), (40, 120, 200)),
    ("thumbnail2_songs_19_26.png", "episodes/ep22/images/web/S05_*", (0.45, 0.45), 1.35, "모래성·모양 동요", "6분", (40, 180, 200), (255, 226, 60), (230, 90, 30)),
    ("thumbnail2_story_23_26.png", "episodes/ep23/images/web/S17_*", (0.45, 0.47), 1.18, "운동회·모래성", "11분", (255, 140, 40), (255, 226, 60), (40, 120, 200)),  # (12-21) 19_26에서 첫눈 뺌
    ("thumbnail2_songs_23_26.png", "episodes/ep23/images/web/S07_*", (0.50, 0.50), 1.30, "운동회·모양 동요", "5분", (70, 180, 90), (255, 226, 60), (230, 90, 30)),
]


def scene(path, center, zoom):
    p = sorted(R.glob(path))[0] if "*" in path else R / path
    im = Image.open(p).convert("RGB")
    s = max(W / im.width, H / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * center[0] - W / 2), 0), im.width - W)
    y = min(max(round(im.height * center[1] - H / 2), 0), im.height - H)
    return im.crop((x, y, x + W, y + H)).convert("RGBA")


def shadow(im, box, r, off=(6, 10), blur=10, a=150):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0] + off[0], box[1] + off[1], box[2] + off[0], box[3] + off[1]), radius=r, fill=(40, 25, 10, a))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))


def star(cx, cy, ro, ri, n=5):
    pts = []
    for i in range(n * 2):
        a = -math.pi / 2 + i * math.pi / n
        rr = ro if i % 2 == 0 else ri
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def make(out, src, center, zoom, label, dur, border, box, txt, top=False):
    im = scene(src, center, zoom)
    d = ImageDraw.Draw(im)
    if label:  # 주제 상자 (아래 왼쪽). label=None이면 글자 없는 판 (2026-12-15 사용자: 썸네일 제목 없애 보기)
        # 주제 상자 (아래 왼쪽)
        size = 116
        f = ImageFont.truetype(F, size)
        while f.getlength(label.replace("·", " ")) > 760:
            size -= 4
            f = ImageFont.truetype(F, size)
        parts = label.split("·")
        dot = round(size * 0.42)  # 가운데 점 자리 (Jua 글꼴에 · 가 없어 직접 그린다)
        tw = sum(f.getlength(t) for t in parts) + dot * (len(parts) - 1)
        bx0, by1 = 34, H - 34
        bx1, by0 = bx0 + tw + 76, by1 - size - 56
        if top:  # 키 큰 친구가 아래를 가릴 때: 로고 아래 하늘 쪽에
            by0 = 150
            by1 = by0 + size + 56
        shadow(im, (bx0, by0, bx1, by1), 26)
        d.rounded_rectangle((bx0, by0, bx1, by1), radius=26, fill=box + (255,), outline=(255, 255, 255, 255), width=7)
        x = bx0 + 38
        for i, t in enumerate(parts):
            if i:
                cx0, cy0, rr = x + dot / 2, by0 + 28 + size * 0.5, size * 0.09
                d.ellipse((cx0 - rr - 3, cy0 - rr - 3, cx0 + rr + 3, cy0 + rr + 3), fill=(255, 255, 255))
                d.ellipse((cx0 - rr, cy0 - rr, cx0 + rr, cy0 + rr), fill=txt)
                x += dot
            d.text((x, by0 + 22), t, font=f, fill=txt, stroke_width=4, stroke_fill=(255, 255, 255))
            x += f.getlength(t)
    # 시간 (위 오른쪽): 치키 얼굴 + 턱 아래 이름표 (2026-12-11 사용자: 별 대신 치키 얼굴)
    head = Image.open(R / "branding/chiqui_cutout.png").convert("RGBA")
    head = head.crop((0, 0, head.width, round(head.height * HEAD_CUT)))
    hw = 230
    head = head.resize((hw, round(head.height * hw / head.width)), Image.LANCZOS)
    a = head.split()[-1]
    ring = a.filter(ImageFilter.MaxFilter(15))
    hx, hy = W - 34 - hw - 8, 28
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste(Image.new("RGBA", head.size, (40, 25, 10, 150)), (hx + 5, hy + 9), ring)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    im.paste(Image.new("RGBA", head.size, (255, 255, 255, 255)), (hx, hy), ring)
    im.alpha_composite(head, (hx, hy))
    fs = ImageFont.truetype(F, 56)
    tw2 = fs.getlength(dur)
    tx0, ty0 = hx + hw / 2 - tw2 / 2 - 24, hy + head.height - 12
    shadow(im, (tx0, ty0, tx0 + tw2 + 48, ty0 + 76), 38, off=(4, 6), blur=6, a=120)
    d.rounded_rectangle((tx0, ty0, tx0 + tw2 + 48, ty0 + 76), radius=38, fill=(255, 255, 255, 255), outline=(255, 140, 40, 255), width=6)
    d.text((tx0 + 24, ty0 + 8), dur, font=fs, fill=(230, 80, 30))
    # 채널 로고 (위 왼쪽): 치키 타운 글자 (얼굴은 오른쪽 위에 있으므로 글자만)
    fl = ImageFont.truetype(F, 50)
    lw = fl.getlength("치키 타운")
    shadow(im, (40, 36, 40 + lw + 56, 126), 45, off=(4, 6), blur=6, a=110)
    d.rounded_rectangle((40, 36, 40 + lw + 56, 126), radius=45, fill=(255, 140, 40, 255), outline=(255, 255, 255, 255), width=5)
    d.text((40 + 28, 52), "치키 타운", font=fl, fill=(255, 255, 255))
    # 굵은 색 테두리
    fr = Image.new("RGBA", im.size, border + (255,))
    hole = Image.new("L", im.size, 255)
    ImageDraw.Draw(hole).rounded_rectangle((18, 18, W - 19, H - 19), radius=34, fill=0)
    im.paste(fr, (0, 0), hole)
    im.convert("RGB").save(C / out)
    print("ok", out)


if __name__ == "__main__":
    import sys, glob
    # 20편 전체 모음집 (A: 14화 생일 파티, 바우는 화면 밖 / B: 1화 공룡알)
    ALL20 = [
        ("all20/thumb_A.png", (glob.glob(str(R / "episodes/ep14/images/web/S18_*")) or [""])[0], (0.95, 0.42), 1.36, "생일 파티", "47분", (255, 140, 40), (255, 226, 60), (40, 140, 60), True),
        ("all20/thumb_B.png", str(R / "episodes/ep01/images/f62.png"), (0.50, 0.45), 1.22, "숫자·습관·놀이", "47분", (90, 170, 240), (255, 226, 60), (230, 90, 30), False),
    ]
    jobs = ALL20 if "--all20" in sys.argv else JOBS
    only = [x[7:] for x in sys.argv if x.startswith("--only=")]  # --only=16_22 처럼 이름에 들어간 것만
    if only:
        jobs = [j for j in jobs if any(o in j[0] for o in only)]
    for j in jobs:
        if "--notext" in sys.argv:  # 글자(주제 상자) 없는 판 → thumbnail3_ / thumb_X_notext
            out = j[0].replace("thumbnail2_", "thumbnail3_").replace(".png", "_notext.png" if j[0].startswith("all20/") else ".png")
            make(out, j[1], j[2], j[3], None, *j[5:])
        else:
            make(*j)
