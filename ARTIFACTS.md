# 아티팩트 목록 (새 대화로 옮길 때)

아티팩트는 대화가 아니라 **계정**에 붙어 있어서 새 대화에서도 **같은 URL에 계속 다시 올릴 수 있다**. 새 링크를 만들지 않는다.

## 새 대화에서 다시 올리는 순서 (꼭 지키기)

1. 올리기 전에 그 URL을 Artifact `read`로 먼저 읽는다. 안 읽고 올리면 거절된다.
2. `read`가 알려 준 저장 파일(전체 HTML)이 지금 올라가 있는 판이다. 다른 대화가 고친 내용이 있을 수 있으니 **그 파일을 바탕으로** 고친다.
3. 장면·노래 페이지는 저장소 스크립트로 다시 만들어도 된다(`prompts/build_scene_page.py`, `prompts/build_song_page.py`). 다만 그림 사진이 들어가려면 `python3 -I tools/restore_media.py epXX`로 합격 그림을 먼저 받는다. 만든 뒤 2의 저장 파일과 비교해서 빠지는 내용이 없는지 본다.
4. **완성 영상 + 진행 현황 페이지**는 `prompts/build_video_page.py`를 쓰려면 모든 완성 mp4가 있어야 한다. 새 컨테이너에는 없으므로 **`read`로 받은 index.html을 직접 고쳐서**(행·탭만) 다시 올린다. 영상 파일(`v/epXX.mp4` 등)을 바꿀 때는 그 경로도 `read`(path)로 먼저 읽는다.
5. 한 대화에서 알림(구독)은 10개까지만 된다. 알림이 안 와도 올리기는 된다.

## 전체 페이지

| 페이지 | URL |
|---|---|
| 완성 영상 + 진행 현황 탭 | https://claude.ai/artifact/VrXoeRAAETxzuRQbFUxKJ6 |
| 쇼츠 미리보기 | https://claude.ai/artifact/AHwnLSqUeQMDebTUCyaX7L |

## 화별 장면 페이지 (폴더 번호 기준, `episodes/pages.json`과 같음)

| 폴더 | 장면 페이지 |
|---|---|
| ep01 | https://claude.ai/artifact/EymzYb9brjCK6LebJhJ2zc |
| ep02 | https://claude.ai/artifact/U55xdbHwuyb9BS5gjkYHVC |
| ep03 | https://claude.ai/artifact/LAbbCaLsKxHwyx4aovj9Wr |
| ep04 | https://claude.ai/artifact/EswjZcYHKqhfTA5WSi7jMx |
| ep05 | https://claude.ai/artifact/EdKHL2SuwWgsoUCPv7oxmC |
| ep06 | https://claude.ai/artifact/U6LGxTGRnQpqASU1PC5U6D |
| ep07 | https://claude.ai/artifact/K1fEcf9Y3pyngHn5uP473z |
| ep08 | https://claude.ai/artifact/Ezs7k29EQPxapZwNuvrSfG |
| ep09 | https://claude.ai/artifact/6H3toX7vdn2EBrtp3T4tVT |
| ep10 | https://claude.ai/artifact/Tg2uEupqdzZkZxF4GQJZNf |
| ep11 | https://claude.ai/artifact/NrSgVFsUs7jowES9uGFHpt |
| ep12 | https://claude.ai/artifact/T4we66Etbqu7NDByMP4fZX |
| ep13 | https://claude.ai/artifact/9QiYkJpLvnqv2oEzg9LFPL |
| ep14 | https://claude.ai/artifact/GnqqY24KQpQfquUJPLRy6V |
| ep15 | https://claude.ai/artifact/AUEtNyku4Vph5dSyQRbrZB |
| ep16 | https://claude.ai/artifact/PuLdkY4KeUJjiE448kmm3C |
| ep17 | https://claude.ai/artifact/UMbkdZdeJTHLKs7CEjGP7L |
| ep18 | https://claude.ai/artifact/KLe5HaUu2pHd5Gn12s2QE9 |
| ep19 | https://claude.ai/artifact/3JVDWRdWnF8sJJyV1RTeDG |
| ep20 | https://claude.ai/artifact/CyRL7SkXaBorMnztzT6s4h |
| ep21 | https://claude.ai/artifact/WdynERafu2mekCiDWzEFMP |
| ep22 | https://claude.ai/artifact/U9CK7RPhNSvqGC6UpUNaC5 |
| ep23 | https://claude.ai/artifact/V2uLbWLcSWeqt79KSv8FxP |
| ep24 | https://claude.ai/artifact/MdZ9K4CZpydxXq7jEbkeqG |
| ep25 | https://claude.ai/artifact/8uWkYxEugkvn1Aza1e4Kdw |
| ep26 | https://claude.ai/artifact/HLMpecGGuVrhDK9CXkNuXK |
| ep27 | https://claude.ai/artifact/6bWgYDxjuYt2TyrBhnyw1P |
| ep28 | https://claude.ai/artifact/SNpCjUYkQA47BYeTpDgXPr |
| ep29 | https://claude.ai/artifact/2yJp76JCSBfVrArevwzf5g |
| ep30 | https://claude.ai/artifact/HWxp9i8oKht4iHFxRtvV9q |
| ep31 | https://claude.ai/artifact/4kfKjZHZ3Mg2VffkhDiQkx |
| ep32 | https://claude.ai/artifact/DeihMznq6L7HqRgvwa4hjm |
| ep33 | https://claude.ai/artifact/Nigx4RAgMjNguCCUb1cBkv |
| ep34 | https://claude.ai/artifact/7uvWBQFUo4PE3u9aQFdfoN |
| ep35 | https://claude.ai/artifact/3fSaDH9azqXPGrxYqX2WjS |
| ep36 | https://claude.ai/artifact/ER42qcrdH4B9gsPkjGqzuo |
| ep37 | https://claude.ai/artifact/CpWRVyd7mdGK3bdotFSk76 |
| ep38 | https://claude.ai/artifact/Ush8fduWiKSBCEkMCoyzV6 |
| ep39 | https://claude.ai/artifact/PfFSetbDJjijn2wmAXYUPg |
| ep40 | https://claude.ai/artifact/2r4k1RpNYB2L1XDA2i4AHJ |
| ep41 | https://claude.ai/artifact/5RHgigWNZDAPJArVhec2Mc |
| ep42 | https://claude.ai/artifact/HUjg7BM7UVS6spF6qDnKcd |
| ep43 | https://claude.ai/artifact/AYumKQDTnQ7cbijk14TSnQ |
| ep44 | https://claude.ai/artifact/Wvj83DAF6kqU3ucmp63mrk |
| ep45 | https://claude.ai/artifact/XHfzoHwhsonEho1xSdBQjG |
| ep46 | https://claude.ai/artifact/K7C6E8QBYVhnU9482zQUTY |
| ep47 | https://claude.ai/artifact/G6LnrgWqqbVqyo22dBDLZP |
| ep48 | https://claude.ai/artifact/2HLViWixncf2b515R2wunZ |
| ep49 | https://claude.ai/artifact/V29YV5sdxAA9pPNf8uyFcA |
| ep50 | https://claude.ai/artifact/NxvepZbLU9QANyzVgBCwYS |
| ep51 | https://claude.ai/artifact/2ydmkUSJRmys88kNeQAnvg |
| ep52 | https://claude.ai/artifact/5Pd9SZciWJJcVwpdK4yvjm |
| ep53 | https://claude.ai/artifact/7SrFU67GP6KY8ViGJX5aFd |
| ep54 | https://claude.ai/artifact/9caE1MqZjygQm3dkHySyLq |
| ep55 | https://claude.ai/artifact/1tgaWpVTQePsPuPzNTQFxn |
| ep56 | https://claude.ai/artifact/2NVAJzgcckVDSS2qWxgbyN |
| ep57 | https://claude.ai/artifact/Qy2qgESWpUn1Dg2etVsyES |
| ep58 | https://claude.ai/artifact/KjGsj7tAfGt2Ck9rHGTcR3 |
| ep59 | https://claude.ai/artifact/XouR7YsisstwGdnMqsh4XM |
| ep60 | https://claude.ai/artifact/KwUx4eymQ6RF8rsCBbEM5J |

## 노래 페이지 (여러 화가 한 페이지를 같이 씀)

| 화(폴더) | 노래 페이지 |
|---|---|
| 1~1 | https://claude.ai/artifact/8mLYp7L1BKn57XfWq7w8Dx |
| 2~2 | https://claude.ai/artifact/4CUA3mX8ASzwxT5rDTzazr |
| 3~3 | https://claude.ai/artifact/He7sVuyWxg9nMWRJvh5Vgs |
| 4~4 | https://claude.ai/artifact/AtToJpezJGb4k5RSqKFpor |
| 5~5 | https://claude.ai/artifact/6dR6j1hrTJ6WiBaEr1tAsD |
| 6~10 | https://claude.ai/artifact/9U3uBbq1XnjroRVwUW3c4a |
| 11~15 | https://claude.ai/artifact/LPFxAGmXmB4iNnbsB73otT |
| 16~20 | https://claude.ai/artifact/HZVC9z9n1oMaqdj55ygDUF |
| 21~25 | https://claude.ai/artifact/8Z6nxtsCPyGRbWtbUpRNrc |
| 26~30 | https://claude.ai/artifact/7N8NZyqoTpXnKRZYCroZPP |
| 31~35 | https://claude.ai/artifact/MT68duV1vTzeGX7wrUsCnM |
| 36~40 | https://claude.ai/artifact/Kf1mC6nWafZ13b48xCjjcm |
| 41~45 | https://claude.ai/artifact/9UdSsjHoaKoVkQ64YsuC7p |
| 46~50 | https://claude.ai/artifact/CTRrDW6y9xAf3wLWCpJ3aN |
| 51~55 | https://claude.ai/artifact/T88UVUT9GbtPpSJANtVedZ |
| 56~60 | https://claude.ai/artifact/MgRU9YSWgKeALaQAyGAWqt |

방송 번호와 폴더 번호가 다른 화는 `episodes/upload_order.json`을 본다(ep25 → 20화 등).
- (2026-12-11) 모음집 제목·썸네일 바꾸기 표: https://claude.ai/artifact/CGEq7ysHeAW42V2iQLPU8Q (1~15화 모음집 6개, 새 썸네일 thumbnail2_*, scripts/make_comp_thumb.py)
