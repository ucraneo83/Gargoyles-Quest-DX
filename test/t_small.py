# The small Firebrand beside the lives in the pause panel: his body coloured, his lines black (until build 20 the other way round: he looked broken). Every stage, dot by dot in the picture
# itself, before and after the panel is closed and opened again; on the grey machine he is the original's. t_small.py rom [out.png]
import sys; sys.path[:0]=["core","test","tools"]; from warp import *; import numpy as np; from concurrent.futures import ProcessPoolExecutor
WANT="""................
...2...12...2...
....1.2312.1....
......1311......
...1.121121.1...
...3.312213.3...
...22.3113.22...
.21..1.22.1..12.
.131.213112.131.
.32.3.2312.3.23.
.1..1.2112.1..1.
.31.23.22.32.13.
.12..23..32..21.
...3.121121.3...
....132..231....
................""".split()
PLACES=[(0,n,0) for n in range(0x15)]
def panel(g):
    for t in range(4):
        g.run(3,"start"); g.run(80)
        if g.io()[0x4a]<120: return True
def look(rom,md,p):
    g=boot(rom,md); warp(g,*p,170); g.wr(0xdf17,9); O=[]
    for k in range(2):
        if not panel(g): break
        O.append(np.asarray(g.img()).astype(int)[120:136,112:128]); im=g.img(); g.run(3,"start"); g.run(60)
    return (O,im) if O else (O,None)
def job(p):
    rom=sys.argv[1]; bad=[]; O,im=look(rom,1,p); W=np.array([[".123".index(c) for c in r] for r in WANT])
    if len(O)<2: return p,["the panel did not open (%d)"%len(O)],None
    for f in O:
        c=f[...,0]<<16|f[...,1]<<8|f[...,2]; pal=[set(c[W==v].tolist()) for v in range(4)]
        if any(len(s)!=1 for s in pal): bad.append("dots of another colour"); continue
        k=[s.pop() for s in pal]
        if len(set(k))!=4 or k[0]!=0: bad.append("colours %s"%[hex(v) for v in k])
        r=[v>>16 for v in k]
        if not r[0]<r[2]<r[1]<r[3]: bad.append("order of the reds")
    if p[1]<2:
        A,_=look("roms/gq1.gb",0,p); B,_=look(rom,0,p)
        if len(A)!=2 or len(B)!=2 or any((a!=b).any() for a,b in zip(A,B)): bad.append("grey: not the original")
    return p,bad,im
if __name__=="__main__":
    with ProcessPoolExecutor(3) as e: Q=list(e.map(job,PLACES))
    for p,b,_ in Q: print("%d:%02x"%p[:2],b or "ok")
    if len(sys.argv)>2: sheet([("%02x"%p[1],i) for p,_,i in Q if i],sys.argv[2],7)
    print("FAIL" if any(b for _,b,_ in Q) else "PASS")
