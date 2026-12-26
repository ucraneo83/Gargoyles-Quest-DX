# the bosses at the end of the third and the fourth stage: they come by code of their own when he gets there (0:2805, 0:2886), not from the lists of enemies. He flies the
# whole way, fights them from every side; every picture of a boss must have one colour, the same in all, and tiles without fringe. t_endboss.py rom out.png
import sys,ctypes; sys.path[:0]=["core","test","tools"]; import t_fringe as TF; from t_death import *; from sprites import frame,anim
GOAL={0:(0x6b0,0x1e0),2:(0x6c0,0xb8),3:(0x270,0x7a8)}
def walk(g,n,goal,sub):
    O=openmap(n,sub); H,W=O.shape; cell=lambda x,y:(min(H-1,max(0,(y-16)//8)),min(W-1,max(0,(x-8)//8))); s=lambda d:max(-1,min(1,d)); x,y=G(g,0xc206),G(g,0xc203); D=path(O,cell(x,y),None,1)
    c=min(D,key=lambda q:abs(q[0]-cell(*goal)[0])+abs(q[1]-cell(*goal)[1])) if goal else max(D,key=D.get); r=path(O,cell(x,y),c)[0]; m=(g.rd(0xdf01),g.rd(0xdf02)); k=0
    for c in r:
        ty,tx=c[0]*8+20,c[1]*8+12
        while abs(tx-x)>1 or abs(ty-y)>1:
            cx,cy=G(g,0xc364),G(g,0xc362); setp(g,0xc364,cx+s(max(0,min(x-0x58,W*8-160))-cx)); setp(g,0xc362,cy+s(max(0,min(y-0x58,H*8-128))-cy))
            x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1); k+=1
            if (g.rd(0xdf01),g.rd(0xdf02))!=m: return "left at %x,%x"%(x,y)
            if g.rd(0xdf06)&2: return "boss room at %x,%x after %d"%(x,y,k)
    return "arrived %x,%x after %d, of %x,%x"%(x,y,k,W*8,H*8)
def enter(rom,n,m=1):
    if n==3: g=start(rom,"3",m); g.note=walk(g,3,GOAL[3],0); return g
    g=boot(rom,m); warp(g,0,n,0,200); warp(g,0,n,1,0)
    for i in range(280): g.run(1); g.rd(0xc20a) and alive(g)
    g.note=walk(g,n,None,1); return g
def one(a):
    rom,n=a; g=enter(rom,n); I=[]; S={}; pal={}; poses=set()
    for z in range(700):
        if g.rd(0xdf01)&3!=2: break
        b=""
        if z>45 and g.rd(0xc700)&1:
            bx,by=G(g,0xc706),G(g,0xc703); x,y=G(g,0xc206),G(g,0xc203); tx=max(24,bx+(-52,52,-30,60)[z//80%4]); ty=max(24,by+(0,-20,16)[z//110%3]); s=lambda d:max(-3,min(3,d))
            for q in range(2): x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); b="right" if bx>x else "left"
            if z%16<4: b+="+b"
        g.run(2,b); alive(g); TF.rec(g,S,"boss")
        if g.rd(0xc700)&1 and g.rd(0xc70e) in(0x61,0x62,0x63,0x6c,0x6d):
            k=(g.rd(0xc70e),g.rd(0xc710)); w=ctypes.string_at(L.gb_wram(g.p),0x8000)[0x2000:0x2100]; v=g.vram(0); poses.add(k)
            for q in frame(anim(k[0])[k[1]]):
                if any(v[q[2]*16:q[2]*16+16]): pal.setdefault(w[q[2]]&7,set()).add("%02x.%d"%k)
        if z in(60,90,110,150,200): I.append(("stage %d, %d"%(n+1,z),g.img()))
    return n,g.note,sorted(poses),{k:sorted(v) for k,v in pal.items()},sorted(S.get("with",())),I
def breager(rom):       # the last boss: head and arms are sprites, his body stands on the background: all of it in the palette of its tiles (his right thigh was green until build 14)
    g=start(rom,"21"); C={}; I=[]; from gqmap import R; A={R[a:a+16]:a for a in range(0x1ce00,0x1d000,16) if any(R[a:a+16])}
    for z in range(60):
        g.run(8); alive(g); v,w,io=g.vram(0),g.vram(1),g.io(); M=0x1c00 if io[0x40]&8 else 0x1800
        for m in range(M,M+0x400):
            t=v[m]; a=A.get(bytes(v[(t if t>=128 else 256+t)*16:][:16]))
            if a: C.setdefault(w[m]&7,set()).add("%05x"%a)
        if z==20: I.append(("Breager",g.img()))
    return {k:sorted(x) for k,x in C.items()},I
if __name__=="__main__":
    with ProcessPoolExecutor(2) as e: Q=list(e.map(one,[(sys.argv[1],2),(sys.argv[1],3)]))
    f=0
    for n,note,poses,pal,W,I in Q: ok=len(poses)>=2 and len(pal)==1 and not W; f+=not ok; print("stage",n+1,note,"pictures",["%02x.%d"%k for k in poses],"palettes",pal,"tiles with fringe",len(W),"ok" if ok else "***")
    C,I=breager(sys.argv[1]); ok=len(C)==1 and sum(map(len,C.values()))>12; f+=not ok; print("Breager's body",{k:len(x) if k==2 else x for k,x in C.items()},"ok" if ok else "***")
    sheet(sum([q[5] for q in Q],[])+I,sys.argv[2],5); print("FAIL" if f else "PASS")
