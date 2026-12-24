# every boss killed by Firebrand's shots (strength set to 1 first), in the original and in the colour game, step for step: t_death.py rom out.png [job...]
# all values are written at the end of the game's own frame, so both run alike. Films the death; fails on poses with mixed palettes, wrong
# background cells, forbidden video writes, a camera that jumps, or a boss that cannot be killed. (No step by step comparison: the game's
# random numbers follow the processor clock, which is double in colour.)
import sys; sys.path[:0]=["core","test","tools"]; from t_foes import *; import foes
BOSS={"1c":(0x4c,),"1d":(0x4a,),"1e":(0x4f,),"20":(0x2e,),"21":(0x40,),"1b":(0x24,),"1c.0":(0x48,),"1a":(0x27,),"1a.1":(0x2f,),"1e.2":(0x32,),"1c.2":(0x2c,),"1:49:1c,33":(0x49,),"3:32+33+33+33:25":(0x32,),"king":(0x45,)}
def objs(g): return [(0xc200+h*256,g.rd(0xc209+h*256)) for h in range(5,24) if g.rd(0xc200+h*256)&1]
def king(rom,m):        # stage 4 from its second half, through the passages, over the marker that loads him, to his throne
    g=boot(rom,m); warp(g,0,4,1,0)
    for i in range(280): g.run(1); g.rd(0xc20a) and alive(g)
    x,y=G(g,0xc206),G(g,0xc203); O=openmap(4,1); cell=lambda x,y:((y-16)//8,(x-8)//8); r=[]; p0=cell(x,y); s=lambda d:max(-1,min(1,d)); done=0
    for w in ((0x568,0x2c0),(0x5a4,0x2c4),(0x630,0x2a0),(0x650,0x290)): q=path(O,p0,cell(*w))[0]; r+=q; p0=cell(*w)
    for c in r:
        ty,tx=c[0]*8+20,c[1]*8+12
        while abs(tx-x)>1 or abs(ty-y)>1:
            if x>=0x5c0 and not done: done=1; foes.put(g,[0x10,0x18,0,0,0,0,0,6,0,0],6,0x0b,x,y)
            cx,cy=G(g,0xc364),G(g,0xc362); setp(g,0xc364,cx+s(max(0,min(x-0x40,O.shape[1]*8-160))-cx)); setp(g,0xc362,cy+s(max(0,min(y-0x40,O.shape[0]*8-128))-cy))
            x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1)
    return g
def room(rom,job,m):
    if job=="king": return king(rom,m)
    if ":" not in job: return start(rom,job,m)
    n,t,l=job.split(":"); g=start(rom,n,m); E=[]
    for i in range(0x20,0x100):
        r=[g.rd(0xca00+i+p*256) for p in range(10)]
        if r[0]==0xff: break
        E.append(r)
    clear=lambda:[g.wr(0xc200+h*256,0) for h in range(5,24)]; clear()
    for p in l.split(","): foes.put(g,[0x10,0x18,0,0,0,0,0,6,0,0],6,int(p,16),G(g,0xc206)+8,G(g,0xc203)); [(alive(g),g.run(1)) for _ in range(90)]; clear()
    ts=[int(q,16) for q in t.split("+")]; B=[r for r in E if r[7] in ts][:len(ts)]; b=B[0]; w=lambda r,i:r[i]|r[i+1]<<8
    g.wr(0xdf06,g.rd(0xdf06)|2)     # the boss room is closed: they wait for this
    for r in B: foes.put(g,r,r[7],r[8],G(g,0xc206)+0x40+w(r,4)-w(b,4),G(g,0xc203)-0x18+w(r,2)-w(b,2))
    return g
def kill(a):
    rom,job,m=a; d=open(rom,"rb").read(); H=0x94 if m==0 else d.index(bytes.fromhex("afea67c276c9"),0x9c2)+4
    g=room(rom,job,m); ids=BOSS[job]; g.brk(H); S={}; ims=[]; tr=[]; mode=(g.rd(0xdf01),g.rd(0xdf02)); gone=0; spot=(80,70); n=0; hp0=0; hold=None; left=0
    big=any(t in ids for t in(0x40,0x45,0x49)); bg=0
    while n<2000 and not(gone and n>gone+(640 if big else 90)):
        O=[(p,t) for p,t in objs(g) if t in ids]; b=""; cam=(G(g,0xc364),G(g,0xc362)); now=(g.rd(0xdf01),g.rd(0xdf02))
        if now!=mode: left=left or n
        dying=O and g.rd(O[0][0]+12)>=4 and big
        if O and not dying and not gone and not left:
            p,t=O[0]; hp0=hp0 or g.rd(p+10)
            if n>60 and g.rd(p+10)>1: g.wr(p+10,1)
            bx,by=G(g,p+6),G(g,p+3); sx,sy=bx-cam[0],by-cam[1]; spot=(sx,sy); side=-1 if sx>80 else 1; dist=(0x38,0x20,0x50)[n//300%3]
            hold=(max(cam[0]+24,min(cam[0]+148,bx+side*dist)),max(cam[1]+0x28,min(cam[1]+0x78,by))); b=("right" if side<0 else "left")+("+b" if n%12<4 else "")
            if n>60:
                for h in range(4):
                    q=0xc300+h*256
                    if g.rd(q)&1: setp(g,q+6,bx+((n//12)%7-3)*8); setp(g,q+3,by+((n//84)%9-4)*8)
        elif n>60 and not gone: gone=n
        if hold and not left: setp(g,0xc206,hold[0]); setp(g,0xc203,hold[1])
        alive(g); g.run(8,b); n+=1; tr.append((cam,g.io()[0x42],g.io()[0x43],len(O)))
        if m: n%2 or look2(g,S,job)
        if n>60 and n%2==0: X,Y=max(0,min(80,spot[0]-48)),max(0,min(56,spot[1]-52)); ims.append((n,g.img() if big else g.img().crop((X,Y,X+80,Y+88))))
    ims=[i for i in ims if gone and i[0]>gone-5]; st=20 if big else 1
    bad=[(k_,v[1],v[2]) for k_,v in S.items() if isinstance(k_,tuple) and len(v[1])>1]
    return job,hp0,gone,left,bad,S.get("cells",0),g.bad(),tr,[("%s %d"%(job[:6],i),im) for i,im in ims[::st]][:16]
def look2(g,S,job):         # as look(), without running on
    r=g.run; g.run=lambda *a:0; look(g,S,job); g.run=r
if __name__=="__main__":
    J=sys.argv[3:] or list(BOSS); rom=sys.argv[1]
    with ProcessPoolExecutor(8) as e: Q=list(e.map(kill,[(rom,j,1) for j in J]+[("roms/gq1.gb",j,0) for j in J]))
    A,B=Q[:len(J)],Q[len(J):]; L1=[]; L2=[]; fail=0
    for a,b in zip(A,B):
        k=max([abs(x[0][j]-y[0][j]) for x,y in zip(a[7],a[7][1:]) for j in(0,1)]) if not a[3] else 0; k0=max([abs(x[0][j]-y[0][j]) for x,y in zip(b[7],b[7][1:]) for j in(0,1)]) if not b[3] else 0; ok=not(a[4] or a[5] or any(a[6][:2]) or a[6][3]) and k<=max(8,k0+4) and a[2]>0; fail+=not ok
        print("%-18s strength %d, killed at step %s, original %s, scene left %s/%s, mixed %s, wrong cells %d, bad writes %s, largest camera step %d (original %d)"%(a[0],a[1],a[2] or "NEVER",b[2] or "NEVER",a[3],b[3],a[4],a[5],a[6],k,k0))
        big=a[8] and a[8][0][1].width==160
        for q in ((a,b) if big else (a,)): (L2 if big else L1).extend((q[8]+[("",Image.new("RGB",(80,88)))]*16)[:16])
    if L1: sheet(L1,sys.argv[2]%1,16,1)
    if L2: sheet(L2,sys.argv[2]%2,16,1)
    print("FAIL %d"%fail if fail else "PASS")
