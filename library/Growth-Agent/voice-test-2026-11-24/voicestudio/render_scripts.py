# Renders full story scripts in the picked VoiceStudio take's voice.
# The picked take's raw wav is the voice reference, so every script keeps one voice.
import sys, json, time, random, re, os, subprocess
sys.path.insert(0, os.environ.get('VS_REPO', '/tmp/claude-0/-home-user/f2c92571-40cb-5e5e-bf51-42b1df4bec84/scratchpad/vs/voicestudio'))
import torch, numpy as np
from omnivoice.models.omnivoice import OmniVoice
from omnivoice.utils.audio import save_audio
from faster_whisper import WhisperModel
import librosa
REF_TEXT="In this town, a Secret cat with glowing antlers only comes out under a full moon. Last night, it ran right past me in the dark woods! And it was three times faster than me!"
ref_wav, out_root, jobs = sys.argv[1], sys.argv[2], json.loads(open(sys.argv[3]).read())
SEED=int(os.environ.get('SEED','42'))
torch.set_num_threads(4)
m=OmniVoice.from_pretrained('k2-fsa/OmniVoice', device_map='cpu', dtype=torch.float32, allow_tokenizer_fallback=True)
w=WhisperModel('small.en', device='cpu', compute_type='int8')
for slug, text in jobs.items():
    d=os.path.join(out_root, slug); os.makedirs(d, exist_ok=True)
    random.seed(SEED); np.random.seed(SEED); torch.manual_seed(SEED)
    t=time.time()
    a=m.generate(text=text, language='English', ref_audio=ref_wav, ref_text=REF_TEXT, speed=1.1, num_step=32, guidance_scale=2.0)
    raw=os.path.join(d,'raw.wav'); save_audio(raw, a[0], m.sampling_rate)
    out=os.path.join(d,'voice.wav')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',raw,'-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-ac','1',out],check=True)
    os.remove(raw)
    y,_=librosa.load(out,sr=16000)
    segs,_=w.transcribe(y, beam_size=5, word_timestamps=True, initial_prompt=text)
    words=[{"word":x.word.strip(),"start":round(x.start,3),"end":round(x.end,3)} for s in segs for x in s.words]
    json.dump(words, open(os.path.join(d,'words.json'),'w'), indent=1)
    open(os.path.join(d,'script.txt'),'w').write(text+'\n')
    heard=' '.join(x['word'] for x in words)
    print(slug, f"{len(y)/16000:.1f}s", f"{time.time()-t:.0f}s render", '|', heard, flush=True)
