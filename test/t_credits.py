# the names in the ending: every letter in the box under the pictures is a letter, in the colours of the text, in all of them (FIREBRAND's D and E were bits of the stone bridge from
# build 16 to 21), and on the grey machine the box is the original's. t_credits.py rom [out.png]
import sys; sys.path[:0]=["core","test","tools"]; from boss import *
NAMES=("ZUNDO DRUER","BELLZEMOS","ZAKKUDRUZER","RUSHIFELL","KING BREAGER","FIREBRAND")
def film(rom,m):
    g=start(rom,"21",m); g.brk(-1); g.run(30); [g.wr(0xc200+q*256,0) for q in range(5,24)]; L.gb_setpc(g.p,0x3466); O=[]; last=None; same=0
    for z in range(0,9800,10):
        g.run(10); io=g.io()
        if z<300 or not(io[0x40]&0x20) or io[0x4a]>=130: last=None; continue
        v0,v1=g.vram(0),g.vram(1); R=[0x1c00+32*y+x for y in range(1,5) for x in range(1,19)]; t=tuple(v0[r] for r in R); same=same+1 if t==last else 0; last=t
        if same==8 and len(set(t))>3: O.append((z,t,[(v0[r],v1[r]) for r in R if v0[r] not in(0xc0,0) and v1[r]],[bytes(v0[16*k:16*k+16]) for k in t],g.img()))
    return O
if __name__=="__main__":
    with ProcessPoolExecutor(3) as e: A,B,C_=[f.result() for f in [e.submit(film,"roms/gq1.gb",0),e.submit(film,sys.argv[1],0),e.submit(film,sys.argv[1],1)]]
    bad=[]; print("names",len(A),len(B),len(C_))
    if not len(A)==len(B)==len(C_) or len(A)<len(NAMES): bad.append("number of names")
    for a,b,c in zip(A,B,C_):
        if a[3]!=b[3]: bad.append("grey: other letters at %d"%a[0])
        if a[3]!=c[3]: bad.append("colour: other letters at %d"%c[0])
        if c[2]: bad.append("at %d not in the text's colours or not the letter: %s"%(c[0],[(hex(t),v) for t,v in c[2]]))
    for b in bad: print(b)
    if len(sys.argv)>2: sheet([(str(c[0]),c[4]) for c in C_],sys.argv[2],3,2)
    print("FAIL" if bad else "PASS")
