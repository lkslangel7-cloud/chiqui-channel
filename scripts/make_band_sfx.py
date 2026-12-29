"""32화 악기 소리(작은북·큰북·피리·마라카스)를 직접 만들어 한 트랙으로 저장 (2026-12-29, 사용자 요청).
시간은 본편(순서표) 기준. 노래 박자 0.507초, 박자 자리 38.5초 + 0.507k, 조성 E플랫장조.
쓰기: python3 scripts/make_band_sfx.py [따로 뽑을 폴더]"""
import sys, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100; LEN = 137.4; B = 0.507; T0 = 38.5
rng = np.random.default_rng(32)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def norm(x): return x / np.abs(x).max()
def drum(f, drop, dec, slap, n=0.9):
    t = np.arange(int(n * SR)) / SR
    ph = 2 * np.pi * np.cumsum(f * (1 + drop * np.exp(-t / 0.03))) / SR
    x = np.sin(ph) * np.exp(-t / dec) + .45 * np.sin(1.59 * ph) * np.exp(-t / (dec * .5)) + .25 * np.sin(2.14 * ph) * np.exp(-t / (dec * .35))
    x += slap * bp(rng.standard_normal(len(t)), 600, 4500) * np.exp(-t / 0.012)
    x[-2000:] *= np.linspace(1, 0, 2000)
    return norm(x * np.minimum(t / 0.0015, 1))
DUNG = [drum(196, .25, .13, 1.0, .6), drum(233, .25, .11, 1.0, .6)]   # 로로 작은북: 높고 짧게
KUNG = drum(82, .6, .28, .9)                                          # 토롱 큰북: 낮고 길게
def shake(dur=.11, a=1.):
    t = np.arange(int(.2 * SR)) / SR
    env = np.minimum(t / .018, 1) * np.exp(-np.maximum(t - .018, 0) / (dur * .33))
    grain = (rng.random(len(t)) < .035) * rng.standard_normal(len(t)) * 3 + .35 * rng.standard_normal(len(t))
    return norm(bp(grain, 3800, 11000) * env) * a
def flute(notes):                                                     # [(미디, 길이초), ...] 이어 부는 피리
    f = np.concatenate([np.full(int(d * SR), 440 * 2 ** ((m - 69) / 12)) for m, d in notes])
    k = int(.012 * SR); f = np.convolve(np.pad(f, k, "edge"), np.ones(k) / k, "same")[k:-k]
    t = np.arange(len(f)) / SR; vib = 1 + .006 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(t / .25, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    x = np.sin(ph) + .28 * np.sin(2 * ph) + .12 * np.sin(3 * ph) + .03 * np.sin(4 * ph) + .10 * bp(rng.standard_normal(len(t)), 1500, 6000)
    return norm(x * np.minimum(t / .025, 1) * np.minimum((t[-1] - t) / .07, 1))
Eb, F_, G, Ab, Bb, C, Db = 75, 77, 79, 80, 82, 84, 85
TR = [(Bb, .09), (C, .09), (Bb, .09)]                                 # 삐리리 (떨기)
tr = {k: np.zeros(int(LEN * SR) + SR) for k in ("dung", "kung", "flute", "shake")}
def put(k, t, x, v):
    i = int(t * SR); tr[k][i:i + len(x)] += x * v
def beat(t): return T0 + round((t - T0) / B) * B                      # 가까운 박자
def dungs(t, v): [put("dung", t + d, DUNG[i % 2], v * a) for i, (d, a) in enumerate(((0, 1), (B / 2, .85), (B, 1)))]
def shakes(a, b, v, step=B / 2):
    for i, t in enumerate(np.arange(a, b, step)): put("shake", t - .018, shake(), v * (1 if i % 2 == 0 else .65))
# 1) 이야기: 치키 흔들기, 그다음 악기 하나씩 들려주기
shakes(17.75, 18.4, .55, .25)
for t in (18.6, 18.95): put("dung", t, DUNG[0], .55)
for t in (19.5, 19.95): put("kung", t, KUNG, .75)
put("flute", 20.5, flute([(79, .09), (81, .09), (79, .09), (83, .45)]), .24)   # 배경음악이 G장조라 솔·라·솔·시
shakes(21.4, 22.3, .75, .22)
# 2) 첫 후렴: 북과 마라카스 가볍게
for t in np.arange(beat(25.6), 39.6, 2 * B): put("kung", t, KUNG, .34); put("dung", t + B, DUNG[0], .24)
shakes(beat(28.7), 39.6, .30)
# 3) 절마다 그 악기: 노래 밑에서 받치고, 가사가 빈 곳에서 크게
def verse(a, b, small, big, fill):
    t = beat(a)
    while t < b - .3:
        (big if t >= fill - .05 else small)(t); t += 4 * B if t < fill - .05 else 2 * B
verse(40.3, 48.4, lambda t: dungs(t, .55), lambda t: dungs(t, .85), 46.3)
def k2(t, v): put("kung", t, KUNG, v); put("kung", t + B, KUNG, v * .9)
verse(48.5, 56.4, lambda t: k2(t, .55), lambda t: k2(t, .8), 54.4)
put("flute", beat(56.6), flute(TR + [(Eb + 12, .5)]), .17)
put("flute", beat(58.5), flute(TR + [(G + 12, .4)]), .17)
put("flute", beat(60.6), flute(TR + [(Eb + 12, .4)]), .17)
put("flute", beat(62.2), flute([(G, B / 4), (Bb, B / 4), (Eb + 12, B / 4), (G + 12, B)]), .26)       # 반주 E플랫
put("flute", beat(63.3), flute([(Ab, B / 4), (Db, B / 4), (F_ + 12, B / 4), (Db, B / 4), (Ab, B)]), .24) # 반주 D플랫
shakes(beat(64.7), 69.6, .60); shakes(beat(69.9), 74.2, .85)
# 4) 넷이 함께(반주와 끝 후렴)
for t in np.arange(beat(72.0), 89.0, 2 * B): put("kung", t, KUNG, .42); put("dung", t + B, DUNG[0], .30); put("dung", t + 1.5 * B, DUNG[1], .24)
shakes(beat(74.3), 89.0, .36)
put("flute", beat(80.6), flute(TR + [(Eb + 12, .4)]), .15); put("flute", beat(87.3), flute(TR + [(Eb + 12, .6)]), .17)
# 5) 마지막 행진
for t in np.arange(114.6, 117.0, 2 * B): put("kung", t, KUNG, .45); put("dung", t + B, DUNG[0], .35); put("dung", t + 1.5 * B, DUNG[1], .28)
shakes(114.6, 117.1, .45)
def save(p, x):
    x = x[:int(LEN * SR)]
    with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
save("episodes/ep32/audio/songs/band_instruments.wav", sum(tr.values()))
if len(sys.argv) > 1: [save(f"{sys.argv[1]}/{k}.wav", v) for k, v in tr.items()]
print("최대", round(float(np.abs(sum(tr.values())).max()), 2))
