# nothing of the picture may be lost in its ground: sprites that the grey machine shows (two shades or more from what is behind) and that in colour have the very colour
# of what is behind them. Stages and arenas flown and fought, towns walked with the menus opened, pause, password screen, ending. t_ink.py rom out.png
import sys,random; sys.path[:0]=["core","test","tools"]; import t_flick as F; from t_flick import *; from gqmap import TOWNS
import redraw; OWN={n:t for (t,w),(n,k) in redraw.ALT.items() if k==9}      # Firebrand's tiles that differ by the pose are shown under spare numbers of video bank 1 (src/pose.asm): number -> his tile,
from gqmap import R as ROM_      # and his tiles that are black all over in the chosen drawing (four dots of his outline, flying: light in the original, lost before a black ground by choice)
BLACK={t:bytes(ROM_[0x1c000+16*(t-0x40):][:16]) for t,l in redraw.DRAW.items() if all((d<=1).all() for _,d in l)}
def check(g):                                                              # which the grey machine shows there
    io=g.io(); out=[]
    if not io[0x40]&0x80 or not io[0x40]&2 or g.rd(0xc669)!=0x6c: return out
    v=(g.vram(0),g.vram(1)); bp=g.pal(0); op=g.pal(1); o=g.oam(); col=lambda p,k,n:p[k*8+n*2]|p[k*8+n*2+1]<<8; ob=(g.rd(0xc66a),g.rd(0xc66b)); wy,wx=io[0x4a],io[0x4b]-7
    def bg(x,y):
        if io[0x40]&0x20 and y>=wy and x>=wx: m=(0x1c00 if io[0x40]&0x40 else 0x1800); X,Y=x-wx,y-wy
        else: m=(0x1c00 if io[0x40]&8 else 0x1800); X,Y=(x+io[0x43])&255,(y+io[0x42])&255
        m+=(Y>>3)*32+(X>>3); t,at=v[0][m],v[1][m]; a=(t*16 if t>=128 or io[0x40]&16 else 0x1000+t*16)+(Y&7)*2; d=v[at>>3&1]; b=7-(X&7); return (d[a]>>b&1)|(d[a+1]>>b&1)<<1,at&7
    for i in range(40):
        y,x,t,at=o[i*4:i*4+4]; y-=16; x-=8
        if not(0<=y<=136 and 0<=x<=152) or at&0x80: continue
        t0=OWN.get(t,t) if at&15==9 else t; d=v[at>>3&1][t*16:t*16+16]; d0=v[0][t0*16:t0*16+16]; n=lost=was=0
        if at&7==1 and BLACK.get(t0)==bytes(d0): continue
        for r in range(8):
            R_=7-r if at&0x40 else r
            for c in range(8):
                b=c if at&0x20 else 7-c; k=(d0[R_*2]>>b&1)|(d0[R_*2+1]>>b&1)<<1
                if not k: continue
                q,p=bg(x+c,y+r); n+=1; s1=ob[at>>4&1]>>2*k&3; s2=0x6c>>2*q&3; was+=abs(s1-s2)>=2
                kc=(d[R_*2]>>b&1)|(d[R_*2+1]>>b&1)<<1; lost+=(not kc) or col(op,at&7,kc)==col(bp,p,q)
        if n>=4 and was>=n*.7 and lost>=n*.95: out.append((IDX2.get(bytes(d0),0) if t<0xc0 else 0,t,at&15,x,y))
    return out
class Ink(F.Watch):
    def __init__(s,job): super().__init__(job); s.bad={}
    def see(s,g):
        s.n+=1
        if s.n%24==0:
            for a,t,at,x,y in check(g): e=s.bad.setdefault((a,t,at),[0,None]); e[0]+=1; e[1]=e[1] or (s.job,g.img(),x,y)
def fly(j):
    box=[]
    class I2(Ink):
        def __init__(s,job): super().__init__(job); box.append(s)
    F.Watch=I2; r=F.work(j); return r[0],box[0].n,box[0].bad
def walk(a):
    rom,(t,n,sub)=a; F.CUR=None; F.MODEL=1; g=BOOT(rom,1); W=Ink("%d:%02x"%(t,n)); r=random.Random(n)
    warp(g,t,n,sub,150)
    for x,v in ((0x16,3),(0x17,n*7&255),(0x18,3),(0x19,7),(0x1a,1),(0x14,3)): g.wr(0xdf00+x,v)
    m=(g.rd(0xdf01),g.rd(0xdf03))
    for z in range(16):
        S=[(r.choice(["up","down","left","right"]),40),("",4),("a",4),("",40)]+[("down",4),("",10)]*(z%4)+[("a",4),("",70),("a",4),("",50),("right",4),("",20),("b",4),("",30),("b",4),("",20)]
        for b,c in S:
            for q in range(c):
                F.raw(g,1,b); W.see(g)
        if (g.rd(0xdf01),g.rd(0xdf03))!=m and z<12: warp(g,t,n,sub,150)
    return W.job,W.n,W.bad
def misc(a):
    rom,k=a; F.CUR=None; F.MODEL=1; W=Ink(k)
    if k[:5]=="pause":
        g=START(rom,k[5:]); 
        for x,v in ((0x16,3),(0x17,0xff),(0x18,3),(0x19,7),(0x1a,1),(0x14,3)): g.wr(0xdf00+x,v)
        S=[("start",4),("",70),("right",4),("",20),("a",4),("",20),("start",4),("",60),("select",4),("",60)]*4
    elif k=="ending": g=START(rom,"21"); g.brk(-1); [g.wr(0xc200+q*256,0) for q in range(5,24)]; L.gb_setpc(g.p,0x3466); S=[("",9800)]
    elif k=="defeat":      # the last life lost: GAME OVER, READY, and the talk that follows, whose arrow was black until build 14
        g=BOOT(rom,1); warp(g,1,0,0,200); g.brk(-1); g.wr(0xdf02,0); g.wr(0xdf01,2); L.gb_setpc(g.p,0x570); g.run(400); g.wr(0xdf04,0); g.wr(0xdf17,0); g.wr(0xc3c5,1); g.wr(0x3000,1); g.brk(-1); L.gb_setpc(g.p,0x2558); S=[("",300)]+[("a",3),("",37)]*50
    else: g=GB(rom,1); S=[("",700),("start",5),("",200),("down",5),("",20),("start",5),("",170)]+[(b,5) if i%2==0 else ("",12) for i in range(80) for b in [["right","","a","","down","","a","","left","","down","","right","",'a',""][i%16]]]
    for b,c in S:
        for q in range(c): alive(g) if k[:5]=="pause" else 0; F.raw(g,1,b); W.see(g)
    return k,W.n,W.bad
if __name__=="__main__":
    rom=sys.argv[1]; what=sys.argv[3] if len(sys.argv)>3 else "all"
    A=[(misc,(rom,k)) for k in("ending","password","defeat","pause0","pause1","pause2","pause5")]+[(walk,(rom,x)) for x in TOWNS]
    if what=="all": A+=[(fly,(1,rom,n,0,1)) for n in(5,4,1,2,3,0,6,8,0xa,0xc,0xd,0xf,0x11)]+[(fly,(0,rom,j,0,1)) for j in "19 1a 1b 1c 1d 1e 20 21".split()+["%x.%d"%(n,v) for n in range(0x19,0x1f) for v in range(3)]]
    with ProcessPoolExecutor(8) as e: Q=[x.result() for x in [e.submit(f,a) for f,a in A]]
    FINE={(0x1b4f0,4),(0x1b5c0,4),(0x1c700,1),(0x1aab0,2)}      # black fill inside a creature, on black
    T={}; n=0
    for job,k,b in Q:
        n+=k
        for q,(c,ex) in b.items():
            if (q[0],q[2]) in FINE or q[1:]==(0xc8,8): continue      # c8: READY blinking
            e=T.setdefault(q,[0,ex,set()]); e[0]+=c; e[2].add(job)
    print("pictures",n,"looked at every 24th"); I=[]
    for q,(c,ex,js) in sorted(T.items(),key=lambda z:-z[1][0]): print("LOST tile %02x (%05x) attr %x: %d times, in %s"%(q[1],q[0],q[2],c," ".join(sorted(js))[:80])); I.append(("%02x %05x %s"%(q[1],q[0],ex[0]),ex[1]))
    I and sheet(I[:48],sys.argv[2],8); print("FAIL" if T else "PASS")
