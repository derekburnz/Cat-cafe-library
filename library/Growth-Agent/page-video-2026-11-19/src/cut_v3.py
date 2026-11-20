# Cut page video v3 to the 28 s "Open for Business" trailer cue (120 BPM, 2 s bars).
# Usage: python3 cut_v3.py spans.txt raw_dir out.mp4
# spans.txt lines: <file> <start_s> <dur_s> [crop=w:h:x:y] [zoom=a:b]   (timeline order; cuts on even seconds; optional crop on the 1920x1080 source, e.g. to drop a toast band)
import sys, subprocess, os
spans=[l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
raw, out = sys.argv[2], sys.argv[3]
MUSIC='/mnt/project-files/Motion-FX-Agent/Sound-Agent/trailer/CatCafe_Trailer_Music_28s.wav'
tmp='/tmp/pv3'; os.makedirs(tmp,exist_ok=True)
parts=[]
for i,sp in enumerate(spans):
    f,ss,d=sp[:3]; pre=''; post=''
    for opt in sp[3:]:
        if opt.startswith('crop='): pre+=opt+','
        elif opt.startswith('zoom='):  # zoom=start:end, smooth digital pull from start to end over the span
            a,b=map(float,opt[5:].split(':')); n=int(round(float(d)*30))
            post=(f",scale=3840:2160,zoompan=z='{a}+({b}-{a})*on/{max(n-1,1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                  f":d=1:s=1920x1080:fps=30")
    p=f'{tmp}/p{i:02d}.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',ss,'-t',d,'-i',os.path.join(raw,f),'-an',
      '-vf',pre+'scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30'+post+',format=yuv420p',
      '-c:v','libx264','-crf','18','-preset','medium',p],check=True)
    parts.append(p)
open(f'{tmp}/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
total=sum(float(s[2]) for s in spans)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{tmp}/list.txt','-i',MUSIC,
  '-filter_complex',f'[1:a]atrim=0:{total},afade=t=out:st={total-0.8}:d=0.8[a]','-map','0:v','-map','[a]',
  '-c:v','libx264','-crf','19','-preset','medium','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(total),out],check=True)
print('ok',total)
