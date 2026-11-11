from PIL import Image
import os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raw'))
ims=[]
for n in ['peek_16x9','gold_16x9','catch_16x9','cafe_16x9','lineup_16x9']:
    im=Image.open(n+'.png').convert('RGBA'); bg=Image.new('RGBA',im.size,(120,170,230,255)); bg.alpha_composite(im); ims.append(bg.convert('RGB').resize((640,360)))
sq=[]
for n in ['peek_1x1','face_1x1','goldface_1x1']:
    im=Image.open(n+'.png').convert('RGBA'); bg=Image.new('RGBA',im.size,(200,120,220,255)); bg.alpha_composite(im); sq.append(bg.convert('RGB').resize((360,360)))
sheet=Image.new('RGB',(1280,360*3+360),'white')
for i,im in enumerate(ims): sheet.paste(im,((i%2)*640,(i//2)*360))
for i,im in enumerate(sq): sheet.paste(im,(i*360+40, 1080))
sheet.save('test_sheet.jpg')
