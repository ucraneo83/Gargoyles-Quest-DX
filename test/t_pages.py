# story, title and ending pages: every visible background cell must have the palette of its tile, in whichever map is shown. t_pages.py rom
import sys; sys.path[:0]=["core","test","tools"]; from gb import *; from warp import *; import ctypes
from concurrent.futures import ProcessPoolExecutor
def wrong(g):
    v0,v1,io=g.vram(0),g.vram(1),g.io(); b=ctypes.string_at(L.gb_wram(g.p),0x8000)[0x2100:0x2200]
    if not io[0x40]&0x80 or g.rd(0xc669)==0 or g.rd(0xff92): return 0
    M=0x1c00 if io[0x40]&8 else 0x1800; x0,y0=io[0x43]>>3,io[0x42]>>3
    return sum(v1[m]!=b[v0[m]] for y in range(18) for x in range(20) for m in [M+((y0+y)&31)*32+((x0+x)&31)] if not(M==0x1c00 and v0[m]<128))
def one(a):
    rom,k=a
    if k==0: g=GB(rom,1); N=2600
    else: g=boot(rom,1); g.brk(-1); sp=g.reg("sp"); g.wr(0xdf39,k); g.wr(sp,0x85); g.wr(sp+1,1); L.gb_setpc(g.p,0xed); N=2600
    e=n=0
    for f in range(0,N,4): g.run(4); w=wrong(g); e+=w; n+=1
    return ("story and title","ending","ending 2")[k],n,e,g.bad()
if __name__=="__main__":
    with ProcessPoolExecutor(3) as e: Q=list(e.map(one,[(sys.argv[1],k) for k in range(3)]))
    for q in Q: print("%-16s screens %d wrong cells %d bad writes %s"%q)
    print("FAIL" if any(q[2] or any(q[3][:2]) or q[3][3] for q in Q) else "PASS")
