import sys
from PIL import Image
names=sys.argv[1:]
c=Image.new('RGB',(1500,540*len(names)))
for i,n in enumerate(names):
    a=Image.open('out/Ad_%s_1920x1080.png'%n).resize((960,540));b=Image.open('out/Ad_%s_1200x1200.png'%n).resize((540,540))
    c.paste(a,(0,540*i));c.paste(b,(960,540*i))
c.save('out/_x.png')
