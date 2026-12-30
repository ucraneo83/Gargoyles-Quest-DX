# the fire in the windows: all four pictures come in turn, each whole within its 8 frames, in both stages; nothing moves elsewhere. t_fire.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; from gb import *; from warp import *; from gqmap import tileset; import redraw
F=redraw.fire(); PIC=[F[i*64:i*64+64] for i in range(4)]; bad=0; ims=[]
for n,sub in((0,0),(0,1),(5,0),(2,0),(1,0)):
    g=boot(sys.argv[1],1); warp(g,0,n,sub,0); b0=g.bad(); g.run(400); w=0x168 if n==0 else 0x178; seen=[]; mixed=0; run=0; mode=(g.rd(0xdf01),g.rd(0xff8b)); left=0
    for f in range(1200):
        g.wr(0xdf15,3); g.wr(0xc20a,3); g.run(1,"right" if f%90<20 else "left" if 40<f%90<61 else "a" if f%90<30 else "")
        if (g.rd(0xdf01),g.rd(0xff8b))!=mode or g.rd(0xc669) in(0,4,0x18,8): left=f; break
        v=g.vram(1)[w*16:w*16+64]; k=PIC.index(v) if v in PIC else -1
        if k<0: run+=1; mixed=max(mixed,run)
        else: run=0; (not seen or seen[-1]!=k) and seen.append(k)
        if sub==0 and n==0 and 30<=f<62 and f%8==5: ims.append(("%d"%f,g.img()))
    order=all((b-a)%4==1 for a,b in zip(seen,seen[1:])); fire=n in(0,5); b=[x-y for x,y in zip(g.bad(),b0)]
    ok=(order and len(seen)>=f//8-3 and f>300 and mixed<=4 if fire else not seen) and not any(b[:2]); bad+=not ok
    print("stage %02x.%d pictures %d in order %s, at most %d frames half drawn, watched %d frames, bad writes %s %s"%(n,sub,len(seen),order,mixed,f+1,b,"ok" if ok else "WRONG"))
# while READY stands the fire gets little time (three of its four tiles stand still), but no quarter of a window may be empty: a test build of 26 left
# the second tile unwritten until READY was gone
for n in(0,5):
    g=boot(sys.argv[1],1); warp(g,0,n,0,0); w=0x168 if n==0 else 0x178; empty=0
    for f in range(200):
        g.run(1); v=g.vram(1)[w*16:w*16+64]
        if f>=100: empty+=sum(not any(v[i:i+16]) for i in(0,16,32,48))
    bad+=bool(empty); print("stage %02x while READY stands: empty quarters of the window in 100 pictures: %d %s"%(n,empty,"WRONG" if empty else "ok"))
sheet(ims,sys.argv[2],4,2); print("FAIL" if bad else "PASS")
