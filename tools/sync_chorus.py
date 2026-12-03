"""'모두' 대사: 두 목소리(a=치키, b=로로)를 단어마다 맞춰 겹친다 (2026-12-03, 사용자: 같이 말하는 부분이 중구난방).
b를 받아쓰기 단어 시작점마다 잘라 a의 같은 단어 길이에 맞게 늘이고 줄인 뒤(atempo) a와 섞는다.
단어 수가 다르면 b를 통째로 a 길이에 맞춘다.
사용: python3 tools/sync_chorus.py a.mp3 b.mp3 out.wav [언어=es]"""
import sys, subprocess, tempfile, os
from faster_whisper import WhisperModel
a, b, out = sys.argv[1:4]; lang = sys.argv[4] if len(sys.argv) > 4 else "es"
M = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
def words(p):
    segs, _ = M.transcribe(p, language=lang, word_timestamps=True, vad_filter=False)
    return [(w.start, w.end) for s in segs for w in s.words]
dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def tempo(r):  # atempo 0.5~2 사슬
    f = []
    while r > 2: f.append("atempo=2"); r /= 2
    while r < 0.5: f.append("atempo=0.5"); r /= 0.5
    return f + [f"atempo={r:.4f}"]
wa, wb = words(a), words(b); da, db = dur(a), dur(b)
if len(wa) == len(wb) and len(wa) > 0:
    ca = [wa[0][0]] + [w[0] for w in wa[1:]] + [min(da, wa[-1][1] + 0.15)]
    cb = [wb[0][0]] + [w[0] for w in wb[1:]] + [min(db, wb[-1][1] + 0.15)]
    mode = f"단어 {len(wa)}개 맞춤"
else:
    ca = [wa[0][0] if wa else 0, da]; cb = [wb[0][0] if wb else 0, db]; mode = f"단어 수 다름({len(wa)}/{len(wb)}) → 통째로"
fc = []; parts = []
for i in range(len(ca) - 1):
    la, lb = ca[i+1] - ca[i], cb[i+1] - cb[i]
    if la <= 0.02 or lb <= 0.02: continue
    fc.append(f"[1:a]atrim={cb[i]:.3f}:{cb[i+1]:.3f},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,{','.join(tempo(lb/la))}[p{i}]"); parts.append(f"[p{i}]")
fc.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1,adelay={int(ca[0]*1000)+30}|{int(ca[0]*1000)+30}[bb]")
fc.append("[0:a]aresample=44100,aformat=channel_layouts=stereo[aa];[aa][bb]amix=inputs=2:normalize=0:duration=longest,volume=0.6[o]" if not os.environ.get("B_ONLY") else "[0:a]anullsink;[bb]anull[o]")
subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", a, "-i", b, "-filter_complex", ";".join(fc), "-map", "[o]", out], check=True)
print(os.path.basename(out), mode)
