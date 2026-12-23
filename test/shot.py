# fire a shot in play and name the sprite tiles that are new on screen
import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
IDX={}
for a in range(0x18000,0x20000,16): IDX.setdefault(R[a:a+16],a)
g=boot('build/gq-dx.gb',1); warp(g,0,2,0,460); s=g.save(); ims=[]
def spr(): o=g.oam(); v=g.vram(0); return {(o[i*4+1],o[i*4],o[i*4+2],o[i*4+3]&7,hex(IDX.get(v[o[i*4+2]*16:][:16],0))) for i in range(40) if 0<o[i*4]<160}
import collections
for k,(lv,nm) in enumerate(((0,'shot0'),(1,'shot1'),(2,'shot2'),(3,'shot3'))):
    g.load(s); g.wr(0xdf0e,lv); g.run(4,'b'); seen=collections.Counter()
    for t in range(24):
        g.run(2)
        for x,y,v,p,a in spr():
            seen[(hex(v),p,a)]+=1
        if t in(4,9): ims.append((nm+' t%d'%t,g.img().crop((30,60,158,125))))
    print(nm,[k for k in seen if k[2]<'0x1d' and int(k[0],16) not in range(0x80,0xc0)])
sheet(ims,sys.argv[1],4,3)
