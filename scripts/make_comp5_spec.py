"""5편 모음집 순서표 만들기 (2026-12-18, 11~15화와 같은 방식).
이야기 모음: 로고 3초 한 번 → 각 화 3초~엔딩 주제가 0.4초 앞 → 마지막 화 엔딩 한 번.
노래 모음: 로고 3초 → 각 화 노래 부분만 (순서는 비슷한 곡이 이어지지 않게 섞음) → 마지막 화 엔딩.
16화부터는 화면 자막 없는 판(_nosubs)을 이어 붙이고 SRT를 합친다.
사용법: python3 -I scripts/make_comp5_spec.py <이름> <이야기 순서 폴더번호,...> <노래 순서 폴더번호,...> [이야기 훅 폴더번호:시작:끝]
  훅(2026-12-19, 처음 15~20초에 절반이 나가서): 이야기 모음 맨 앞에 노래 후렴 몇 초를 붙이고 그 뒤에 로고 → story_ep<이름>_hook.json
  예) python3 -I scripts/make_comp5_spec.py 16_20 16,17,18,19,25 18,19,16,17,25
→ episodes/compilations/story_ep<이름>.json, songs_ep<이름>.json + 챕터 출력
"""
import json, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
V = {x["ep"]: x for x in json.load(open(R / "episodes/videos.json", encoding="utf-8"))}
name, story, songs = sys.argv[1], sys.argv[2].split(","), sys.argv[3].split(",")
hook = sys.argv[4].split(":") if len(sys.argv) > 4 else None


def music(ep):
    f = R / f"episodes/ep{ep}/edit_order_sting.json"
    return json.load(open(f, encoding="utf-8"))["music"]


def src(ep):
    b = f"output/ep{ep}_ko_body_hq_nosubs"  # (12-24) 27화부터는 완성본 맨 앞에 맛보기·제목 카드가 있어서, 그것이 없는 본편(body)을 쓴다
    if V[ep]["no"] >= 27:
        return b + ".mp4", b + ".srt"
    f = V[ep]["file"] + ("_nosubs" if V[ep]["no"] >= 16 else "")
    return f"output/{f}.mp4", f"output/{f}.srt"


def seg(ep, a, b, label=""):
    f, s = src(ep)
    return {"file": f, "srt": s, "from": round(a, 2), "to": round(b, 2), "label": label}


def label(ep):
    return V[ep]["short"]  # (12-19 사용자) 모음집 배지는 화 번호 없이 제목만


def ending(ep):
    m = music(ep)
    e = [x for x in m if "ending" in x["file"]][0]
    return round(e["at"] - 0.4, 1), round(e["at"] + e["dur"], 1)


fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
for kind, order in (("story", story), ("songs", songs)):
    segs, ch, t = [seg(order[0], 0, 3.0)], [(0, "치키 타운")], 3.0
    if kind == "story" and hook:  # 후렴 훅 → 로고 → 본편
        h = seg(hook[0], float(hook[1]), float(hook[2]))
        segs.insert(0, h); t += h["to"] - h["from"]
        ch = [(0, "치키 타운")]  # 유튜브 챕터는 10초 이상이어야 해서 훅·로고를 한 챕터로
    for ep in order:
        if kind == "story":
            a, b = 3.0, ending(ep)[0]
        else:
            s = [x for x in music(ep) if "_song" in x["file"]][0]
            a, b = s["at"], s["at"] + s["dur"]
        ch.append((t, f'{V[ep]["short"]} ({V[ep]["theme"]})' if kind == "story" else V[ep]["short"]))
        segs.append(seg(ep, a, b, label(ep))); t += b - a
    a, b = ending(order[-1])
    ch.append((t, "엔딩 노래"))
    if ch[1][0] - ch[0][0] < 10:  # (12-21) 첫 챕터 3초(로고)는 유튜브 최소 10초에 걸려 챕터가 다 안 보임 → 첫 화를 0:00으로
        ch = [(0, ch[1][1])] + ch[2:]
    segs.append(seg(order[-1], a, b)); t += b - a
    json.dump({"segments": segs}, open(R / f"episodes/compilations/{kind}_ep{name}{'_hook' if kind == 'story' and hook else ''}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"== {kind} {fmt(t)} ({t:.1f}초)")
    print("\n".join(f"{fmt(x)} {n}" for x, n in ch))
