"""16~20화 edit_order.json (build_ep07_09.py의 build()를 그대로 씀, 노래 받아쓰기 시간에 맞춤)."""
import json, sys
from pathlib import Path
_src = (Path(__file__).resolve().parent / "build_ep07_09.py").read_text(encoding="utf-8")
exec(_src.split("# 7화 사과")[0])
want = lambda ep: ep in sys.argv[1:] or not sys.argv[1:]

def split_run(ep):
    """노래 앞 첫 구간이 15초를 넘으면 1화 달리기 반 + 2화 다 같이 출발 반으로 나눈다 (14화와 같음)."""
    p = R / ep / "edit_order.json"; d = json.loads(p.read_text(encoding="utf-8"))
    i = next(i for i, x in enumerate(d["video"]) if x["file"].endswith("ep01_v05.mp4"))
    a = d["video"][i]; h = round(a["dur"] / 2, 2)
    d["video"][i:i + 1] = [dict(a, dur=h, speed=1.0), dict(start=round(a["start"] + h, 2), file="../ep02/clips/ep02_s08.mp4", **{"from": 0}, dur=round(a["dur"] - h, 2), note="다 같이 출발 (2화, 노래 후렴)")]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")

# 16화 목욕하자 뽀글뽀글 (노래 69.6초 중 앞 65.5초, 2026-11-30 받아쓰기: 후렴 5.7, 1절 15.5, 2절 25.0, 3절 34.7, 4절 44.1, 후렴 54.0~63.3)
if want("ep16"):
  build("ep16", "16화 목욕하자 뽀글뽀글!", "bath_song.wav", 65.5,
  [(15.2, {}, [5.7, 8.4, 10.8, 13.2, 15.5, 17.8, 22.0]), (24.7, {}, [25.0, 27.3, 31.6]), (34.4, {}, [34.7, 37.0, 41.1]), (43.8, {}, [44.1, 46.5, 50.6]), (53.7, {}, [54.0, 56.3, 58.9, 61.2])],
  [("02", 10, {}), ("03", 5, {}), ("04", 5, {}), ("05", 5, {}), ("06", 5, {}), ("07", 4, {})],
  [(21.0, "01_chiqui.wav", "치키", "아이, 지저분해!"), (31.0, "02_bau.wav", "바우 할아버지", "다 같이 목욕하자!"), (36.0, "03_all.wav", "모두", "좋아!"),
   (46.0, "04_narr.wav", "내레이션", "보글보글 따뜻해요."), (50.3, "05_chiqui.wav", "치키", "머리부터 쓱쓱!")],
  [("14", 5, {}), ("15", 10, {}), ("16", 10, {}), ("17", 10, {}), ("18", 10, {})],
  [(0.5, "06_narr.wav", "내레이션", "어디가 아직 지저분할까?"), (5.8, "07_chiqui.wav", "치키", "발가락이다!"), (7.6, "08_all.wav", "모두", "하하하!"),  # S15 0~4초에 발가락 진흙
   (16.0, "09_bau.wav", "바우 할아버지", "씻고 나면 기분도 반짝!"), (36.5, "10_all.wav", "모두", "깨끗해!")])
  split_run("ep16")
