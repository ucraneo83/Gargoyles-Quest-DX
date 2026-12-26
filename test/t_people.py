# every person of every town and room, talked to from each side: one person, one colour, whichever way he turns; fails when one changes it. t_people.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; from t_ink import *; from gqmap import TOWNS,R; from sprites import frame,anim; from t_foes import IDX; import colors as C, collections
from warp import boot as BT, warp as WP
def one(a):
    rom,(t,n,sub)=a; F.CUR=None; F.MODEL=1; g=BT(rom,1); WP(g,t,n,sub,180); s=g.save(); out=[]
    H=[h for h in range(5,24) if g.rd(0xc200+h*256)&1]
    for h in H:
        for dx,dy,b in((0,-16,"up"),(16,0,"right"),(0,16,"down"),(-16,0,"left")):
            g.load(s); p=0xc200+h*256; g.run(6,b); last=None
            def put(): setp(g,p+6,G(g,0xc206)+dx); setp(g,p+3,G(g,0xc203)+dy)
            for z in range(60):
                put(); g.run(1,"a" if z in(20,21,22,40,41,42) else "")
                if z in(10,34,58):
                    a_,f=g.rd(p+14),g.rd(p+16); v=g.vram(0)
                    try: fr=frame(anim(a_)[f])
                    except Exception: continue
                    tao=ctypes.string_at(L.gb_wram(g.p),0x8000)[0x2000:0x2100]; ad=[q[2] for q in fr]; pal=sorted({tao[x]&7 for x in ad if any(v[x*16:x*16+16])}); k=(a_,f,tuple(pal))
                    if k!=last: sx,sy=G(g,p+6)-G(g,0xc364),G(g,p+3)-G(g,0xc362); X,Y=max(0,min(136,sx-12)),max(0,min(120,sy-16)); out.append((n,h,g.rd(p+9),b,z,a_,f,tuple(pal),tuple("%05x"%x for x in ad),g.img().crop((X,Y,X+24,Y+24)))); last=k
    return out
if __name__=="__main__":
    with ProcessPoolExecutor(3) as e: Q=sum(e.map(one,[(sys.argv[1],x) for x in TOWNS if x[1]<=0x14 or x[1] in(0x15,0x25,0x28,0x2c)]),[])
    N="WHITE RED BLUE FIRE PINK GREEN BOSS MIXED".split()
    O=collections.defaultdict(list); [O[(q[0],q[1],q[2])].append(q) for q in Q]; f=0; first=collections.defaultdict(collections.Counter)
    for k,L_ in sorted(O.items()):
        ps={q[7] for q in L_ if k[2]!=0}; first[k[2]]["%02x"%L_[0][5]]+=1
        if len(ps)>1: f+=1; print("room %02x person %d type %02x:"%k," ".join("%s@%d %02x=%s"%(q[3],q[4],q[5],"+".join(N[i] for i in q[7])) for q in L_[:4]))
    print("people",len(O),"who change colour",f,"standing at first:",{"%02x"%t:dict(c) for t,c in first.items()})
    seen=set(); I=[]
    for q in Q:
        k=(q[2],q[5],q[6],q[7])
        if k not in seen: seen.add(k); I.append(("%02x %02x.%d %s"%(q[2],q[5],q[6],N[q[7][0]][:3] if q[7] else "-"),q[9]))
    I.sort(key=lambda z:z[0]); sheet(I,sys.argv[2],18,3)
    print("FAIL" if f or len(O)<100 else "PASS")
