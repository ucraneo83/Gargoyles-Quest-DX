# whole levels in colour, offline. cmaps.py out.png div scene...
import sys; sys.path[:0]=['tools']; from gqmap import *; import colors as C
from concurrent.futures import ProcessPoolExecutor
def one(a):
    x,div=a; t,n=x.split(':'); n,_,sub=n.partition('.'); t,n,sub=int(t),int(n,16),int(sub or 0)
    P=[[C.rgb(v) for v in p] for p in C.SETS[C.setof(n+(0x30 if t else 0x60 if sub else 0))]]
    M=region(t,n,sub); 
    if t: h=header(t,n); M=M[:,:]
    im=draw(M,tileset(t,n,sub),lambda a,v:P[C.klass(a) if a else 0]); return x,im.resize((int(im.width/div),int(im.height/div)),Image.LANCZOS)
if __name__=='__main__':
    div=float(sys.argv[2])
    with ProcessPoolExecutor(8) as e: L=list(e.map(one,[(x,div) for x in sys.argv[3:]]))
    from PIL import ImageDraw
    W=1600;x=y=rh=0;pos=[]
    for n,i in L:
        if x+i.width>W:x=0;y+=rh+12;rh=0
        pos.append((n,i,x,y));x+=i.width+4;rh=max(rh,i.height)
    S=Image.new('RGB',(max(p[2]+p[1].width for p in pos),y+rh+12),(70,70,70));d=ImageDraw.Draw(S)
    for n,i,x,y in pos:S.paste(i,(x,y+11));d.text((x,y),n,fill=(255,255,0))
    S.save(sys.argv[1]); print(S.size)
