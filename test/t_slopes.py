# the spikes' colours mean danger: every block of the stages that hurts (property 7 or 11, fourth table of the level: spikes, and those that cost two) and no block that does not
# (slopes to walk on had them until build 17). From the class table of the rom. t_slopes.py rom
import sys; sys.path[:0]=["core","test","tools"]; import numpy as np; from gqmap import *; from collections import Counter,defaultdict
def props(n):       # property of each block of 16 by 16 dots, laid out as region()
    h=header(0,n); s=h[0]; b=5 if s in(0,8) else 4 if s<8 else 3; A,B,_,D=[bk(b,w16(t+2*s)) for t in(0x3c80,0x3c98,0x3cb0,0x3cc8)]; cam=R[0x3eb+2*n:][:2]
    wx=(h[1]&7)*256+(h[2]&7)*32+(h[2]>>6&1)*16-176-(h[12]*256+cam[0]); wy=(h[1]>>3&7)*256+(h[2]>>3&7)*32+(h[2]>>7&1)*16+32-(h[13]*256+cam[1])
    ox,oy=((wx+128)>>8)&7,((wy+128)>>8)&7; W,H=min(h[10]+1,8),min(h[11]+1,8); P=np.zeros((H*16,W*16),int)
    for sy in range(H):
        for sx in range(W):
            q=bk(b,w16(B+R[A+(((oy+sy)&7)*8+((ox+sx)&7))]*2))
            for y in range(8):
                for x in range(8):
                    for k in range(4): v=R[D+2*R[q+y*8+x]+(k>>1)]; P[sy*16+y*2+(k>>1),sx*16+x*2+(k&1)]=v&15 if k&1 else v>>4
    return P
# known: liquids that hurt keep their own colours (forest 1a6c0, road 1ea80); the bridges stand in the spikes' class but get other colours (test/t_bridge.py)
KNOWN={0x1a6c0,0x1ea80,0x1d000}
if __name__=="__main__":
    rom=open(sys.argv[1],"rb").read(); kl=lambda a:rom[0x20000+0x1800+((a-0x18000)>>4)]&7; C=defaultdict(Counter)
    for t,n,sub in ACTION:
        if sub: continue
        M=region(0,n); T=tileset(0,n); P=props(n); assert P.shape[0]*2==M.shape[0]
        for (y,x),p in np.ndenumerate(P):
            a=bgtile(T,int(M[2*y,2*x]))
            if a: C[a][int(p)]+=1
    f=0; h=0
    for a,c in sorted(C.items()):
        hurt=c[7]+c[11]; h+=bool(hurt)
        if a in KNOWN or 0<hurt<=1: continue      # single ones: at the edge of a map, never seen
        if (kl(a)==5)!=(hurt>0): f+=1; print("%05x"%a,"hurts, but not in the spikes' colours" if hurt else "harmless, but in the spikes' colours",dict(c))
    print("blocks",len(C),"that hurt",h,"wrong",f); print("FAIL" if f or h<15 else "PASS")
