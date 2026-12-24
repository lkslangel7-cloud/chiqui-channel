# 29화. 우산 쓰고 첨벙첨벙! — 비 오는 날 진행 상태

| 항목 | 상태 |
| --- | --- |
| 대본·가사·프롬프트 | 완료 (2026-11-20) |
| 그림 16장 | 완료 |
| 영상 16컷 | 완료 |
| 노래 | 받음 (2026-12-23) |
| 음성 | 완료 (2026-12-23) |
- (2026-11-24) 그림 1차 16장 받음(한 장에 모아 우산 색·큰 나무 비교). 15장 합격: S02 NWhpUHyeTEs, S03 ZX-kUUHN7TI, S04 tH1pw_27WDc, S05 Pw7dKyaY36g, S06 5E1RddVGJWc, S07 Itr6wgedOa8, S09 1d_umj1cshw, S10 HAkRbTf7tNk, S11 bSeswYW65r4, S12 LIGiEe5Hi6I, S13 CXn_twDr9w0, S14 Ty1o_vxdS90, S15 F6N4dOJIOQE, S16 lOvtARdCV6M, S18 vyTJzhI2rqc. (S02·S06·S16 비 오는데 무지개가 살짝 보임 — 작은 차이라 합격)
- 불합격: S17 dITWaE-KeHc(바닥에 초록 우산까지 4개 — 토롱은 우산이 없었음) → '우산 딱 3개(주황·노랑·하늘색), 초록 우산 없음' 추가. 남음: S17.
- (2026-11-24) S17 l3FQ9n_8ock 합격(우산 3개 주황·노랑·하늘색). S16을 nKfxVhKYyg4로 바꿈(무지개 없음, 같은 나무·보라 모자; 옛 lOvtARdCV6M는 web_old). **그림 16장 모두 합격** (파일 16개 확인).
- (2026-11-24) S18은 공통 컷(ending_meadow = 26화 그림·영상)을 쓴다. 29화 S18 그림 vyTJzhI2rqc는 예비.
- (2026-11-25) 영상 14개 받음(1초 간격 확인) — 모두 합격: S02 coKyuFkUiTI, S03 t8E_JB4-JoM, S04 Tx631e22hbY, S05 fK5uoPsqayM(2~8초 우산이 얼굴을 가리며 빙글 — 편집 때 0~2초·8~10초 위주), S06 6cdHwzG2v20, S07 vv7ZpzrkXr0, S09 YXSfoTFy-Qw, S10 pr2JYNCdsoU, S11 OICuYpNNfp0, S12 uA2gZIeBVtA, S13 T5Z3tqTeTUA, S14 sWtpmhgsOH8, S15 4fHBOlnFvr0, S16 DnSFxBaEuuA. S18은 공통 컷. 영상 15/16, 남음 S17.
- (2026-11-25) S17 wQJTdfE35tY 합격(우산 3개 끝까지 그대로). **영상 16/16 완료** (15개 + S18 공통 컷).
- (2026-12-23) 방송 번호 29화(눈싸움과 맞바꿈). 노래 시간(원본): 후렴 3.3, 1절 16.6, 2절 30.8, 3절 45.0, 4절 59.1, 「나뭇잎 우산」 67.4~69.4 뒤 잔향. 끝 후렴 없음. 앞 1.85초 자르기.
- 입 모양: S03 치키 0~3.2초·7.3초 뒤 입 벌림, S04·S16 바우는 입 다문 채 웃음, S05 0~0.4초·8초 뒤만 얼굴 보임, S15 치키·로로·피오 입 벌림(토롱은 다묾).
- (2026-12-23) 음성 9개 2.07크레딧(제목 카드 포함). '좋아!'는 1화, '안녕!'은 28화 것 재사용. 조립: `python3 scripts/build_ep26_30.py ep28` → `short_intro.py episodes/ep28 --sting --no-hook` → assemble_episode → `opening_v2.json` make_compilation. 가벼운 초안으로 입 모양·대사 확인함. 썸네일 `thumbnail.png`(S07, 자르기 0.47 0.48 0.8).
- (2026-12-23) 「치키 확인 전용」 확인: 꼭 고칠 것 1개 — S02·S06에 비가 오는데 무지개가 있음 → `scripts/remove_rainbow.py`로 지운 s02nr·s06nr로 바꿈(크레딧 0). "물웅덩이" 장면·자막 0.5초쯤 당김. 토롱 "여기 있지!"는 높낮이를 재 보니 끝이 내려가 그대로 둠. **새 화 확인 때 비·눈 장면에 무지개·해가 함께 있는지 꼭 본다.**
- (2026-12-24) 사용자: 노래 끝에 지지직 잡음. Suno 원본 69.4~71.2초(마지막 "우산!" 뒤 울림)에 튀는 소리 약 47번 → `tools/fix_song_tail.py`로 지우고 깨끗한 울림으로 채운 `umbrella_song_fixed.wav`로 바꿈(원본 보관). 최종 `output/ep28_ko_v3_hq_nosubs.mp4`(조립 시간 밀림도 바로잡은 본편). 27~31화 모음집 두 편도 소리만 바꿔 다시 보냄.
