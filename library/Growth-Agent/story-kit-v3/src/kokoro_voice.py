"""Kokoro (af_bella) stand-in for the kit's ElevenLabs + whisper steps.
python3 kokoro_voice.py <workspace> <slug> [--speed 1.1] [--wpm 255] [--voice am_adam] [--pitch 3] [--wobble 0.08]
Default since Nov 28 2026 (Derek picked it): am_adam, +3 semitones, wobble 0.08 = the "Adam Alien" trend voice. Old voice: --voice af_bella --pitch 0 --wobble 0.
--pitch N raises the pitch N semitones with the timing kept (the "In this town" trend sound; Nov 27: +5 matches larpniverse's median pitch).
--wobble D adds a 5.5 Hz vibrato of depth D (the "Alien" voice FX the Crealix tutorial uses; 0.08 is its setting).
Writes videos/<slug>/audio/voice.wav (48 kHz mono), voice.m4a, words.json, sentences.json.
Per sentence synthesis, silences trimmed, 0.10 s gap inside a line break group, 0.20 s between sentences.
Word times inside a sentence are spread by syllable weight (no aligner needed)."""
import os, re, sys, json, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
ws, slug = sys.argv[1], sys.argv[2]
args = sys.argv[3:]
speed = float(args[args.index('--speed')+1]) if '--speed' in args else 1.1
wpm = float(args[args.index('--wpm')+1]) if '--wpm' in args else 255
voice = args[args.index('--voice')+1] if '--voice' in args else 'am_adam'
pitch = float(args[args.index('--pitch')+1]) if '--pitch' in args else 4.0   # Derek Nov 30: +4 st (was +3, a bit deep)
wobble = float(args[args.index('--wobble')+1]) if '--wobble' in args else 0.08
KD = os.environ.get('KOKORO_DIR', '/tmp/claude-0/kokoro')
vd = os.path.join(ws, 'videos', slug); ad = os.path.join(vd, 'audio'); os.makedirs(ad, exist_ok=True)
lines = [l.strip() for l in open(os.path.join(vd, 'script.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
sents = []
for l in lines:
    sents += [s for s in re.split(r'(?<=[.!?])\s+', l) if s]
k = Kokoro(os.path.join(KD, 'kokoro-v1.0.onnx'), os.path.join(KD, 'voices-v1.0.bin'))
SR = 48000
def trim(x, sr):
    a = np.abs(x); thr = max(a.max() * 0.02, 1e-4)
    idx = np.where(a > thr)[0]
    if not len(idx): return x
    pad = int(0.02 * sr)
    return x[max(0, idx[0]-pad): idx[-1]+pad]
def syl(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    return max(1, len(re.findall(r'[aeiouy]+', w)) - (1 if w.endswith('e') and len(w) > 3 else 0)) + 0.4
chunks, words, sj, t = [], [], [], 0.0
wi = 0
for si, s in enumerate(sents):
    a, sr = k.create(s, voice=voice, speed=speed, lang='en-us')
    a = trim(np.asarray(a, dtype=np.float32), sr)
    n = int(len(a) * SR / sr)
    a = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
    dur = len(a) / SR
    ws_ = s.split()
    wts = np.array([syl(w) for w in ws_]); edges = np.concatenate([[0], np.cumsum(wts) / wts.sum()]) * dur
    first = wi
    for j, w in enumerate(ws_):
        words.append({'word': w, 'start': round(t + edges[j], 3), 'end': round(t + edges[j+1], 3)}); wi += 1
    sj.append({'text': s, 'start': round(t, 3), 'end': round(t + dur, 3), 'words': [first, wi - 1]})
    chunks.append(a); t += dur
    gap = 0.20 if si < len(sents) - 1 else 0.0
    chunks.append(np.zeros(int(gap * SR), np.float32)); t += gap
v = np.concatenate(chunks)
# tempo to target wpm
cur = len(words) / (t / 60)
f = max(0.9, min(1.35, wpm / cur))
sf.write(os.path.join(ad, 'raw48.wav'), v, SR)
fx = f'atempo={f:.4f}'
if pitch:
    r = 2 ** (pitch / 12)
    fx += f',asetrate={SR}*{r:.5f},aresample={SR},atempo={1/r:.5f}'
if wobble:
    fx += f',vibrato=f=5.5:d={wobble}'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(ad, 'raw48.wav'), '-af', fx, '-ar', '48000', '-ac', '1', os.path.join(ad, 'voice.wav')], check=True)
for w in words: w['start'] = round(w['start'] / f, 3); w['end'] = round(w['end'] / f, 3)
fps = 30
for s in sj:
    s['start'] = round(s['start'] / f, 3); s['end'] = round(s['end'] / f, 3)
    s['startFrame'] = int(s['start'] * fps); s['endFrame'] = int(s['end'] * fps)
json.dump(words, open(os.path.join(ad, 'words.json'), 'w'), indent=0)
json.dump(sj, open(os.path.join(ad, 'sentences.json'), 'w'), indent=1)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(ad, 'voice.wav'), '-c:a', 'aac', '-b:a', '192k', os.path.join(ad, 'voice.m4a')], check=True)
print(f'{len(words)} words, {t/f:.2f} s, {len(words)/(t/f/60):.0f} wpm (tempo x{f:.3f}); words before 15 s: {sum(1 for w in words if w["start"] < 15)}')
