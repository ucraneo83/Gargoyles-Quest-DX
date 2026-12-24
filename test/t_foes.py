# every enemy as met in play: flies past everything placed in every stage and fights every arena (fixed and random line-ups).
# fails when one pose of a character uses more than one palette (but those in MIXED) or a placed type was never seen. t_foes.py rom [album.png]
import sys; sys.path[:0]=["core","test","tools"]; from route import *; from sprites import frame,anim; import ctypes
MIXED={}      # (anim,frame): why
VIA={1:(0x380,[(0x218,0x488,0),(0x2b0,0x470,0),(0x2b0,0x310,0)])}   # stage 1: along the corridor and round the outside, not through the floor (the markers there load the graphics of what follows)
IDX={}
for a in range(0x18000,0x20000,16): IDX.setdefault(R[a:a+16],a)
import places
def cells(g):    # background cells on screen whose palette is not that of their tile
    v0,v1=g.vram(0),g.vram(1); io=g.io(); w=C_.string_at(L.gb_wram(g.p),0x8000); b=w[0x2100:0x2200]; e=0
    if not io[0x40]&0x80 or g.rd(0xc669)==0 or g.rd(0xff92): return 0
    x0,y0=io[0x43]>>3,io[0x42]>>3
    for y in range(min(18,io[0x4a]//8)):
        for x in range(20): m=0x1800+((y0+y)&31)*32+((x0+x)&31); e+=not places.ok(g,m,v1[m],b[v0[m]])
    return e
def look(g,S,job):
    S["n"]=S.get("n",0)+1
    if S["n"]%8==0: S["seen"]=S.get("seen",0)+1; S["cells"]=S.get("cells",0)+cells(g)
    tao=None
    for h in range(5,24):
        p=0xc200+h*256
        if not g.rd(p)&1: continue
        t,a,f=g.rd(p+9),g.rd(p+14),g.rd(p+16)
        S.setdefault("types",set()).add(t)
        if (t,a,f) in S or not a: continue
        sx,sy=G(g,p+6)-G(g,0xc364),G(g,p+3)-G(g,0xc362)
        if not(16<sx<150 and -16<sy<130): continue
        try: fr=frame(anim(a)[f])
        except Exception: continue
        if tao is None: w=C_.string_at(L.gb_wram(g.p),0x8000); tao=w[0x2000:0x2100]; v0,v1=g.vram(0),g.vram(1)
        if len(fr)>40: continue
        pal=sorted({tao[q[2]]&7 for q in fr}); ad=sorted({"%05x"%IDX.get(v0[q[2]*16:q[2]*16+16],0) for q in fr})
        g.run(1); im=g.img().crop((max(0,sx-40),max(0,sy-48),max(0,sx-40)+64,max(0,sy-48)+64)); S[(t,a,f)]=(job,pal,ad,im)
C_=ctypes
def arena(a):
    rom,job=a; g=start(rom,job); S={}; m=(g.rd(0xdf01),g.rd(0xdf02)); x,y=G(g,0xc206),G(g,0xc203)
    for z in range(1500):
        g.run(2,["","b","right","","left","b","a","right+a"][z//20%8]); alive(g)
        if (g.rd(0xdf01),g.rd(0xdf02))!=m: break
        z%2 or look(g,S,job)
    S['bad']=g.bad(); return job,S,set()
def stage(a):
    rom,n,part,parts=a; S={}; todo=None; lost=0
    def enter():
        g=boot(rom,1); warp(g,0,n,0,0)
        for i in range(280): g.run(1); g.rd(0xc20a) and alive(g)
        return g
    g=enter()
    E=[]
    for i in range(0x20,0x100):
        r=[g.rd(0xca00+i+p*256) for p in range(10)]
        if r[0]==0xff: break
        E.append((r[4]|r[5]<<8,r[2]|r[3]<<8,r[7]))
    O=openmap(n,0); H,W=O.shape; x,y=G(g,0xc206),G(g,0xc203); cell=lambda x,y:(min(H-1,max(0,(y-16)//8)),min(W-1,max(0,(x-8)//8))); s=lambda d:max(-1,min(1,d))
    todo=[e for e in E if e[0]<W*8 and e[1]<H*8]; Ds=path(O,cell(x,y),None,1); todo.sort(key=lambda e:Ds.get(cell(e[0]-24,e[1]-8),1e9)); k=0;   # in the order of play
    if n in VIA: lim,w=VIA[n]; lo=[e for e in todo if e[1]>=lim]; hi=[e for e in todo if e[1]<lim]; hi.sort(key=lambda e:-e[1]); todo=lo+w+hi
    r=[]; tick=0; m=(g.rd(0xdf01),g.rd(0xdf02)); p0=cell(x,y); dead=0
    while todo and tick<120000 and lost<25:
        e=todo.pop(0)
        r=path(O,cell(x,y),cell(e[0]-24,e[1]-8))[0]
        out=0
        for c in r:
            if out: break
            ty,tx=c[0]*8+20,c[1]*8+12
            while abs(tx-x)>1 or abs(ty-y)>1:
                cx,cy=G(g,0xc364),G(g,0xc362); wx=max(0,min(x-0x58,W*8-160)); wy=max(0,min(y-0x58,H*8-128)); setp(g,0xc364,cx+s(wx-cx)); setp(g,0xc362,cy+s(wy-cy))
                x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1); tick+=1; tick%5 or look(g,S,"%02x"%n)
                if (g.rd(0xdf01),g.rd(0xdf02))!=m: out=1; break
        if out: lost+=1; g=enter(); x,y=G(g,0xc206),G(g,0xc203); continue      # the stage was left or lost: again, without this one
        for z in range(260):   # stay a while
            setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1); tick+=1; z%3 or look(g,S,"%02x"%n)
    return "%02x %d frames, %d restarts, %d to do"%(n,tick,lost,len(todo)),dict(S,bad=g.bad()),{e[2] for e in E}
def do(j): return stage(j[1]) if j[0] else arena(j[1])
if __name__=="__main__":
    rom=sys.argv[1]; J=[(1,(rom,n,0,1)) for n in(4,1,2,3,0,5,6,8,0xa,0xc,0xd,0xf,0x11)]+[(0,(rom,j)) for j in "19 1a 1b 1c 1d 1e 20 21".split()+["%x.%d"%(n,v) for n in range(0x19,0x1f) for v in range(3)]]
    with ProcessPoolExecutor(8) as e: Q=list(e.map(do,J))
    A={}; need=set(); types=set(); wrong={}; screens=0
    for job,S,nd in Q:
        if nd: print(job,end=" | ")
        c,b=S.pop('cells',0),S.pop('bad'); screens+=S.pop('seen',0); S.pop('n',0)
        if c or any(b[:2]) or b[3]: wrong[job]=(c,b)
        types|=S.pop("types",set()); need|=nd
        for k,v in S.items(): A.setdefault(k+(tuple(v[2]),),v)
    bad=[(k,v) for k,v in sorted(A.items(),key=lambda q:q[0]) if len(v[1])>1 and (k[1],k[2]) not in MIXED]
    print("\nposes",len(A),"types seen",len(types),"placed but not seen",["%02x"%t for t in sorted(need-types)])
    for k,v in bad: print("MIXED type %02x anim %02x.%d in %s"%(k[0],k[1],k[2],v[0]),v[1],*v[2])
    print('screens checked for background cells',screens,'wrong',wrong)
    if len(sys.argv)>2: sheet([("%02x %02x.%d %s"%(k[0],k[1],k[2],v[0]),v[3]) for k,v in sorted(A.items(),key=lambda q:q[0])],sys.argv[2],18)
    print("FAIL" if bad or wrong else "PASS")
