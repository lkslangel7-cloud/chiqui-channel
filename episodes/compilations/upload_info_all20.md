# 20편 전체 모음집 업로드 정보 (치키 타운, 2026-12-11)

- 영상: `output/compilation_all20_hq_nosubs.mp4` + 자막 `output/compilation_all20_hq_nosubs.srt` (화면 자막 없는 판, 2560×1440)
- 만들기: `python3 -I scripts/make_all20_spec.py` → `python3 -I scripts/make_compilation.py episodes/compilations/all20/story_all20.json output/compilation_all20_hq_nosubs.mp4`
- 들어간 편: 1~18화 + 21·22화 (19화 첫눈·20화 크리스마스는 크리스마스 무렵에 올리므로 뺌)
- 길이: 47:36

## 만든 방식 (사용자 요청 반영)

- **0초부터 노래**: 오프닝 주제가·로고 없음. 반응 1위 14화 「치키의 깜짝 생일!」 노래 후렴 "쿵쿵 쾅! 쿵쿵 쾅! … 치키치키 생일!" → "하나, 둘, 셋… 짠!" → "생일 축하해!"(19초)로 바로 시작한다. 케이크·풍선·깃발 생일 파티 장면이라 썸네일 A안과 같은 자리·분위기다. (2026-12-12 사용자: 반응 좋은 편 = 9화 달님·14화 생일)
- **주제별 4묶음**, 묶음 안은 신나는 편 ↔ 차분한 편 번갈아, **마지막은 반응 2위 9화 「달님 어디 있니?」**(잠자리 노래)로 조용히 끝난다. 첫 묶음은 14화 생일부터 시작한다.
- **편과 편 사이**: 각 편의 오프닝·로고 인트로와 끝 화면(엔딩 춤·"안녕! 바이바이!" 인사)을 잘랐다. 편 경계는 소리를 0.3초씩 겹쳐 줄여 툭 끊기지 않는다. 편 시작 4초 동안 왼쪽 위에 편 이름(번호 없이)이 뜬다.
- **주제 바뀜 연결 장면 3개 (10초, 크레딧 0)**: 다섯 친구 장면 + 이야기 배경음악 + 큰 글자. `scripts/make_bridge.py`, 파일 `all20/bridge1~3.mp4`.
  - 1: 「이번엔 몸 튼튼 놀이 하자!」 (4화 엔딩 춤 장면)
  - 2: 「이번엔 다 같이 놀자!」 (1화 다섯 친구 인사 장면)
  - 3: 「이번엔 마음 이야기 하자!」 (5화 무지개 아래 다섯 친구)
  - 처음 고른 1화 점프 장면은 피오가 3·6초에 동그랗게 뭉개져서 바꿨다.

## 제목 (후보 3 + 추천)

손님 동물(옥이·주주·리비·부리·포실이)은 36화부터 나와서 이 20편에는 없다. 그 자리에 친구 이름이나 소재를 넣었다.

1. ⭐ **추천** `아기 공룡과 생활 습관 배우기 | 치키·로로·토롱·피오 | 47분` (36자)
2. `숫자 세고 양치하고 같이 놀아요 | 공룡알·기차·구급차 | 47분` (36자)
3. `아기 공룡과 생활 습관 배우기 | 양치·손 씻기·정리·차례 | 47분` (38자, 지난번 고른 제목에 길이만 맞춤)

추천 이유: 앞 20자에 "생활 습관 배우기"가 들어가고, 썸네일의 네 친구 이름이 그대로 들어가 썸네일과 제목이 맞는다.

## 설명

```
숫자 세기, 양치·목욕·손 씻기, 차례 지키기와 마음 표현을 노래와 이야기로 배워요.
처음부터 끝까지 이어 보거나, 아래 챕터에서 아이가 좋아하는 주제만 골라 보세요.

아기 공룡 치키와 친구들(로로·토롱·피오·바우 할아버지)의 이야기 20편을 주제별로 모았어요.
마지막은 잠자리 노래 「달님 어디 있니?」로 끝나서 자기 전에 틀어 두기 좋아요.

⏱ 챕터
0:00 생일 파티·숫자·색깔
9:47 몸 튼튼 생활 습관 (양치·목욕·손 씻기·골고루 먹기)
24:02 같이 노는 놀이 (기차·숨바꼭질·구조대·빵집)
35:53 마음과 약속, 잘 자요 (차례·다쳤을 때·정리·기분·잠자리)

📚 들어 있는 이야기
치키의 깜짝 생일! 0:19 · 알록달록 풍선 어디 있니? 2:54 · 공룡알 하나 둘 셋 5:14 · 사과야 어디 있니? 7:34
공룡 체조! 9:57 · 칫솔아 어디 있니? 12:22 · 목욕하자 뽀글뽀글! 14:42 · 비누야 어디 있니? 17:07 · 골고루 냠냠! 19:24 · 아~ 해 보세요! 21:36
칙칙폭폭 공룡 기차! 24:12 · 친구야 어디 있니? 26:31 · 삐뽀삐뽀 공룡 구조대! 28:51 · 발자국 누구 거니? 31:16 · 공룡 빵집 놀이! 33:37
내 차례 네 차례! 36:03 · 아야! 괜찮아? 38:20 · 장난감은 제자리! 40:43 · 무지개야 어디 있니? 43:04 · 달님 어디 있니? 45:14

#아기공룡 #유아동요 #생활습관
```

- 챕터는 4개(주제별)만 줄 머리에 시간을 두어 유튜브 챕터로 잡히게 했다. 「들어 있는 이야기」는 줄 머리에 이름을 먼저 써서 챕터로 잡히지 않게 했다(시간을 누르면 그 편으로 간다).
- 최종 영상을 만든 뒤 실제 시간과 한 번 더 맞춘다.

## 태그

```
아기공룡, 공룡 동요, 유아 동요, 생활 습관 동요, 양치 노래, 손 씻기 노래, 목욕 노래, 숫자 세기, 잠자리 동요, 어린이 동요 모음, 치키 타운
```

## 설정

- 시청자층: 아동용 (예, 아동용입니다)
- 언어: 한국어, 자막: `compilation_all20_hq_nosubs.srt` 업로드
- 카테고리: 교육

## 썸네일 아이디어 2개 (둘 다 만들어 둠, 크레딧 0)

- **A안 ⭐** `all20/thumb_A.png`: 14화 생일 파티(촛불 네 개 케이크 + 치키·로로·토롱·피오, 깃발·풍선). 주제 상자 「생일 파티」는 토롱이 아래를 가리지 않게 왼쪽 위 하늘에, 오른쪽 위 치키 얼굴 + 「47분」. 영상이 바로 이 생일 파티 노래로 시작해서 썸네일을 누른 아이가 같은 장면을 본다. (바우 할아버지는 다리 수가 애매하게 보여 화면 밖으로 잘라 냄)
- **B안** `all20/thumb_B.png`: 네 친구가 공룡알을 하나씩 안은 그림(1화). 주제 상자 「숫자·습관·놀이」. 더 알록달록하지만 첫 장면과는 조금 다르다.

## 올린 뒤: 재생목록

- 차례대로: **치키 타운 처음부터 차례대로 보기**
- 주제별 1: **숫자·색깔 배우는 공룡 동요** (1, 2, 7, 14화)
- 주제별 2: **양치·목욕·손 씻기 생활 습관 동요** (3, 6, 11, 12, 13, 16화)
- 주제별 3: **잠자기 전 차분한 공룡 이야기** (5, 9, 10, 17, 18화)

## 올린 뒤: 쇼츠 2개 (이 모음집에서 자름, 기존 화별 쇼츠와 안 겹침)

1. **11:03~11:32 (29초)** 12화 공룡 체조 2절 「목을 쭈욱 쭈욱 길쭉 토롱처럼 … 팔을 팔랑팔랑 슝~ 피오처럼 … 공룡 체조 시작! 하나 둘 셋 넷」
   - 제목: `토롱처럼 쭈욱! 피오처럼 팔랑! 공룡 체조 따라 하기 | 치키 타운 #shorts`
   - 기존 12화 노래 쇼츠는 노래 첫 28초(1절)라 겹치지 않는다.
2. **30:28~30:58 (30초)** 22화 구조대 「누가 연에 닿을까?」 → 토롱 「내가 해 볼게!」 → 바우 할아버지 상식 → 「와아~」
   - 제목: `나무에 걸린 연, 누가 꺼낼까? 목이 긴 친구 출동! | 치키 타운 #shorts`

## (선택) 크레딧을 들여 연결 장면을 새로 만든다면: 대본 + Higgsfield 프롬프트

지금은 크레딧 0 방식(있는 장면 + 글자)으로 넣었다. 목소리와 새 동작을 넣고 싶을 때만 쓴다. **만들기 전에 크레딧 견적을 먼저 확인받는다.** 그림은 웹 GPT Image 무제한, 영상은 Kling 3.0(std, 10초, 소리 끔, 합격 그림을 시작 그림으로).

### 연결 1 「이번엔 몸 튼튼 놀이 하자!」 (10초)

- 대본: 치키 "다음은 뭐 하지?" (2초) → 로로 "크앙! 몸 튼튼 놀이!" (2초) → 다 같이 "좋아!" (1초) → 제자리 콩콩 뛰기 (5초)
- 그림 프롬프트:
  `Wide shot of a sunny flower meadow in the colorful volcano-island dinosaur village. Exactly four baby dinosaurs stand in one row facing the viewer, left to right: Chiqui (orange baby triceratops, yellow-spotted frill), Roro (yellow baby T-rex with orange spots, round head, no frill, no horns), Torong (green baby brachiosaurus with light-green spots, much taller with a long neck, exactly four legs, all four feet on the ground), Pio (small sky-blue pterosaur with wide thin wings, pointed crest and long yellow beak, not a round bird or chick) hovering just above the grass. Torong is much bigger with a long neck; Pio is the smallest. Draw exactly one of each, never duplicated. All four smile with open mouths. Soft 3D toy-like clay style, smooth rounded shapes, soft studio lighting, gentle pastel color palette, very simple and readable for toddlers`
- 영상 프롬프트:
  `ONLY Chiqui, Roro, Torong and Pio are in this scene; no other character, animal or creature appears. Do NOT add any baby, child, twin, copy, parent, or smaller or bigger version of any character. Chiqui and Roro bounce up and down in place twice; Torong sways its long neck left and right and keeps exactly four legs with all four feet on the ground; Pio flaps its wide thin pterosaur wings in place. Everyone stays in place. Camera stays still, no zoom, all four stay fully inside the frame. WIDE SHOT FROM THE FIRST FRAME TO THE LAST. The first frame is the start image; size and position of every character stay the same.`

### 연결 2 「이번엔 다 같이 놀자!」 (10초)

- 대본: 피오 "슝~ 친구들아!" (2초) → 토롱 "같이 놀자!" (2초) → 다 같이 "치키치키 출발!" (3초) → 제자리에서 손(앞발)·날개 흔들기 (3초, 토롱은 목만 살랑)
- 그림 프롬프트: 연결 1과 같은 네 친구, 배경만 `Roro's playground rocks with a small wooden slide on the left` 로 바꾼다. 미끄럼틀은 18화 합격 그림을 참고 그림으로 넣는다.
- 영상 프롬프트: 연결 1과 같은 안전 문장에 동작만 `Chiqui stands on its two hind legs and waves one front paw; Roro waves both short arms; Torong tilts its long neck side to side and does NOT lift any foot; Pio flaps its wings in place.`

### 연결 3 「이번엔 마음 이야기 하자!」 (10초, 차분하게)

- 대본: 바우 할아버지 "이번엔 마음 이야기란다." (3초) → 치키 "마음 이야기?" (2초) → 다 같이 고개 끄덕 (5초)
- 그림 프롬프트: 다섯 친구(바우 할아버지 추가: `Grandpa Bau, purple ankylosaurus with round glasses and white eyebrows, exactly four legs with all four feet on the ground, tail club behind the body`), 노을빛 구름 언덕, 다섯이 나란히 앉음.
- 영상 프롬프트: 안전 문장 + `Everyone nods slowly twice in place. Grandpa Bau does not wave or lift any foot; he nods and gently sways his tail club behind him. Calm and slow.` + 카메라 고정·WIDE SHOT 문장.
