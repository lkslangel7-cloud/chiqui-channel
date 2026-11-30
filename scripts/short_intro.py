"""(2026-11-30, 사용자: 인트로 20초가 너무 김) edit_order.json의 오프닝 20초를 약 10초 짧은 인트로로 바꾼 edit_order_short.json을 만든다.
  1) 후크 3.5초: 그 화의 한 장면 + 대사 한 줄(아이가 '왜?' 하고 계속 보게 하는 문제 장면)
  2) 주제가 첫 줄 "쿵쿵 쾅! 쿵쿵 쾅!"(0~3.6초) + 끝 줄 "치키치키 출발!"(17.9~20.36초)
  3) 나머지는 원래대로, 시간만 앞으로 당김
사용: python3 -I scripts/short_intro.py episodes/ep11 --hook-line 4 [--hook-pad 0.5]
  --hook-line: edit_order.json lines의 번호(0부터). 그 대사가 나오는 클립을 후크로 쓴다.
→ python3 scripts/assemble_episode.py episodes/ep11 output/ep11_ko_v2_short_hq.mp4 --order=edit_order_short.json
"""
import json, sys
from pathlib import Path

ep = Path(sys.argv[1])
arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
hook_line, pad, HOOK = arg("--hook-line", 4), arg("--hook-pad", 0.5), 3.5
STING = "--sting" in sys.argv
NOHOOK = "--no-hook" in sys.argv  # (2026-11-30) 후크 없이 로고 2.2초로 바로 시작
if NOHOOK: HOOK = 0.0
STING_LEN = 3.0  # (2026-11-30) 치키 윙크 로고 3초(branding/sting3_ko.mp4)  # (2026-11-30) 주제가 두 줄 대신 3초 로고 인트로(branding/sting_ko.mp4, make_sting.py)
spec = json.loads((ep / "edit_order.json").read_text(encoding="utf-8"))
OPEN_END = 20.0  # 원래 오프닝 길이(영상 시작 20초)
first = [v for v in spec["video"] if v["start"] >= OPEN_END - 1e-6]
assert abs(first[0]["start"] - OPEN_END) < 1e-6, "오프닝 뒤 첫 장면이 20초에 시작하지 않음"

ln = spec["lines"][hook_line]
clip = next(v for v in first if v["start"] <= ln["at"] < v["start"] + v["dur"])
off = ln["at"] - clip["start"] + clip["from"]  # 클립 안에서 대사가 시작하는 곳
cfrom = max(clip["from"], off - pad)

A, B = 3.6, 20.36 - 17.9  # 주제가 첫 줄 / 끝 줄 길이
if STING: A, B = 0.0, STING_LEN
INTRO = HOOK + A + B
shift = INTRO - OPEN_END
new = dict(spec, title=spec["title"] + " (짧은 인트로)")
hookv = [] if NOHOOK else [dict(start=0, file=clip["file"], **{"from": round(cfrom, 2)}, dur=HOOK, note=f"후크: {ln['text']}")]
if STING:
    introv = [dict(start=HOOK, file="../../branding/sting3_ko.mp4", **{"from": 0}, dur=B, note=f"치키 타운 로고 인트로 {STING_LEN}초")]
else:
    introv = [dict(start=HOOK, file="../ep01/clips/ep01_v03.mp4", **{"from": 0}, dur=A, note="주제가 첫 줄 (1화 다섯 친구)"),
              dict(start=HOOK + A, file="../ep01/clips/ep01_v04.mp4", **{"from": 0}, dur=round(B, 2), note="치키치키 출발! (1화 점프)")]
new["video"] = hookv + introv + [dict(v, start=round(v["start"] + shift, 2)) for v in first]
new["lines"] = ([] if NOHOOK else [dict(ln, at=round(ln["at"] - clip["start"] - (cfrom - clip["from"]), 2))]) + \
               [dict(l, at=round(l["at"] + shift, 2)) for l in spec["lines"]]
mus = [m for m in spec["music"] if m["at"] >= OPEN_END - 1e-6]
hookm = [] if NOHOOK else [dict(file="../ep01/audio/songs/bgm.wav", at=0, **{"from": 0}, dur=HOOK, volume=0.25, fade_out=0.4, note="후크 배경음악")]
if STING:
    introm = [dict(file="../ep01/audio/songs/opening.wav", at=HOOK + 0.2, **{"from": 17.9}, dur=2.1, volume=0.9, fade_out=0.25, note="치키치키 출발! (로고 인트로)")]
else:
    introm = [dict(file="../ep01/audio/songs/opening.wav", at=HOOK, **{"from": 0}, dur=A, volume=0.9, fade_out=0.15, note="주제가 첫 줄"),
              dict(file="../ep01/audio/songs/opening.wav", at=HOOK + A, **{"from": 17.9}, dur=round(B, 2), volume=0.9, fade_in=0.1, fade_out=0.4, note="주제가 끝 줄")]
new["music"] = hookm + introm + [dict(m, at=round(m["at"] + shift, 2)) for m in mus]
caps = [c for c in spec.get("captions", []) if c["at"] >= OPEN_END - 1e-6]
new["captions"] = ([] if STING else [dict(at=HOOK, end=HOOK + A, text="쿵쿵 쾅! 쿵쿵 쾅!"), dict(at=HOOK + A, end=round(INTRO, 2), text="치키치키 출발!")]) + \
                  [dict(c, at=round(c["at"] + shift, 2), end=round(c["end"] + shift, 2)) for c in caps]
new["length"] = round(spec["length"] + shift, 2)
new["sfx_suggestions"] = [dict(s, at=round(s["at"] + shift, 2)) for s in spec.get("sfx_suggestions", []) if s["at"] >= OPEN_END]
(ep / ("edit_order_sting.json" if STING else "edit_order_short.json")).write_text(json.dumps(new, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"인트로 {INTRO:.2f}초 (원래 20초), 전체 {new['length']}초, 후크 = {clip['file']} {cfrom:.2f}초부터: {ln['text']}")
