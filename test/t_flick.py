# flicker: flies past everything placed in every stage (both halves) and fights every arena, watching every picture. With the camera at rest, dots
# that change and change back every one, two or four pictures are flicker; reported by the sprites that cover them.
# t_flick.py rom out.png [0|1 = grey machine or colour] [part parts]
import sys; sys.path[:0]=["core","test","tools"]; import t_foes, foes, boss, inspect, route
from t_foes import *
import numpy as np, redraw, zlib
IDX2=dict(IDX)
for a,t in redraw.HERO.items(): IDX2.setdefault(redraw.enc(redraw.hero(t)),a)
for a,t in redraw.EDGE.items(): IDX2.setdefault(redraw.enc(redraw.edge(t)),a)
SRC=inspect.getsource(t_foes.stage); BOOT=boot; START=boss.start
MODEL=1; CUR=None
class Watch:
    def __init__(s,job): s.job=job; s.F=[]; s.found={}; s.n=0
    def see(s,g):
        s.n+=1; io=g.io(); f=np.frombuffer(C_.string_at(L.gb_fb(g.p),160*144*4),np.uint32).reshape(144,160)[:128].copy()
        s.F.append((f,(io[0x42],io[0x43],io[0x40],io[0x47],G(g,0xc364),G(g,0xc362)),g.oam(),(g.rd(0xdf01),g.rd(0xdf02))))
        if len(s.F)<9: return
        s.F=s.F[-17:]; s.four()
        s.F9=s.F; F=s.F; s.F=F[-9:]
        try: s.two(g)
        finally: s.F=F
    def four(s):      # dots that go a a a a b b b b a a a a b b b b (the game turns its drawing order every four pictures)
        if len(s.F)<17 or any(q[1]!=s.F[0][1] for q in s.F[::4]): return
        p=[q[0] for q in s.F]
        if (p[16]==p[12]).all(): return
        m=(p[16]==p[8])&(p[8]==p[0])&(p[12]==p[4])&(p[16]!=p[12])&(p[15]==p[7])&(p[14]==p[6])&(p[13]==p[5])&(p[11]==p[3])&(p[10]==p[2])&(p[9]==p[1])
        for q in range(4): m&=((p[16-q]==p[16])|(p[16-q]==p[12]))
        n=int(m.sum())
        if n<2: return
        a,b=[{(o[i*4+2],o[i*4+3]&0x6f,o[i*4+1],o[i*4]):i for i in range(40) if o[i*4]} for o in (s.F[16][2],s.F[12][2])]
        ys,xs=np.nonzero(m); c=[k for k in a if k in b and ((ys>=k[3]-16)&(ys<k[3]-8)&(xs>=k[2]-8)&(xs<k[2])).any()]
        same=len(c)>1 and [k for k in c]!=sorted(c,key=lambda k:b[k])
        e=s.found.setdefault(("4","order" if same else "other"),[0,None,set(),0]); e[0]+=1
        if n>e[3]: e[3]=n; e[1]=(s.F[16][0],s.F[12][0],(int(xs.mean()),int(ys.mean())))
    def two(s,g):
        if any(q[1]!=s.F[0][1] for q in s.F): return
        p=[q[0] for q in s.F]
        if (p[7]==p[8]).all() and (p[6]==p[7]).all(): return
        a=(p[8]==p[6])&(p[7]==p[5])&(p[8]!=p[7])&(p[4]==p[6])
        b=(p[8]==p[4])&(p[7]==p[3])&(p[6]==p[2])&(p[5]==p[1])&(p[8]!=p[6])&(p[7]!=p[5])&(p[0]==p[4])
        for k,m in (("1",a),("2",b)):
            if m.sum()<2: continue
            if CAUSE: s.cause(g,k,m); continue
            v=[g.vram(0),g.vram(1)]; ys,xs=np.nonzero(m); hit={}
            for o in (s.F[8][2],s.F[7][2],s.F[6][2]):
                for i in range(40):
                    y,x,t,at=o[i*4:i*4+4]; y-=16; x-=8
                    if not(-8<y<128 and -8<x<160): continue
                    n=int(((ys>=y)&(ys<y+8)&(xs>=x)&(xs<x+8)).sum())
                    if n: hit[IDX2.get(v[at>>3&1 if MODEL else 0][t*16:t*16+16],0)&~0xff]=1
            key=(k,tuple(sorted(hit)))
            e=s.found.setdefault(key,[0,None,set(),0]); e[0]+=1
            for h in range(0,24):
                q=0xc200+h*256
                if g.rd(q)&1:
                    sx,sy=G(g,q+6)-G(g,0xc364),G(g,q+3)-G(g,0xc362)
                    if (abs(xs-sx)<20).any() and (abs(ys-sy)<24).any(): e[2].add("%x:%02x/%02x"%(h if h<5 else 5,g.rd(q+9),g.rd(q+14)))
            if int(m.sum())>e[3]: e[3]=int(m.sum()); e[1]=(p[7],p[8] if k=="1" else p[5],(int(xs.mean()),int(ys.mean())))
    def cause(s,g,k,m):      # why each dot changed: swap = both sprites are there all the time and take turns on top; front/back = one sprite changes side; colour = another palette
        i,j=(8,7) if k=="1" else (8,6); v=[g.vram(0),g.vram(1)] if MODEL else [g.vram(0)]*2; ys,xs=np.nonzero(m)
        x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); T=[]
        for q in (i,j):
            L_=[]; o=s.F[q][2]
            for e in range(40):
                y,x,t,at=o[e*4:e*4+4]; y-=16; x-=8
                if y>y1 or y+8<=y0 or x>x1 or x+8<=x0: continue
                d=v[at>>3&1 if MODEL else 0][t*16:t*16+16]
                if any(d): L_.append((t,at,x,y,d))
            T.append(L_)
        key=lambda e:(e[0],e[1]&0x68,e[2],e[3])
        A,B=[{key(e):e for e in q} for q in T]
        def num(e,y,x):
            r_=y-e[3]; c=x-e[2]
            if e[1]&0x40: r_=7-r_
            if not e[1]&0x20: c=7-c
            return (e[4][r_*2]>>c&1)|(e[4][r_*2+1]>>c&1)<<1
        def top(q,y,x):
            for e in q:
                if e[2]<=x<e[2]+8 and e[3]<=y<e[3]+8 and num(e,y,x): return e
        C1={}
        for y,x in list(zip(ys.tolist(),xs.tolist()))[:160]:
            p,q=top(T[0],y,x),top(T[1],y,x); why=None
            if p and q:
                if key(p)==key(q): why="front/back" if (p[1]^q[1])&0x80 else "colour" if p[1]!=q[1] else "behind"
                elif key(p) in B and key(q) in A: why="swap"
                elif (p[1]^q[1])&0x80 and p[4]==q[4]: why="front/back"
                elif p[4]==q[4] and (p[1]^q[1])&7: why="colour"
                elif num(p,y,x)==num(q,y,x) and (p[1]^q[1])&7: why="same grey"
            elif not p and not q: why="background"
            if why: C1.setdefault((why,)+tuple(sorted({"%05x/%d"%(IDX2.get(e[4],0),e[1]&7) for e in (p,q) if e})),[]).append((y,x))
        for c,pts in C1.items():
            e=s.found.setdefault(("c"+k,)+c,[0,None,set(),0]); e[0]+=1
            if len(pts)>e[3]:
                e[3]=len(pts); py,px=pts[0]; e[1]=(s.F[i][0],s.F[j][0],(px,py))
                e[2]={"%02x/%02x"%(g.rd(0xc209+h*256),g.rd(0xc20e+h*256)) for h in range(24) if g.rd(0xc200+h*256)&1 and abs(G(g,0xc206+h*256)-G(g,0xc364)-px)<24 and abs(G(g,0xc203+h*256)-G(g,0xc362)-py)<28}
CAUSE="-c" in sys.argv
raw=GB.run
def run(s,n=1,b=''):
    r=0
    if CUR is None: return raw(s,n,b)
    for _ in range(n):
        r=raw(s,1,b)
        if r: break
        CUR.see(s)
    return r
def work(j):
    global MODEL,CUR
    kind,rom,n,sub,model=j; MODEL=model; CUR=None; GB.run=run
    b0=BOOT
    for m in (t_foes,boss,foes,route): m.boot=lambda r,_=1:b0(r,model)
    t_foes.look=lambda *a:None; w0=t_foes.warp
    if kind: job="%02x.%d"%(n,sub)
    else: job=n
    W=Watch(job)
    def after(f):
        def z(*a,**k):
            global CUR
            CUR=None; r=f(*a,**k); CUR=W; return r
        return z
    if kind:
        src=SRC.replace("warp(g,0,n,0,0)","warp(g,0,n,%d,0)"%sub).replace("openmap(n,0)","openmap(n,%d)"%sub)
        ns=t_foes.__dict__; exec(src,ns); t_foes.path; CUR=W
        try: msg=ns["stage"]((rom,n,0,1))[0]
        except BaseException as e: msg="stopped: %r"%e
    else:
        t_foes.start=after(START); 
        try: t_foes.arena((rom,n)); msg="fought"
        except BaseException as e: msg="stopped: %r"%e
    CUR=None; return job,msg,W.n,W.found
def rgb(f):
    b=f.astype('<u4').tobytes(); return Image.frombytes('RGBX',(160,128),b,'raw','BGRX').convert('RGB')
if __name__=="__main__":
    rom=sys.argv[1]; model=int(sys.argv[3]) if len(sys.argv)>3 else 1; part,parts=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 and sys.argv[4]!="-c" else (0,1)
    J=[(1,rom,n,0,model) for n in(5,4,1,2,3,0,6,8,0xa,0xc,0xd,0xf,0x11)]+[(1,rom,n,1,model) for n in range(6)]+[(0,rom,j,0,model) for j in "19 1a 1b 1c 1d 1e 20 21".split()+["%x.%d"%(n,v) for n in range(0x19,0x1f) for v in range(3)]]
    J=J[part::parts]; ims=[]
    with ProcessPoolExecutor(8) as e: Q=list(e.map(work,J))
    tot=0
    for job,msg,n,F in Q:
        tot+=n; print("##",job,msg[:60],n)
        for k,(c,ex,ob,sz) in sorted(F.items(),key=lambda q:-q[1][0]):
            if k[0]=="4" and c>=4: x,y=ex[2]; ims.extend([("%s 4 %s %d %s"%(job,k[1],c,q),rgb(f).crop((max(0,min(96,x-32)),max(0,min(64,y-32)),max(0,min(96,x-32))+64,max(0,min(64,y-32))+64))) for q,f in(("a",ex[0]),("b",ex[1]))])
            if k[0]=="4": print("   every 4 %s, %5d times, %3d dots"%(k[1],c,sz)); continue
            if CAUSE: print("   %s %-10s %5d times %3d dots %s | %s"%(k[0],k[1],c,sz," ".join(k[2:])," ".join(sorted(ob)))); c>=6 and sz>=2 and k[1]!="behind" and ims.extend([("%s %s %d %s"%(job,k[1],c,q),rgb(f).crop((max(0,min(96,ex[2][0]-32)),max(0,min(64,ex[2][1]-32)),max(0,min(96,ex[2][0]-32))+64,max(0,min(64,ex[2][1]-32))+64))) for q,f in(("a",ex[0]),("b",ex[1]))]); continue
            print("   every %s, %5d times, %3d dots, art %s, objects %s"%(k[0],c,sz," ".join("%05x"%q for q in k[1]) or "BACKGROUND"," ".join(sorted(ob))))
            if c>=4: x,y=ex[2]; X,Y=max(0,min(96,x-32)),max(0,min(64,y-32)); ims+=[("%s %s %d %s"%(job,k[0],c,q),rgb(f).crop((X,Y,X+64,Y+64))) for q,f in(("a",ex[0]),("b",ex[1]))]
    print("pictures watched",tot)
    if ims: sheet(ims,sys.argv[2],16,2)
