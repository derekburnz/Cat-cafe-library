#!/usr/bin/env python3
"""Build ads-pack-2026-11-14.zip: one folder per campaign, names <campaign>_<nn>_<ad>_<WxH>.png. Missing files are listed, not faked."""
import os, sys, zipfile
from PIL import Image
M='/mnt/project-files/Model-Agent/store-and-ads/ads-women-2026-11-12/ads/'
P='/mnt/project-files/Growth-Agent/Monetization-Agent/ads-10-2026-11-10/'
Z='/mnt/project-files/Growth-Agent/Monetization-Agent/ads-best-7-2026-11-10/ads-best-7-png-pack.zip'
N='/mnt/project-files/Model-Agent/ads-2026-11-14/'
A=[('RescueMe',M+'Ad_F24_RescueMe.png'),('Carry2CatsBackpack',M+'Ad_F04_CarryTwoCats.png'),('RainbowCat1in67',M+'Ad_F06_RainbowCat.png'),
   ('NewMiniGame',M+'Ad_F22_NewMiniGame.png'),('BuildYourCafe',M+'Ad_F09_BuildYourCafe.png'),('Shhh',M+'Ad_F20_DontWakeTheKitten.png'),
   ('PetMe','new:PetMe'),('SecretCatPastel','new:SecretCat'),('TameMe','new:TameMe'),('OrderUp','new:OrderUp')]
B=[('SecretCat',P+'10-secret-cat.png'),('Carry2CatsCharacters',P+'07-carry-2-cats.png'),('FindIt','zip:04-find-it-silhouette.png'),
   ('Cafe54675PerSec',P+'09-plus-54675-mythical.png'),('RainbowMythical1in5000','zip:03-1-in-5000-rainbow-mythical.png'),
   ('RescueMeBlue','new:Rescue'),('Wheee','new:Whee'),('Gotcha','new:Gotcha'),('Dash','new:Dash'),('OrderUp','new:OrderUp')]
def sources(src):
    if src.startswith('zip:'): return [('zip',src[4:])]
    if src.startswith('new:'):
        key=src[4:].lower()
        return [('file',N+f) for f in sorted(os.listdir(N)) if f.lower().endswith('.png') and key in f.lower() and 'check' not in f.lower()]
    return [('file',src)] if os.path.exists(src) else []
out='/mnt/project-files/Growth-Agent/ads-2026-11-14/ads-pack-2026-11-14.zip'
missing=[]; zf=zipfile.ZipFile(out,'w',zipfile.ZIP_STORED); zsrc=zipfile.ZipFile(Z)
for camp,lst in (('A_Female_AnyAge',A),('B_All_Players',B)):
    for i,(name,src) in enumerate(lst,1):
        got=sources(src)
        if not got: missing.append(f'{camp} {i:02d} {name}'); continue
        for kind,path in got:
            data=zsrc.read(path) if kind=='zip' else open(path,'rb').read()
            import io; w,h=Image.open(io.BytesIO(data)).size
            zf.writestr(f'{camp}/{camp}_{i:02d}_{name}_{w}x{h}.png',data)
zf.close(); print('missing:',missing); print('\n'.join(zipfile.ZipFile(out).namelist()))
