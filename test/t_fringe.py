# the light fringe round the characters (tools/fringe.py), in play: flies past every enemy, fights in every arena, walks through every town. Every tile of every
# character on the screen must be the one without fringe, and no pose may show a fringe that is not known. Fails on build 14.
# And no dot inside the black outline may be missing: fails on builds 15 to 19.
# t_fringe.py rom [out.pkl]: with a file name the poses are written there, for tools/fringe.py
import sys,pickle; sys.path[:0]=["core","test","tools"]; import t_foes as T; from t_foes import *; from gqmap import TOWNS
import boss, fringe as FR
def masks(f):       # as they stand in the rom under test: bank 11
    d=open(f,"rb").read(); M,D={},{}
    for i in range(2048):
        n=d[0x2d800+i]
        if n and not 0x7c<=n<0x80: p=0x2d7f0+2*(i>>8); q=0x28000+d[p]+256*d[p+1]+8*((n&127)-1); (D if n>127 else M)[0x18000+16*i]=d[q:q+8]
    return M,D
M,D=masks(sys.argv[1]); ORG={}        # content -> (address, still with its fringe?)
for a in range(0x18000,0x20000,16):
    b=R[a:a+16]; m=a in M or a in D; c=FR.shown(a,M,D)
    if m: ORG.setdefault(c,(a,0)); ORG[b]=(a,1)
    else: ORG.setdefault(b,(a,0))
MOST=12; MIN=130      # a pose seen in less than three looks: an object that has just taken another shape and still waits for its tiles
def rec(g,S,job,town=0):
    S.setdefault("times",{})
    v0=None
    for h in range(0 if town else 5,24):
        p=0xc200+h*256
        if not g.rd(p)&1: continue
        t,a,f=g.rd(p+9),g.rd(p+14),g.rd(p+16)
        if town and h==0: t=0xff
        if not a: continue
        if (town,t,a,f,job) in S: S["times"][(town,t,a,f)]=S["times"].get((town,t,a,f),0)+1; continue
        sx,sy=G(g,p+6)-G(g,0xc364),G(g,p+3)-G(g,0xc362)
        if not(-8<sx<168 and -16<sy<160): continue
        try: fr=frame(anim(a)[f])
        except Exception: continue
        if len(fr)>40: continue
        if v0 is None: v0=g.vram(0)
        c=[bytes(v0[q[2]*16:q[2]*16+16]) for q in fr]
        if any(x not in ORG and x!=bytes(16) for x in c): S["unknown"]=S.get("unknown",0)+1; continue
        ad=[ORG.get(x,(0,0))[0] if x!=bytes(16) else 0 for x in c]
        for x in c:
            if ORG.get(x,(0,0))[1]: S.setdefault("with",set()).add((job,"%02x"%t,"%05x"%ORG[x][0]))
        S[(town,t,a,f,job)]=[(q[0],q[1],x,q[3]&0x60) for q,x in zip(fr,ad)]
def look(g,S,job): S["n"]=S.get("n",0)+1; rec(g,S,job)
def towns(a):
    rom,(t,n,sub)=a; S={}; g=boot(rom,1); warp(g,t,n,sub,200); s=g.save(); H=[h for h in range(5,24) if g.rd(0xc200+h*256)&1]
    for b in("down","up","left","right"):
        for z in range(24): g.run(2,b); rec(g,S,"t%02x"%n,1)
    for h in H:
        for dx,dy,b in((0,-16,"up"),(16,0,"right"),(0,16,"down"),(-16,0,"left")):
            g.load(s); p=0xc200+h*256; g.run(6,b)
            for z in range(84):
                setp(g,p+6,G(g,0xc206)+dx); setp(g,p+3,G(g,0xc203)+dy); g.run(1,"a" if z in(20,21,22,40,41,42) else ""); z>8 and z%2 and rec(g,S,"t%02x"%n,1)
    return n,S,set()
def do(j): T.look=look; return stage(j[1]) if j[0]==1 else towns(j[1]) if j[0]==2 else arena(j[1])
if __name__=="__main__":
    rom=sys.argv[1]; J=[(1,(rom,n,0,1)) for n in(4,1,2,3,0,5,6,8,0xa,0xc,0xd,0xf,0x11)]+[(0,(rom,j)) for j in "19 1a 1b 1c 1d 1e 20 21".split()+["%x.%d"%(n,v) for n in range(0x19,0x1f) for v in range(3)]]+[(2,(rom,x)) for x in TOWNS]
    A={}; unk=0; W=set(); T_={}
    with ProcessPoolExecutor(3) as e:
        import time; t0=time.time()
        for j,r in zip(J,e.map(do,J)):
            S=r[1]; unk+=S.pop("unknown",0); W|=S.pop("with",set()); [T_.__setitem__(k,T_.get(k,0)+n) for k,n in S.pop("times",{}).items()]; [A.__setitem__(k,v) for k,v in S.items() if isinstance(k,tuple)]
    if len(sys.argv)>2: pickle.dump(A,open(sys.argv[2],"wb"))
    P={tuple(v):k for k,v in A.items()}; left=0
    for ps,k in P.items():
        if any(l<=p[2]<h for p in ps for l,h in FR.KEEPA) or k[2] in FR.KEEP or (k[1],k[2],k[4]) in FR.HALF: continue
        g,o=FR.compose(ps); H0=FR.fringe(g)
        if k[1] in FR.WHOLE or FR.alone(g,H0): continue
        FR.limbs(H0,k[2])
        small={q for c in FR.pieces(g,o,{}) if len(c)<4 for q in c}; n=g.copy(); [n.__setitem__(q,0) for q,(a,y,x) in o.items() if FR.gone(M,a,y,x)]; E=FR.flood(n==0,(0,0))
        new=[c for c in FR.pieces(g,o,M) if len(c)<4 and not set(c)<=small and any(E[y+a,x+b] for y,x in c for a,b in FR.N4)]      # what black shuts in on all sides is no loose bit but the body's
        if len(new)>2 and k[2] not in FR.BITS|FR.FEET|FR.ARM and T_.get(k[:4],0)>=3: left+=1; print("%d loose bits: %d%02x a%02x.%d %s"%(len(new),*k))
        for q,(a,y,x) in o.items():
            if k[1] in FR.WHOLE: break
            if a in M and not M[a][y]&(0x80>>x): g[q]=0
        n=int((H0&(g>0)).sum())
        if n>MOST and T_.get(k[:4],0)>=3: left+=1; print("a fringe of %d dots stays: %d%02x a%02x.%d %s"%(n,*k))
    Q={}; [Q.setdefault(tuple(v),[]).append(k) for k,v in A.items() if T_.get(k[:4],0)>=3]; hole=FR.inside(Q,M); left+=len(hole)
    if hole: print("dots missing inside the outline:",len(hole),sorted(("%05x"%z[0],*z[1:]) for z in hole)[:6])
    print("places",len(J),"records",len(A),"poses",len(P),"types",len({k[:2] for k in A}),"unknown tiles",unk,"| tiles shown with their fringe",len(W),sorted(W)[:8]); print("FAIL" if W or left or len(P)<MIN else "PASS")
