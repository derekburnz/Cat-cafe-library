"""Re-voice a finished story without re-rendering: same sentence timings, new Kokoro voice.
python3 revoice.py <workspace> <slug> [--voice am_eric] [--speed 1.15]
Each sentence is synthesized, then time-fitted (atempo) to its old slot in audio/sentences.json, so frames,
cues and captions stay in sync. The opener "In this world" becomes "In this town" (words.json too).
Backs up the old audio to audio/old_voice/ once. Then run assemble2.sh (finish.py remixes and re-captions)."""
import os, re, sys, json, shutil, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
ws, slug = sys.argv[1], sys.argv[2]; args = sys.argv[3:]
voice = args[args.index('--voice')+1] if '--voice' in args else 'am_eric'
speed = float(args[args.index('--speed')+1]) if '--speed' in args else 1.3
KD = os.environ.get('KOKORO_DIR', '/tmp/claude-0/kokoro')
ad = os.path.join(ws, 'videos', slug, 'audio'); bk = os.path.join(ad, 'old_voice')
if not os.path.exists(bk):
    os.makedirs(bk)
    for f in ('voice.wav', 'voice.m4a', 'words.json', 'sentences.json', 'mix.m4a'):
        if os.path.exists(os.path.join(ad, f)): shutil.copy2(os.path.join(ad, f), bk)
sj = json.load(open(os.path.join(bk, 'sentences.json'))); words = json.load(open(os.path.join(bk, 'words.json')))
old, SR = sf.read(os.path.join(bk, 'voice.wav')); total = len(old)
k = Kokoro(os.path.join(KD, 'kokoro-v1.0.onnx'), os.path.join(KD, 'voices-v1.0.bin'))
def trim(x, sr):
    a = np.abs(x); thr = max(a.max() * 0.02, 1e-4); idx = np.where(a > thr)[0]
    pad = int(0.015 * sr); return x[max(0, idx[0]-pad): idx[-1]+pad]
out = np.zeros(total + SR, np.float32); facs = []
for i, s in enumerate(sj):
    text = s['text'].replace('In this world', 'In this town')
    a, sr = k.create(text, voice=voice, speed=speed, lang='en-us'); a = trim(np.asarray(a, dtype=np.float32), sr)
    slot = s['end'] - s['start']; nxt = sj[i+1]['start'] if i+1 < len(sj) else total / SR + 0.5
    d = len(a) / sr; roomS = nxt - s['start'] - 0.04
    f = max(0.85, d / slot)          # never slow a line by more than 15% (it just ends early)
    if f > 1.3: f = max(1.3, d / roomS)  # a long line may use the pause after it before it is sped up more
    f = min(f, 1.7)
    sf.write('/tmp/_rv_in.wav', a, sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_rv_in.wav', '-af', f'atempo={f:.4f}', '-ar', str(SR), '-ac', '1', '/tmp/_rv_out.wav'], check=True)
    b, _ = sf.read('/tmp/_rv_out.wav'); b = b.astype(np.float32)
    room = int((nxt - s['start'] - 0.03) * SR)
    if len(b) > room: b = b[:room]; print('  cut', i)
    st = int(s['start'] * SR); out[st:st+len(b)] += b; facs.append(round(f, 2))
out = out[:total + int(0.25 * SR)]
sf.write('/tmp/_rv_full.wav', out, SR)
# same polish the remake kits use, then match the old track's loudness
def lufs(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r); return float(m[-1]) if m else -16.0
tgt = lufs(os.path.join(bk, 'voice.wav'))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_rv_full.wav', '-af', 'highpass=f=80,equalizer=f=4000:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=10:release=200', '-ar', str(SR), '-ac', '1', '/tmp/_rv_pol.wav'], check=True)
g = tgt - lufs('/tmp/_rv_pol.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_rv_pol.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.95', '-ar', str(SR), '-ac', '1', os.path.join(ad, 'voice.wav')], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(ad, 'voice.wav'), '-c:a', 'aac', '-b:a', '192k', os.path.join(ad, 'voice.m4a')], check=True)
for w in words:
    if w['word'].lower().startswith('world') and w['start'] < 1.5: w['word'] = w['word'].replace('world', 'town').replace('World', 'Town')
json.dump(words, open(os.path.join(ad, 'words.json'), 'w'), indent=0)
for s in sj: s['text'] = s['text'].replace('In this world', 'In this town')
json.dump(sj, open(os.path.join(ad, 'sentences.json'), 'w'), indent=1)
print(f'{slug}: {voice}, {len(sj)} sentences, fit factors {facs}, loudness {tgt:.1f} LUFS (gain {g:+.1f} dB), first words {[w["word"] for w in words[:3]]}')
