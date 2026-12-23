import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
import numpy as np
g=boot(); s=g.save()
def full(set_):  # whole 8x8 screen world of a set
    b=5 if set_ in(0,8) else 4 if set_<8 else 3
    import gqmap; old=gqmap.header; gqmap.header=lambda *a:bytes([set_])+bytes(15)
    M=gqmap.region(1,0); gqmap.header=old; return M
W={i:full(i) for i in range(10)}
for t,n,sub in ACTION:
    g.load(s); warp(g,t,n,sub,40); vr=g.vram(); io=g.io(); h=header(t,n,sub)
    cx=g.rd(0xc364)|g.rd(0xc365)<<8; cy=g.rd(0xc362)|g.rd(0xc363)<<8
    V=np.array([[vr[0x1800+((io[0x42]//8+y)%32)*32+(io[0x43]//8+x)%32] for x in range(1,19)] for y in range(2,14)])
    M=W[h[0]]; best=(0,)
    for oy in range(8):
        for ox in range(8):
            ys=(cy//8+np.arange(2,14)+oy*32)%256; xs=(cx//8+np.arange(1,19)+ox*32)%256
            k=int((M[np.ix_(ys,xs)]==V).sum()); best=max(best,(k,ox,oy))
    print(t,hex(n),sub,'hdr',h.hex(),'cam %04x %04x'%(cx,cy),'best',best,'c3a4/5',g.rd(0xc3a4),g.rd(0xc3a5))
