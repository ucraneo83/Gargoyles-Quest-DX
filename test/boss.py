# fights in play: boss.py rom out.png scale job... ; job = 1e fixed fight, 1e.1 random encounter line-up 1, 1@1f0,b0 fly to x,y of stage 1 first
# Firebrand is kept alive and fights at random. Prints the object types seen.
import sys,random; sys.path[:0]=["core","test","tools"]; from gb import *; from warp import *
from concurrent.futures import ProcessPoolExecutor
N=8
def alive(g): g.wr(0xdf15,3); g.wr(0xc20a,3)
def start(rom,job,model=1):
    a,_,pos=job.partition("@"); n,_,v=a.partition("."); n=int(n,16); g=boot(rom,model)
    warp(g,0,n,0,0); g.wr(0xdf2d,0 if v else 1)
    if v:
        g.brk(0x1e4b)
        for i in range(200):
            if g.run(1): break
        else: raise SystemExit("no list")
        g.wr(0xdf0b,int(v)+1); g.brk(-1)
    for i in range(260): g.run(1); g.rd(0xc20a) and alive(g)
    if pos:
        X,Y=[int(q,16) for q in pos.split(",")]
        for i in range(1500):
            x=g.rd(0xc206)|g.rd(0xc207)<<8; y=g.rd(0xc203)|g.rd(0xc204)<<8; s=lambda d:max(-2,min(2,d))
            if abs(X-x)<3 and abs(Y-y)<3: break
            x+=s(X-x); y+=s(Y-y); g.wr(0xc206,x&255); g.wr(0xc207,x>>8); g.wr(0xc203,y&255); g.wr(0xc204,y>>8); alive(g); g.run(1)
    return g
def one(a):
    rom,job,steps,seed=a; g=start(rom,job); sc=(g.rd(0xdf01),g.rd(0xdf02)); r=random.Random(seed); ims=[]; T={}; end=""
    for z in range(steps):
        if (g.rd(0xdf01),g.rd(0xdf02))!=sc: end="left at %d"%z; break
        for q in range(5):
            if q==0: b=r.choice(["right","right+a","b","left","a","","b","up","left+a"])
            g.run(1,b); alive(g)
        for h in range(5,24):
            p=0xc200+h*256
            if g.rd(p)&1: T.setdefault("%02x"%g.rd(p+9),set()).add("%02x"%g.rd(p+14))
        if z%(steps//N)==0: ims.append((job+" %d"%z,g.img()))
    while len(ims)<N: ims.append((job+" "+end,ims[-1][1] if ims else g.img()))
    return ims[:N],job,sc,end,{k:" ".join(sorted(v)) for k,v in T.items()},g.bad()
if __name__=="__main__":
    with ProcessPoolExecutor(8) as e: R=list(e.map(one,[(sys.argv[1],s,240,1) for s in sys.argv[4:]]))
    for x in R: print(*x[1:])
    sheet(sum([x[0] for x in R],[]),sys.argv[2],N,int(sys.argv[3]))
