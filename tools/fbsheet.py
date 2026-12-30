# every pose of the hero: original greys with tile numbers, and the colours beside it
import sys; sys.path[:0]=['tools']; from sprites import *; import colors as C, redraw; from PIL import ImageDraw
T={0x40+i:0x1c000+16*i for i in range(0x90)}; Z=8
G=[(130,130,200),(0,0,0),(170,170,170),(255,255,255)]; P=[[(70,70,110)]+[C.rgb(v) for v in p] for p in C.OBJ]
seen={}; 
for a in range(0,0x0a):
    for f in dict.fromkeys(anim(a)):
        fr=frame(f); k=tuple(fr)
        if k in seen or any(p[2] not in T for p in fr): continue
        seen[k]=a
ims=[]
for fr,a in seen.items():
    xs=[p[1] for p in fr]; ys=[p[0] for p in fr]; w,h=max(xs)-min(xs)+8,max(ys)-min(ys)+8; im=Image.new('RGB',(w*Z*2+6,h*Z),(40,40,40)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,w*Z-1,h*Z],fill=G[0]); d.rectangle([w*Z+6,0,w*Z*2+6,h*Z],fill=P[0][0])
    for y,x,v,at in reversed(fr):
        g=gfx(T[v]); g=g[:,::-1] if at&0x20 else g; g=g[::-1] if at&0x40 else g; X,Y=(x-min(xs))*Z,(y-min(ys))*Z
        for b in range(8):
            for c in range(8):
                if g[b][c]:
                    m=redraw.hero(v) if v in redraw.HERO.values() else gfx(T[v]); m=m[:,::-1] if at&0x20 else m; m=m[::-1] if at&0x40 else m
                    for off,pal in ((0,G),(w*Z+6,P[C.oklass(T[v])&7])): d.rectangle([off+X+c*Z,Y+b*Z,off+X+c*Z+Z-1,Y+b*Z+Z-1],fill=pal[(g if off==0 else m)[b][c]])
    for y,x,v,at in fr:
        X,Y=(x-min(xs))*Z,(y-min(ys))*Z; d.rectangle([X,Y,X+63,Y+63],outline=(255,0,0)); d.text((X+2,Y+1),'%02x'%v,fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
    ims.append((a,im))
W=max(i.width for _,i in ims)+8; H=max(i.height for _,i in ims)+16; n=3; S=Image.new('RGB',(W*n,H*((len(ims)+n-1)//n)),(20,20,20)); d=ImageDraw.Draw(S)
for k,(a,i) in enumerate(ims): S.paste(i,(k%n*W+2,k//n*H+13)); d.text((k%n*W+2,k//n*H),'anim %02x'%a,fill=(255,255,255))
S.save(sys.argv[1]); print(S.size,len(ims))
