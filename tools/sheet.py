import sys,glob
from PIL import Image,ImageDraw
# sheet.py out.png cols scale files...
o,c,s=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); f=sys.argv[4:]
im=[Image.open(x).convert("RGB") for x in f]
w=max(int(i.width*s) for i in im); h=max(int(i.height*s) for i in im)+11
S=Image.new("RGB",(w*c,h*((len(im)+c-1)//c)),(40,40,40)); d=ImageDraw.Draw(S)
for k,(i,n) in enumerate(zip(im,f)):
    x,y=k%c*w,k//c*h; S.paste(i.resize((int(i.width*s),int(i.height*s)),0),(x,y+11)); d.text((x+2,y),n.split('/')[-1][:-4],fill=(255,255,0))
S.save(o)
