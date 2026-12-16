# 따라 부르기 쉬운 가사 초안 (23~27화, 폴더 ep22·23·24·26·27) — 사용자 미확정

- 2026-12-16. 사용자: "노래들이 따라부르기 힘들 것 같다" → 후렴 = 같은 줄 3번 + 끝맺음, 후렴 3번, 절마다 같은 틀·같은 글자 수, 빠른 곡 bpm 낮춤.
- 비교 페이지: https://claude.ai/artifact/EjPvCqLS1C5GuasEB8ZbUC
- 다시 만들기: `python3 prompts/singalong_draft/build.py prompts/singalong_draft/new.json prompts/singalong_draft/tpl.html <스크래치패드>/index.html` (저장소 루트에서)
- 사용자가 쓰기로 하면 songs_ep21_25/songs_ep26_30의 songs.json과 각 화 lyrics_ko.md에 반영한다. 아직 반영 안 함.
- (2026-12-16, 확인 대화 점검 반영) 24화 꽈당·깡충, 25화 4절 글자 수·"동그란 창문"·메아리 "동그라미", 27화 2·3절 끝말(들어가·왔어요). 화마다 note에 그림에 맞는 컷 배치를 적음.
- **조립 주의**: 새 틀은 후렴이 3번이라 2절 뒤 가운데 후렴(약 9~11초) 컷이 필요하다. 지금 `build()`(scripts/build_ep07_09.py)는 첫 후렴 + S09~S13 다섯 구간만 만들므로, 노래가 오면 ep21_swap처럼 가운데 후렴 컷을 끼우고 sec 항목을 하나 더 넣는다. 26화 4절(S06→S12)·27화 절 배치(S03·S07→S09→S10→S11·S12)도 note대로 바꾼다.
