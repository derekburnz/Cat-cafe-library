import sys, json, time, random
sys.path.insert(0, '/tmp/claude-0/-home-user/f2c92571-40cb-5e5e-bf51-42b1df4bec84/scratchpad/vs/voicestudio')
import torch, numpy as np
from omnivoice.models.omnivoice import OmniVoice
from omnivoice.utils.audio import save_audio
OUT='/tmp/claude-0/-home-user/f2c92571-40cb-5e5e-bf51-42b1df4bec84/scratchpad/out'
TEXT="In this town, a Secret cat with glowing antlers only comes out under a full moon. Last night, it ran right past me in the dark woods! And it was three times faster than me!"
jobs=json.loads(sys.argv[1])
torch.set_num_threads(4)
m=OmniVoice.from_pretrained('k2-fsa/OmniVoice', device_map='cpu', dtype=torch.float32, allow_tokenizer_fallback=True)
for j in jobs:
    seed=j['seed']; random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    t=time.time()
    a=m.generate(text=TEXT, language='English', instruct=j['instruct'], speed=j.get('speed',1.0),
                 num_step=j.get('num_step',32), guidance_scale=j.get('guidance_scale',2.0))
    save_audio(f"{OUT}/{j['name']}.wav", a[0], m.sampling_rate)
    print(j['name'], round(time.time()-t,1), 's', flush=True)
