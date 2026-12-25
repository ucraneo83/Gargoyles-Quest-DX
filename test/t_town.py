# towns, rooms, dens and the world map: flicker of any kind (as t_flick.py -c) and overlapping people that trade places (as t_order.py), walking and talking at random.
# t_town.py rom out.png [0|1 = grey or colour]
import sys; sys.path[:0]=["core","test","tools"]; import t_flick as F, t_order as O; from t_flick import *; from gqmap import TOWNS
def one(a):
    rom,(t,n,sub),seed,model=a; F.MODEL=model; F.CAUSE=True; F.CUR=None; g=BOOT(rom,model); warp(g,t,n,sub,150); r=random.Random(seed); W=F.Watch("t"); V=O.Order("t"); m=(g.rd(0xdf01),g.rd(0xdf03)); left=0; k=0; most=0
    b0=g.bad(); ims=[g.img()]
    while k<2600:
        b=r.choice(["right","left","up","down"]*3+["","","","a","b"]); L_=r.choice([8,16,32,48,64])
        for q in range(L_):
            F.raw(g,1,b if b not in("a","b") or q<4 else ""); k+=1
            if (g.rd(0xdf01),g.rd(0xdf03))!=m: left=1; break
            W.see(g); V.see(g); most=max(most,sum(1 for i in range(24) if g.rd(0xc200+i*256)&1))
        if left:        # through a door: back to the start of this place
            left=0; warp(g,t,n,sub,150); W.F=[]; V.last=None; k+=150
    return "%d:%02x.%d"%(t,n,sub),W.n,most,W.found,V.flips,V.bestn,V.best,ims[0],[x-y for x,y in zip(g.bad(),b0)]
if __name__=="__main__":
    rom=sys.argv[1]; model=int(sys.argv[3]) if len(sys.argv)>3 else 1
    with ProcessPoolExecutor(8) as e: Q=list(e.map(one,[(rom,x,s,model) for x in TOWNS for s in(1,2)]))
    A={}; tot=0; T=[0]*4; ims=[]
    for job,n,most,Fd,fl,bn,im,i0,bad in Q:
        tot+=n; T=[a+b for a,b in zip(T,fl)]; e=A.setdefault(job,[0,0,[0]*4,{},i0,[0]*4]); e[0]+=n; e[1]=max(e[1],most); e[2]=[a+b for a,b in zip(e[2],fl)]; e[5]=[a+b for a,b in zip(e[5],bad)]
        if im: ims.append((job+" trade %d"%bn,im))
        for k,v in Fd.items():
            f=e[3].setdefault(k,[0,0]); f[0]+=v[0]; f[1]=max(f[1],v[3])
            if v[1] and v[0]>=3 and v[3]>=3 and k[1] not in("behind",) : ims+=[("%s %s %d"%(job," ".join(k)[:16],v[0]),rgb(q)) for q in v[1][:2]]
    for job,(n,most,fl,Fd,i0,bad) in A.items():
        print("%s %d pictures, up to %d characters, traded %d (%d dots), full lines %d, bad %s"%(job,n,most,fl[0],fl[1],fl[2],bad[:4]))
        for k,v in sorted(Fd.items(),key=lambda q:-q[1][0])[:6]:
            if v[0]>=3: print("     %s %5d times %3d dots"%(" ".join(k),v[0],v[1]))
    print("TOTAL %d pictures: traded in %d (%d dots); on full lines %d (%d dots)"%(tot,*T)); sheet([(j,v[4]) for j,v in A.items()]+ims[:60],sys.argv[2],10)
