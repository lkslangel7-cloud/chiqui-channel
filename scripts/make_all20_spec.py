"""20편 모음집 순서표 만들기 (2026-12-11, 사용자: 주제별 + 처음 30초 + 연결 장면 + 차분한 끝).
19화(첫눈 ep19)·20화(크리스마스 ep25)는 크리스마스 때 올리므로 뺀다.
사용법: python3 -I scripts/make_all20_spec.py  → episodes/compilations/all20/story_all20.json + chapters.txt
"""
import json, os
from pathlib import Path

R = Path(__file__).resolve().parent.parent
B = "episodes/compilations/all20"
V = {x["ep"]: x for x in json.load(open(R / "episodes/videos.json", encoding="utf-8"))}
# (챕터 이름, 연결 장면, 폴더 번호들 — 신나는 편·차분한 편 번갈아)
GROUPS = [
    ("생일 파티·숫자·색깔", None, ["14", "02", "01", "07"]),
    ("몸 튼튼 생활 습관 (양치·목욕·손 씻기·골고루 먹기)", "bridge1", ["12", "03", "16", "06", "11", "13"]),
    ("같이 노는 놀이 (기차·숨바꼭질·구조대·빵집)", "bridge2", ["15", "04", "21", "08", "20"]),
    ("마음과 약속, 잘 자요 (차례·다쳤을 때·정리·기분·잠자리)", "bridge3", ["18", "17", "10", "05", "09"]),
]
HOOK = ("14", 97.8, 117.0)  # 반응 1위 14화 생일: 노래 후렴 "쿵쿵 쾅! … 치키치키 생일!" → "하나 둘 셋 짠!" → "생일 축하해!" — 0초부터 노래
# (2026-12-12 사용자: 반응 좋은 편 = 9화 달님·14화 생일. 14화를 맨 앞, 9화는 차분한 마지막 그대로)


def cut(ep):
    f = R / f"episodes/ep{ep}/edit_order_sting.json"
    if not f.exists():
        f = R / f"episodes/ep{ep}/edit_order.json"
    m = json.load(open(f, encoding="utf-8"))["music"]
    start = round(m[0]["at"] + m[0]["dur"], 1) if m[0]["dur"] > 5 else 3.0  # 오프닝 노래 / 로고 3초 뒤
    end = round([x["at"] for x in m if "ending" in x["file"]][0] - 0.4, 1)  # 엔딩 주제가 앞까지 (엔딩 춤 영상이 0.4초 먼저 시작해서 그만큼 더 자름)
    return start, end


def seg(ep, a, b, label=""):
    f = V[ep]["file"] + "_nosubs"
    return {"file": f"output/{f}.mp4", "srt": f"output/{f}.srt", "from": a, "to": b, "label": label}


segs, chapters, t = [], [], 0.0
ep, a, b = HOOK
segs.append(seg(ep, a, b)); t += b - a
for name, bridge, eps in GROUPS:
    chapters.append((t if chapters else 0.0, name, []))  # 주제 챕터는 연결 장면("이번엔 …")부터
    if bridge:
        segs.append({"file": f"{B}/{bridge}.mp4", "from": 0, "to": 10.0, "label": ""})
        t += 10.0
    for ep in eps:
        a, b = cut(ep)
        chapters[-1][2].append((t, V[ep]["short"]))
        segs.append(seg(ep, a, b, V[ep]["short"])); t += b - a
json.dump({"segments": segs}, open(R / f"{B}/story_all20.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
lines = []
for ct, name, items in chapters:
    lines.append(f"{fmt(ct)} {name}")
open(R / f"{B}/chapters.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n\n# 편별 시작\n" + "\n".join(f"{fmt(x)} {n}" for _, _, it in chapters for x, n in it) + "\n")
print(open(R / f"{B}/chapters.txt", encoding="utf-8").read()); print(f"총 {fmt(t)} ({t:.1f}초)")
