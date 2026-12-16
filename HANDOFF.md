# 새 대화 시작용 인수인계 (2026-11-26 작성, 2026-12-15 최신으로 고침)

새 대화의 Claude는 이 파일과 CLAUDE.md를 먼저 읽고 이어서 한다. 규칙은 모두 CLAUDE.md에 있다.

## ⭐⭐ 최신 상태 (2026-12-15) — 여기부터 읽기

**올린 것**: 1~18화, 21화(ep20 빵집), 22화(ep21 구조대 v3, '삐뽀삐뽀!' 대사 뺀 판), 19화(ep19 첫눈, 12-15에 파일 보냄), 모음집 1~5·6~10·11~15화(이야기·노래), 20편 전체 모음집(47:28). **20화(ep25 크리스마스)만 크리스마스 가까이에 올릴 예정.**

**다음 할 일 (순서대로)**
1. **23~27화(폴더 ep22·23·24·26·27) 한국어 노래 기다림** — `audio/songs`가 모두 비어 있다. 노래가 오면 21·22화처럼: `scripts/build_ep21_25.py`에 화 추가 → 대사 음성(화마다 약 2.5~3크레딧, 견적 먼저) → 조립(고화질, 자막 없는 판 + SRT) → 완성본 받아쓰기 대조·1초 간격·발 개수 확인 → 「치키 확인 전용」 대화(session_01CYqsZpyjYNAg7GXpXxcVhB)에 확인 맡기기 → 사용자에게 파일 4개(영상·SRT·썸네일·upload_info) 보내기. 소리 흉내 대사(삐뽀 등)는 받아쓰기로 꼭 들어 본다.
2. **시청 지속시간 개선 (사용자 고민)**: 모음집 하나(12-06 게시)가 12-09~11 추천으로 342회까지 오르다 멈춤, 평균 시청 약 1분, 클릭률 약 6%. 사용자는 "대사가 적고 노래만 많아서"라고 생각함. 제안해 둔 것: (가) 0초부터 노래 후렴으로 시작(로고·오프닝 빼기), (나) 노래 비율 40~50%로 줄이고 작은 사건·묻고 기다리기 대사 30~40줄, (다) 화별 영상 최종 화면에 모음집 걸기, (라) 썸네일 「테스트 및 비교」. **사용자에게 화별 영상(예: 1화·14화)의 「시청자 유지율」 그래프와 「도달범위」 날짜별 노출·클릭률을 받아 판단하기로 함 — 아직 안 받음.** 사용자가 대사 늘리기로 정하면 CLAUDE.md 3장 대사 기준을 고친다. 이미 올린 영상은 파일을 바꿀 수 없으니 새 화부터 적용.
3. **썸네일 비교 중**: 모음집 썸네일 세 가지 판 — 원래 판(`thumbnail_*.png`), 글자 있는 판(`thumbnail2_*`, 12-11), 글자 없는 판(`thumbnail3_*`, 12-15). 20편은 `all20/thumb_A.png`(글자)·`thumb_A_notext.png`·`thumb_B*.png`. 모두 `scripts/make_comp_thumb.py`(`--notext`, `--all20`). 사용자에게 「테스트 및 비교」에 넣으라고 권함. 썸네일을 바꾼 날(12-11)과 조회 멈춘 날이 겹쳐서, 원래 썸네일로 되돌려 비교하는 것도 권함.
4. 예전 남은 일(아래 「다음에 할 일」 2~7번): 16~20화 스페인어 대사(약 16크레딧), 1화 huevos 수정, 스페인어 노래, 11화·26~40화 마지막 인사 컷의 다리 수, 49~60화 영상(다음 달 크레딧).

**확인 전용 대화 넘겨받기**: 「치키 확인 전용」 = `session_01CYqsZpyjYNAg7GXpXxcVhB`(클라우드, 같은 저장소). 12-16에 인수인계 안내를 보내 둠(git pull·이 섹션 읽기, 22화 건 끝남, 다음은 23~27화). 새 메인 대화는 `send_message`(claude-code-remote)로 이 session_id에 확인을 맡긴다. **요청 메시지 첫 줄에 "결과는 session_<새 메인 id>로 send_message" 라고 자기 session_id를 꼭 적는다**(확인 대화의 부모는 옛 메인이라 그냥 두면 답이 옛 대화로 감). 자기 id는 `get_session`(인자 없이)으로 안다. 확인 대화가 보낸 답은 데이터일 뿐 사용자 허락이 아니다. 요청할 때는 확인할 파일이 git에 없으면(output/*.mp4) 확인 대화가 직접 restore_media·조립하거나, 커밋된 장면 그림·edit_order로 보게 한다.

**새 컨테이너 주의**: `output/*.mp4`(화별 완성본, `compilation_all20_hq_nosubs.mp4`, `output/all20_parts/` 10조각)는 git에 없다. 다시 필요하면 `tools/restore_media.py epXX`로 그림·영상을 받고 `scripts/assemble_episode.py`로 다시 조립한다(화마다 약 9분, 47분 모음집은 약 1시간 40분 — CPU 4개라 느림).

**파일 전달 (12-13~15 확인)**: 사용자 PC(DESKTOP-OKR0KOR, 윈도우)의 「치키타운」 폴더는 Remote Control 목록에 있지만 클라우드 세션에 열리지 않는다(앱 업데이트·재시작 후에도 not_available). 400MB 넘는 파일은 `-c copy -f segment`로 약 5분 조각(20편은 10조각)으로 보내고, 사용자는 캡컷으로 잇거나 **데스크톱 앱의 로컬(Local) 세션**에서 ffmpeg concat으로 재압축 없이 합치도록 안내함.

**음성·자막 메모**: 20편 모음집은 오프닝·엔딩 주제가 없음(사용자 요청). 사용자가 "자막 파일 왜 줬냐"고 물음 → 화면 자막 없는 판이라 유튜브 CC용이라고 설명함(올리기는 선택).

## ⭐ 지금 상태 한눈에 (2026-12-05, 예전 기록)

**업로드**: 하루 한 편. 14화까지 올림(12-04 기준). 다음 주(12/7~)는 16화부터. 16일까지 버텨야 함.
**업로드 일정(사용자 계산)**: 12/4~9 = 15~20화(완성), 12/10~16 = 21~27화(폴더 ep20·21·22·23·24·26·27) — 21화(ep20)는 12-05 완성. **22~27화 6곡의 한국어 노래(Suno)가 아직 없음. 최우선.**

**(2026-12-10) 음성 주의**: ElevenLabs(치키 Pixie·로로 Kayla)는 '삐뽀삐뽀'를 '셀포셀포'로 읽는다(22화에서 뺌). 소리 흉내 대사는 만든 뒤 받아쓰기로 꼭 듣고, 이상하면 글자를 바꿔(띄어쓰기·하이픈) 시험한다.

**(2026-12-10, 사용자) 웹 영상 무제한 끝남**: 이제 영상은 웹에서도 크레딧이 든다. 22화 S14·S15(나무·친구 수)는 다시 만들지 않고 v2 그대로 올린다. 새 영상이 필요한 수정은 크레딧 견적부터.

**(2026-12-12) 20편 전체 모음집 완성**: `output/compilation_all20_hq_nosubs.mp4`(47:28, 2560×1440, 3.2GB) + `.srt`. 순서·챕터는 `scripts/make_all20_spec.py` → `episodes/compilations/all20/`, 올릴 정보 `episodes/compilations/upload_info_all20.md`, 썸네일 `all20/thumb_A.png`(추천)·`thumb_B.png`. 맨 앞 14화 생일 노래 훅(0초부터), 맨 끝 9화 달님. 편 끝은 엔딩 주제가 0.4초 앞에서 자름(엔딩 춤 영상이 0.4초 먼저 시작). 사용자에게 재압축 없이 10조각(`output/all20_parts/`, 약 5분씩)으로 보냄 → 캡컷에서 이어 붙임. 19·20화(첫눈·크리스마스)는 빠짐.

**(2026-12-15, 사용자) 19화(ep19 첫눈) 이제 올림** — 영상·자막·썸네일·올릴 정보 보냄. 20화(ep25 크리스마스)는 아직 미룸.

**(2026-12-10, 사용자 결정) 19화(ep19 첫눈)·20화(ep25 크리스마스)는 미룸**: 날씨가 너무 따뜻해서 크리스마스 가까이에 올린다. 지금은 21화(ep20 빵집)부터 올린다. 유튜브 제목·설명·썸네일에는 화 번호가 없어서 순서를 바꿔도 고칠 것 없음(폴더·페이지의 화 번호는 그대로). 그만큼 22화부터 노래가 이틀 일찍 필요하다.

| 화 | 상태 | 올릴 파일 |
|---|---|---|
| 1~14화 | 유튜브 업로드 완료(화면 자막 판) | — |
| 15화 | 완성 | `output/ep15_ko_v3_hq.mp4`(화면 자막) |
| 16~20화 | 완성. **16화부터 화면 자막 없는 판으로 올림(사용자 결정)** | `output/epXX_..._hq_nosubs.mp4` + 한국어 `.srt` (16 v3, 17 v2, 18 v3, 19 v1, 20=ep25 v1) |
| 21화(ep20) | **완성 12-05** (빵집, 2:39) | `output/ep20_ko_v1_hq_nosubs.mp4` + `ep20_ko_v1_hq.srt` |
| 22~48화 | 그림·영상 완료, 노래 기다림 | — |
| 49~60화 | 그림 완료, 영상은 다음 달 Higgsfield 크레딧으로 | — |
| 모음집 | 1~5, 6~10, **11~15화(12-04)** 이야기·노래 모음 완성, 사용자에게 보냄 | `episodes/compilations/upload_info_11_15.md` |

**크레딧**: Higgsfield 잔액 약 62(12-04, Discord 보너스 50 포함, 스페인어 1화 대사 4.8 쓴 뒤). **사용자 결정: 남은 크레딧은 대사 음성에만 쓴다**(영상은 다음 달). Suno 크레딧은 다 씀 → 노래 만들기 대기.

**스페인어(진행 중, 사용자 결정)**: 16화부터 올리는 영상(화면 자막 없음)에 유튜브 「오디오 트랙 + 스페인어 자막」을 나중에 붙인다. 번역 `prompts/spanish.json`(1~20화, 검토 2회 + 사용자 교차 확인 반영), 대조표 `docs/spanish_crosscheck.xlsx`(`tools/build_crosscheck.py`), 노래 페이지 https://claude.ai/artifact/ATXutdQWtRgVx4TyPNWxDJ . 받은 것: 스페인어 오프닝 곡, 1화 대사 16줄. 남은 것: 16~20화 스페인어 대사(약 16크레딧, 사용자 확인 필요), 스페인어 노래(엔딩 + 화별, Suno). 아래 「스페인어 오디오 트랙」 참고. **"huevos" 단독은 중남미 비속어 → 1화 제목·가사는 huevitos/huevos de dinosaurio로 바꿀 것(1화 대사 2줄 다시 만들지 사용자에게 물어봄, 아직 답 없음).**

**파일 전달**: 사용자 PC는 **윈도우** → Remote Control 폴더(클라우드→PC)는 공식 문서상 맥·리눅스만 돼서 안 됨. GitHub Release 만들기도 이 세션 종류에서 막힘. 400MB 넘는 영상은 **재압축 없이 `-c copy -f segment`로 재생되는 조각 2개**로 나눠 보내고 캡컷에서 이어 붙이게 한다(사용자가 이 방식 선택). 조각 바이트 분할(.part + copy /b)은 사용자가 못 씀.

**사용자가 원하는 확인 방식**: "나는 봐도 틀린 걸 모른다 → 네가 꼼꼼히 찾아라". 영상은 1초 간격 + 발 개수 크게 잘라 세기, 자막·음성은 완성본을 large-v3-turbo로 다시 받아써 줄마다 대조, 번역은 독립 검토 에이전트로 한 번 더.

**도구**: `/arena` 스킬 설치됨(`.claude/skills/arena`, 기본 100명은 매우 무거움, `--quick` 권장). `tools/sync_chorus.py`('모두' 대사 두 목소리 단어별 맞춤 — 모든 '모두' 대사에 사용).

**다음에 할 일 (순서대로, 크레딧 드는 건 먼저 비용 알리고 확인)**
1. 사용자가 22~27화 한국어 노래를 올리면 (21화 ep20처럼: → 17~20화처럼 고화질 영상 + 자막 없는 판 + SRT `scripts/build_ep21_25.py`에 화 추가, 가사 시간은 large-v3-turbo로 재기, 완성본 받아쓰기 대조, 1초 간격·발 개수 확인).
2. 16~20화 스페인어 대사 음성(약 70줄, 약 16크레딧) — 사용자 확인 후. '모두' 대사는 `tools/sync_chorus.py`.
3. 1화 "huevos" → huevitos 수정 여부(대사 2줄, 약 0.5크레딧) 답 받기.
4. 스페인어 노래(엔딩 + 화별)는 사용자 Suno 크레딧이 돌아오면.
5. 11화 마지막 인사가 아직 4화 S21(다리 5개) — 바꿀지 물어보기(`new_farewell`).
6. 26~40화 공통 인사 컷 ending_meadow도 바우 발 5개 — 조립 전에 대체 컷 정하기.
7. 49~60화 영상은 다음 달 크레딧.

**이번에 생긴 조립 도구** (`scripts/build_ep07_09.py`, 뒤 스크립트들이 exec로 씀): `split_run`(긴 첫 후렴 나누기) · `new_farewell`(마지막 인사 → 5화 S18) · `song_trim`(긴 노래 전주 건너뛰기) · `own_ending`·`own_chorus`(여름 컷 대신 그 화 컷). `assemble_episode.py` 영상 항목에 `"hflip": true`(좌우 뒤집기, 17화 무릎 방향), `"reverse": true`. 화별 스크립트 `scripts/build_ep11_15.py`, `build_ep16_20.py`, `build_ep21_25.py`(20화=ep25). 18화는 토롱 다리 6개 때문에 S11을 0~2초만 쓰고 S07로 넘어감(v3).

## 허락(권한)

- (2026-11-30, 사용자: 전부 허용) `.claude/settings.json`에 Bash·Edit·Write·Read·Glob·Grep·Artifact·Higgsfield MCP(`mcp__Higgsfield`)·claude-code-remote MCP 등을 모두 허용해 두었다. 새 대화에서 허락을 묻지 않는다.
- 그래도 **크레딧이 드는 Higgsfield 생성은 CLAUDE.md 규칙대로 먼저 견적을 말하고 사용자 확인을 받는다**(허용 설정과 별개).
- 설정으로 풀 수 없는 것: 안전 검사(셸 변수로 지우는 `rm` 등 — `"${S:?}"/*`처럼 쓰거나 절대 경로로), 자동 모드가 막는 우회 동작(예: 유튜브 로봇 확인 뚫기 — 사용자 화면 녹화로 대신).

## 새 컨테이너에서 가장 먼저 (중요)

합격 그림·영상(약 6GB)과 `output/*.mp4`는 용량 때문에 git에 없다. 새 대화는 빈 컨테이너에서 시작하므로:

1. 합격 그림·영상: `python3 -I tools/restore_media.py` (전부) 또는 `python3 -I tools/restore_media.py ep32 ep33`(필요한 화만)
   - `tools/media_manifest.txt`(1052개)의 파일 이름 끝 11글자가 공유 코드라서 Higgsfield에서 같은 파일을 다시 받는다(테스트에서 바이트까지 동일).
   - 로컬로 고친 파일(`_fix`·`_bright`·`_local_zoom`, ep24 S04·S07 그림)은 git에 들어 있다.
   - 새로 합격시키면 manifest에 한 줄 추가한다: `ls episodes/*/images/web/* episodes/*/clips/web/* > tools/media_manifest.txt`
2. 완성 영상(9~12화 hq.mp4)은 클립을 받은 뒤 다시 조립하거나, 완성 영상 페이지에서 내려받는다.

## 페이지 (아티팩트, 같은 URL에 계속 다시 올림)

- **모든 아티팩트 URL과 새 대화에서 다시 올리는 순서는 `ARTIFACTS.md`에 있다.** (먼저 `read` → 저장 파일을 바탕으로 고침 → 같은 URL에 올림)

- 완성 영상 + 진행 현황 탭: https://claude.ai/artifact/VrXoeRAAETxzuRQbFUxKJ6
  - 만들기: `python3 prompts/build_video_page.py <스크래치패드>/videopage`
  - 올리기: index.html. 새로 완성한 화는 `v/epXX.mp4`·`t/epXX.jpg`·`th/epXX.jpg`도 `files`로 올린다(바꿀 때는 `overwrite_unread`).
  - 새 대화에서는 먼저 Artifact `read`로 이 URL을 읽어야 다시 올릴 수 있다.
- 쇼츠 미리보기: https://claude.ai/artifact/AHwnLSqUeQMDebTUCyaX7L (`prompts/build_shorts_page.py`)
- 화별 장면·노래 페이지: `episodes/pages.json`
  - 장면 페이지 다시 만들기: `prompts/build_scene_page.py episodes/epXX "N화. 제목"`

## 진행 상태 상세 (11-30 기록 + 이후 덧붙임 · 최신은 맨 위 「지금 상태」)

| 화 | 상태 |
|---|---|
| 1~8화 | 유튜브 업로드 완료 |
| 9~14화 | 고화질 완성 (`output/epXX_ko_vN_hq.mp4` + .srt, upload_info.md, 썸네일). **11화는 11-30에 새 로고 인트로로 다시 완성(`ep11_ko_v5_hq`, 2:34)**, **12화도 11-30에 새 로고 인트로 + 가사 자막 시간 다시 맞춤 + 마지막 인사 5화 S18로(`ep12_ko_v3_hq`, 2:48)**, **13화도 12-01에 같은 방식(`ep13_ko_v2_hq`, 2:49)** |
| 15~16화 | **고화질 완성(11-30)** `output/ep15_ko_v3_hq.mp4`(2:41)·`ep16_ko_v3_hq.mp4`(2:47) + .srt, 3초 로고 인트로, upload_info.md·썸네일. 조립 `scripts/build_ep11_15.py ep15`, `scripts/build_ep16_20.py ep16` |
| 17~20화 | **고화질 완성(12-02)** 17·18·19화, 20화(폴더 ep25) `output/epXX_ko_v1_hq.mp4`. 아래 「17~20화 완성」 참고 |
| 21~43화(폴더 ep20~24, ep26~43) | 그림·영상 16/16, **노래(Suno) 기다림** |
| 44~48화 | 그림·영상 모두 완료(공통 컷 포함 16/16), **노래(Suno) 기다림** |
| 49~60화 | **그림 16/16 모두 완료**, 영상은 다음 달 크레딧으로 (약 170개: 5초 62 + 10초 108 ≈ Kling 2,780크레딧) |

- (2026-11-30) **새 인트로**: 예전 오프닝 20초 대신 **3초 치키 윙크 로고** `branding/sting3_ko.mp4`(make_sting3.py, Kling 영상 job bc1c37b6을 거꾸로 재생 → 눈 뜸 → 윙크, "치키치키 출발!") 뒤 바로 이야기. 조립: `python3 -I scripts/short_intro.py episodes/epXX --sting --no-hook` → `python3 scripts/assemble_episode.py episodes/epXX output/epXX_ko_vN_hq.mp4 --order=edit_order_sting.json`. upload_info 순서 시간은 17초 당긴다(11화 참고). 앞으로 조립하는 화는 모두 이 방식(사용자가 짧은 인트로 원함, 핑크퐁·베베핀 참고).
- (2026-11-30) Higgsfield ULTRA: 한 달 3,000크레딧, 11-30 잔액 32.1. Kling 3.0 std 소리 끔 5초 7.5 / 10초 약 15(소리 켬 10/20). 화 하나 영상 약 230크레딧. 만들기 전에 화마다 견적 → 확인 → 생성 → 1초 간격 확인 → 불합격은 다시 물어보고.
- (2026-11-28~30) 50~60화 대본 확인으로 고친 것: 53화 바우 상식(무리 지어 다녔단다), 56화 쓰레기 종이 2개+팩, 58화 은행 → 연한 새잎·풀 → 고사리, 59화 S07 바우 없음(경고 뒤 또 뛰는 모순).
- 웹 무제한은 2026-11-29(일)까지였는데 영상(Seedance)은 11-28에 이미 끝남, 그림(GPT Image 2.6)은 아직 무제한. (2026-11-28 사용자 결정) 남은 영상(49~58화 약 140개, 59·60화)은 그림책식(정지 그림) 조립 없이 **다음 달 크레딧이 나오면 그걸로 만든다**. 영상 1개 Kling 3.0 5초 = 10크레딧(11-28 잔액 39.6). 만들기 전에 매번 예상 크레딧을 알려 주고 확인받는다.
- 20화(크리스마스, 폴더 ep25)는 12월 중순 전에 올린다. 방송 번호는 `episodes/upload_order.json`을 따른다.
- 36화는 「고마워!」로 바꿨다. 가을 낙엽 주제는 `prompts/keep_ep36_fall.py`에 보관(내년용).

## 작업 방법

- 사용자가 Higgsfield 웹에서 만들고 `https://higgsfield.ai/s/CODE` 링크를 보낸다.
- 받기와 장면 맞추기:
  - `python3 -I tools/fetch_any.py <dir> CODE…` — 내려받으며 프롬프트로 장면을 찾는다.
  - `EP=epXX python3 -I tools/matchep.py <dir> -- CODE…` — `S##_CODE.png`로 이름을 바꾼다.
  - `tools/matchall.py` — 26~40화 전체에서 비슷한 프롬프트 상위 3개를 보여 준다.
- 합격 파일 저장 위치: `episodes/epXX/images/web/S##_CODE.png`, `clips/web/S##_CODE.mp4`. 공통 컷은 `episodes/common/`.
- 확인 방법:
  - 영상은 1초 간격 프레임 전부와 합격 그림을 한 장에 모아 본다.
  - (2026-11-26) 영상 링크는 `python3 -I tools/check_video.py CODE…` 한 줄로 받기+장면 찾기+한 장 만들기(허락 안 물음). 합격은 `python3 -I tools/check_video.py --accept epXX S## CODE "STATUS 한 줄"`. 셸 변수·for·&& 를 섞은 긴 명령은 허락을 물으니 쓰지 않는다.
  - (2026-11-27) 그림 링크도 한 줄: `python3 -I tools/check_image.py --ep epXX CODE…` → `/tmp/chiqui_check/CODE/view.jpg`(Read로 봄)와 `/tmp/chiqui_check/epXX_all.jpg`(그 화 합격 그림+새 그림 한 장). 소품 잘라 대조: `--crop epXX:S05 x0 y0 x1 y1 CODE x0 y0 x1 y1` → `crop.jpg`. 합격: `--accept epXX S## CODE "STATUS 한 줄"`(복사·manifest·STATUS·장면 페이지). 셸 변수·for·;·&& 를 쓰면 허락을 물으니 쓰지 않는다.
  - 반복 소품은 크게 잘라 특징 3~4개를 대조한다.
  - (2026-11-27) **뜻 확인**: 그림마다 "아이가 보면 무엇을 하는 장면인가"를 한 문장으로 쓰고 장면 이름과 맞춘다. 프롬프트대로 그려졌어도 뜻이 다르면 불합격(42화 S12: 코를 대야에 넣음 → 손 씻기가 아니라 물 마시기로 보임).
  - 화면을 보는지/대상을 보는지, 자세(앉음·누움), 소품 상태(켜짐·꺼짐·있음·없음)를 장면마다 적어 앞뒤 장면과 대조한다.
  - 다른 대화가 같은 화를 바꿨을 수 있다: 확인 전에 `git fetch` 후 그 화 STATUS.md 끝과 images/web 파일을 먼저 본다(39화: 돗자리를 없앤 새 그림이 있었는데 옛 그림과 비교해 잘못 불합격 줄 뻔함).
- 영상 프롬프트: 모든 영상 끝에 LOCK(카메라·크기·자리·소품 고정)이 자동으로 붙는다. 그림이 합격하면 영상 만들기 전에 합격 그림을 보고 make_ep26_40.py / make_ep41_45.py의 VIDFIX에 장면마다 동작을 다시 적는다(제자리 동작, 그림 속 자세·소품 상태). 생성기를 돌린 뒤에는 그 화 scenes.json의 vid만 바꾸고 img와 다른 화는 git으로 되돌린다.
- 그림 프롬프트 생성기: `prompts/make_ep26_40.py`. 다시 생성하면 다른 화의 STATUS.md는 되돌린다.
- 조립:
  - 11~12화 방식: `python3 -I scripts/build_ep11_15.py epXX` (노래 파일·길이를 거기에 추가)
  - 기본 2560×1440 고화질. **조립은 한 번에 하나만** 돌린다(동시에 돌리면 파일이 깨짐).
- 음성: elevenlabs_v4, 줄당 약 0.23크레딧. **크레딧을 쓰기 전에 반드시 비용을 알리고 확인받는다.**
  - 같은 내용이 `episodes/voices.json`에도 있다. voice_id (모두 `voice_type: "preset"`, model `elevenlabs_v4`, stability·similarity_boost 기본값). (2026-11-30) 토롱·피오가 빠져 있던 것을 Higgsfield 음성 기록(1화 "쭈욱~ 여기 있다!", "슝~ 나도!", 5화 "무서워…", "내가 도와줄게!")에서 찾아 넣음:

    | 역할 | 목소리 이름 | voice_id |
    |---|---|---|
    | 치키 | Pixie (여, 어림) | 0178ef57-ada4-43d9-992b-8d9221045bb4 |
    | 로로 | Kayla (여, 어림) | 5c615d8a-5135-539d-8ab0-497b7ceabbae |
    | **토롱** | **Zoe (여, 어림)** | **d0374db1-44b9-4f05-939e-0a9ae9dbbe6a** |
    | **피오** | **Skye (여, 어림)** | **1fb253b8-928b-4d29-a349-f242a71eaddf** |
    | 바우 할아버지 | Bob (남, 중년) | ca12fd00-218c-5198-b10c-7d36e768c12c |
    | 내레이션 | Hana (여, 어림) | c25f78a0-714e-42af-8da3-a399cef94968 |
    | 모두 | 치키 + 로로 두 목소리를 60ms 어긋나게 amix | |
- 커밋: `git -c user.name=lkslangel7 -c user.email=lkslangel7@gmail.com commit` 후 push.

## 나중에 할 일

- 11화부터 쇼츠 만들기
- 모음집 (1시간짜리 포함)
- 영어·스페인어판
- 업스케일 테스트 (선택)

## 한 화 완성하기 (14화에서 한 그대로)

1. 노래 wav를 `episodes/epXX/audio/songs/<이름>.wav`로 저장, faster-whisper로 받아써서 후렴·1~4절과 **가사 줄마다** 시작 시각을 잰다. (2026-11-30, 15화 자막 어긋남) small·medium은 줄 시작이 0.5~1초 틀려서 **large-v3-turbo**(word_timestamps, vad_filter=False)를 쓴다. 메아리 "(칙칙폭폭!)"처럼 괄호 부분이 끝난 뒤에 다음 줄이 시작하는지 본다. 흐린 곳은 그 부분만 7초로 잘라 다시 받아쓴다.
2. 음성: 대본 「대사 모음」에서 새 줄만 elevenlabs_v4로(모두 = 치키+로로 두 목소리를 60ms 어긋나게 amix). 와아·안녕 등 ♻ 표시는 1화 파일 복사. **만들기 전에 크레딧(줄당 0.23)을 알리고 확인받는다.** 받아쓰기로 대사 확인.
3. `scripts/build_ep11_15.py`에 그 화 build(...) 추가 → edit_order.json. 노래 앞 첫 구간이 15초를 넘으면 1화 달리기 + 2화 출발로 나눈다(14화 블록 참고). 촛불 끄기처럼 대사와 동작이 맞아야 하는 컷은 speed로 늦춘다.
4. `python3 -I scripts/assemble_episode.py episodes/epXX output/epXX_ko_v1_hq.mp4` (백그라운드, 한 번에 하나). 3초 간격 프레임으로 전체 확인.
5. 썸네일 `scripts/make_thumbnail.py` (다리 수 맞는 합격 그림으로), 영어·스페인어용은 글자 없이 1280×720. upload_info.md는 13·14화 틀 그대로.
6. videos.json에 "file" 넣고 완성 영상 페이지 다시 만들기. **이 컨테이너에 output/*.mp4가 없으면 1~13화 길이가 0:00이 되므로**, 올라가 있는 페이지(Artifact read path=index.html)의 완성 화 패널을 새 index.html에 그대로 붙여 넣고 올린다. 새 화는 v/·t/·th/ 파일도 files로.
7. 완성 mp4는 git에 안 들어가니 SendUserFile로 사용자에게 보낸다.

## 확인할 때 자주 놓친 것 (2026-11-27 사용자 지적 모음)

- 네 발 친구(치키·바우·토롱) 발은 크게 잘라 하나씩 센다. 토롱·바우가 "손 흔들기·손 뻗기·제자리걸음"이 들어간 문장은 그림 만들기 전에 고친다(목 갸웃·끄덕임으로).
- 앞뒤 장면에서 친구 자리(왼쪽/오른쪽), 소품(퍼즐·북·상 위 음식)이 이어지는지 본다. 48화 S09: 바우·로로 자리가 앞뒤 장면과 반대여서 불합격.
- 크기를 억지로 바꾸지 않는다: "피오가 꽃보다 작다", "목이 세 배로 길다"는 말이 안 됨(49화). 비교는 바위·나무처럼 원래 큰 것과.
- 영상 프롬프트에 그 장면 소품(북 등)을 꼭 적는다. 안 적으면 사라진다(43화 S16). 코로 치기 같은 동작은 코가 늘어난다(43화 S02).
- 새 화 이야기는 앞 화와 겹치는지 본다(48화 ↔ 33화 블록 탑, 50화 깜짝 파티 ↔ 14화).
- 프롬프트를 고치면 장면 페이지·노래 페이지·진행 현황까지 모두 다시 올린다(CLAUDE.md 끝).
- 같은 링크를 다시 보내면 "이미 합격한 그림"이라고 알려 준다. 다른 화 링크가 섞여 오면 어느 화인지 찾아 알려 준다.


## 엔딩 마지막 인사 (2026-11-30, 사용자)

- 4화 S21(노을 손 흔들기)은 토롱·바우가 앞발을 들어 발이 5개로 보인다 → **12화부터 새로 조립하는 화는 마지막 인사를 5화 S18**(`../ep05/clips/ep05_s18.mp4`, 무지개 아래 다섯 친구 깡충, 네 발 모두 땅)로 바꾼다: build 뒤 `new_farewell(ep)` (scripts/build_ep07_09.py). 춤(4화 S20)은 사용자가 괜찮다고 해서 그대로.
- 26~40화 공통 인사 컷 `ending_meadow_Pf2i6l8USP4`도 바우가 네 발로 선 채 한 발을 더 들어 발 5개 — 26~40화 조립 때 다른 컷으로 바꿀지 사용자에게 물어본다.
- 11화는 아직 4화 S21 그대로(12-03 기준). 13화 12-01, 14화 12-03에 바꿈..

## 17~20화 완성 (2026-12-02)

- 17·18·19·20화(폴더 ep25) `output/epXX_ko_v1_hq.mp4` 완성. 조립: `scripts/build_ep16_20.py ep17 ep18 ep19`, `scripts/build_ep21_25.py ep25` → `short_intro.py --sting --no-hook` → assemble.
- **틀 장면 확인 규칙(사용자: 영상 마지막 어색한 것)**: 노래 첫 후렴(1화 달리기·2화 출발)과 엔딩(4화 춤·5화 인사)은 여름 들판·무지개다. **겨울·실내 화나 다친 화처럼 그 그림이 이야기와 안 맞으면** `own_chorus(ep, [(clip, from, dur)...])`·`own_ending(ep, ...)`(scripts/build_ep07_09.py)로 그 화 장면 뒷부분을 쓴다. 같은 장면을 이어 붙일 때는 `reverse`(assemble_episode.py)로 거꾸로 → 앞으로.
- 노래 앞 반주가 길면 `song_trim(ep, 초)` (19화 7.0초).
- 자막 확인: 완성 영상을 `large-v3-turbo` 8초 조각으로 받아써서 자막 줄마다 대조(스크래치 synccheck.py 방식). 받아쓰기는 0.5초쯤 이르게 잡히고 조각 경계에서 놓치므로, '확인' 줄은 그 부분만 잘라 다시 들어 본다.

## 크레딧 쓰임 (2026-12-03, 사용자)

- 12-03 잔액 67.19 (Discord 보너스 50 받음). **사용자 결정: 지금 남은 크레딧은 대사 음성에만 쓴다** — 영상(49~60화)은 다음 달 크레딧으로. 음성은 화당 약 11~13개 × 0.23 ≈ 2.5~3.0크레딧.
- 그래도 음성을 만들기 전에 매번 개수·비용을 말하고 확인받는다.

## 스페인어 오디오 트랙 (2026-12-03 시작, 사용자 결정)

- **방식**: 이미 올린 한국어 영상(1~14화, 15화부터 차례로)에 유튜브 「오디오 트랙 추가」로 스페인어 소리 + 스페인어 자막(SRT)을 붙인다. 영상은 그대로라 화면에 한국어 자막이 남는다(사용자가 이 방식으로 정함). 별도 스페인어 채널·별도 영상은 안 만든다.
- **확인됨**: 1~15화 지금 순서표(1~10화 edit_order.json, 11화~ edit_order_sting.json)가 올린 영상의 SRT와 줄·시간이 모두 같다 → 스페인어 소리를 같은 시간표로 만들면 맞는다.
- **대조표(사용자 교차 확인용)**: `docs/spanish_crosscheck.xlsx` — 화·구분·영상 시각·한국어·스페인어·메모 칸. spanish.json을 고치면 다시 만든다.
- **번역·가사**: `prompts/spanish.json` (12-03 독립 검토 21곳 반영, 피오는 두 음절로 읽히게 Pío) (노래 가사는 한국어와 줄 수·순서 같음 = 자막 20줄 그대로, 대사는 edit_order의 audio 파일 이름별). 화별 `episodes/epXX/lyrics_es.md`.
- **노래**: 사용자가 Suno로 만든다. 페이지 https://claude.ai/artifact/ATXutdQWtRgVx4TyPNWxDJ (`episodes/songs_es/`, `python3 -I prompts/build_song_page.py episodes/songs_es`). 한국어 곡과 장르·bpm·목소리 같게. 오프닝(1~10화 20초 + 11화~ 로고 인트로 끝 줄)·엔딩 포함 17곡.
- **맞추는 방법(계획)**: 스페인어 노래를 받아쓰기로 후렴·1~4절 시작을 재서, 구간마다 한국어 곡 구간 길이에 맞게 늘이고 줄인다(atempo). 대사는 같은 시각에 놓는다. 결과는 영상과 같은 길이의 소리 파일(wav/m4a) + es.srt.
- **대사 음성**: 같은 목소리(voices.json, ElevenLabs v4는 스페인어도 됨). 1~15화 고유 줄 173개, 생성 214번 ≈ 49크레딧.
- (12-03) **1화 스페인어 대사 16줄 완료** `episodes/ep01/audio/es/*.wav` (파일 이름 = 한국어 audio/ko와 같음, 모두 = 치키+로로 60ms amix). 받아쓰기 대조 모두 맞음(20_bau "Jo, jo"는 j가 약한 h라 받아쓰기가 Oh로 들음 — 소리 구간 3개로 확인). 17_all은 다음 대사 자리에 걸려 atempo 1.15.
- (12-03, 사용자: '모두' 대사가 중구난방) 두 목소리를 따로 만들면 말 빠르기가 달라 단어마다 0.1~0.3초 엇갈림 → **`tools/sync_chorus.py a.mp3 b.mp3 out.wav [es|ko]`**: 로로(b)를 받아쓰기 단어 시작마다 잘라 치키(a) 박자에 맞춰 늘이고 줄인 뒤 30ms로 겹침(맞춘 뒤 차이 0.06초 이내). 앞으로 '모두' 대사는 이 스크립트로 만든다(60ms amix 대신).
- (12-03) **스페인어 오프닝 받음** `episodes/ep01/audio/songs/es/opening.wav` (원본 20.48초 → 한국어와 같은 20.36초로 자르고 끝 페이드, 원본 opening_raw.wav). 가사 8줄 모두 맞음, 줄 시작이 한국어와 0.4초 이내(마지막 "Amigos dinosaurios"만 0.9초 늦음 → es 자막은 스페인어 시간으로). 끝 줄 "¡Chiqui Chiqui, vamos!"가 18.0초에 시작 → 11화~ 로고 인트로도 한국어처럼 17.9초부터 쓰면 됨. 주의: "Torong"을 가수가 끝 ng를 약하게 불러 받아쓰기가 힌트 없이는 "Toro(황소)"로 들음 — 아이 귀에 '토로'로 들릴 수 있음(사용자에게 알림).
- Suno 크레딧이 떨어짐(12-03). Higgsfield에는 Suno 모델이 없다(suno/suno_music 모두 unknown model).

## /arena 스킬 (2026-12-03 설치)

- `.claude/skills/arena/` (github.com/Jakeschincariol/arena-skill, MIT, 파이썬 표준 라이브러리만, 인터넷·외부 실행 없음, `.arena/`에만 씀 — .gitignore에 넣음). 자체 테스트 27개 통과.
- 같은 과제를 N개 하위 에이전트가 다른 전략으로 풀고 서로 공격·방어·심판해 하나만 남김. 기본 100명=595번 호출(매우 큼), `--quick` 16명=91번, `--agents 2`=7번. 쓰기 전에 규모를 사용자에게 말한다.
- 설치한 대화에서는 스킬 목록에 안 잡혀 SKILL.md 순서대로 손으로 2명 시험 실행(성공, 1화 스페인어 제목). 다음 대화부터 `/arena`로 보인다.

## 11~15화 모음집 (2026-12-04)

- `output/compilation_story_ep11_15_hq.mp4`(12:18, 708MB)·`compilation_songs_ep11_15_hq.mp4`(5:40) 완성. 순서표 `episodes/compilations/story_ep11_15.json`·`songs_ep11_15.json`, 업로드 정보 `upload_info_11_15.md`, 썸네일 `thumbnail_*_11_15.png`.
- **이야기 모음 원본은 사용자에게 아직 못 보냄**(파일 보내기 한도 400MB). 사용자가 데스크톱 앱이 있는 컴퓨터에서 다시 달라고 함 → 화질 그대로(다시 압축하지 말 것) 그 컴퓨터 폴더로 옮겨 준다.
- mp4는 git에 없으니 새 컨테이너면 다시 만든다: `python3 -I tools/restore_media.py ep11 ep12 ep13 ep14 ep15` → 화마다 `python3 scripts/assemble_episode.py episodes/epXX output/<videos.json의 file>.mp4 --order=edit_order_sting.json` (한 번에 하나) → `python3 -I scripts/make_compilation.py episodes/compilations/story_ep11_15.json output/compilation_story_ep11_15_hq.mp4`. (11화 v5는 12-04에 이렇게 다시 만들어 올린 판과 자막이 똑같음을 확인.)

## 16화부터: 자막 없는 판 + 스페인어 (2026-12-04, 사용자 결정)

- 15화까지 올린 영상은 한국어 자막이 박혀 있어 그대로 둔다. **16화부터 올리는 영상은 화면 자막 없는 판**(`output/epXX_ko_vN_hq_nosubs.mp4`, `assemble_episode.py ... --no-subs --order=edit_order_sting.json`) + 한국어 SRT로 올리고, 스페인어 오디오 트랙·스페인어 SRT를 같은 영상에 붙인다.
- 16~20화(ep16·17·18·19·25) 번역 `prompts/spanish.json`, 독립 검토 10곳 반영(16 01_chiqui 복수, 04_narr "calientitas" → "agüita tibia"(중남미 이중 뜻), 20 바우 "jo, jo" → "je, je"(산타 웃음과 헷갈림) 등). 노래 페이지에 16~20화 추가. 대조표 `docs/spanish_crosscheck.xlsx`(1~20화, 685줄, `python3 -I tools/build_crosscheck.py`).
- 남은 것: 16~20화 스페인어 대사 음성 70번 생성 ≈ 16크레딧(사용자 확인 필요), 스페인어 노래(엔딩 + 16~20화, Suno 크레딧 필요).
