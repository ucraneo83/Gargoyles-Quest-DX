# the object types the flight of t_flick.py does not wake (01 02 04 14 34), each placed by hand where its stage has it, Firebrand beside, on top and in front:
# any sprite that changes side (front/back of the scenery), place in the pile or palette from picture to picture. t_rare.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; import t_flick as F; from t_flick import *
from t_cling import to
F.CAUSE=True
def job(a):
    rom,n,t,p=a; F.CUR=None; g=start(rom,"%x"%n); E=lst(g); r=E.get((t,p))
    if not r: return a,None,{},[],0
    X,Y=r[4]|r[5]<<8,r[2]|r[3]<<8; out={}; ims=[]; act=0
    O=openmap(n,0); c=min(((abs(y*8+20-(Y-8))+abs(x*8+12-(X-24)),y,x) for y in range(2,O.shape[0]-2) for x in range(2,O.shape[1]-2) if O[y-1:y+2,x-1:x+2].all()),default=None)
    g=to(rom,n,0,(c[2]*8+12,c[1]*8+20)); s=g.save(); GB.run=F.run
    for dx,dy in((0,0),(24,-8),(24,-24),(24,8)):
        g.load(s); b=foes.put(g,r,t,p,X,Y); W=F.Watch("t"); 
        F.CUR=W
        x0,y0=G(g,0xc206),G(g,0xc203)
        for i in range(160):
            q=min(i,max(abs(dx),abs(dy))); sg=lambda v:(v>0)-(v<0)
            setp(g,0xc206,x0+sg(dx)*min(q,abs(dx))); setp(g,0xc203,y0+sg(dy)*min(q,abs(dy))); alive(g); g.run(1); act+=g.rd(b)&1 and g.rd(b+9)==t
            if i==80: ims.append(("%02x %02x.%02x"%(n,t,p),g.img()))
        F.CUR=None
        for k,v in W.found.items():
            if k[1] in("front/back","swap","colour","background"): e=out.setdefault(k,[0,0]); e[0]+=v[0]; e[1]=max(e[1],v[3])
    GB.run=F.raw; return a,(X,Y),out,ims,act
from foes import lst
def find(a):
    rom,n=a; g=start(rom,"%x"%n); return [(rom,n,t,p) for t,p in lst(g) if t in(1,2,4,0x14,0x34)]
if __name__=="__main__":
    rom=sys.argv[1]
    with ProcessPoolExecutor(8) as e:
        J=sum(e.map(find,[(rom,n) for n in(0,1,2,3,4,5,6,8,0xa,0xc,0xd,0xf,0x11)]),[]); seen=set(); J=[j for j in J if not(j[2:] in seen or seen.add(j[2:]))]; Q=list(e.map(job,J))
    bad=0; I=[]
    for a,xy,o,ims,act in Q: print("stage %02x type %02x.%02x at %s, there %d of 640 pictures:"%(a[1],a[2],a[3],xy,act),{" ".join(k):v for k,v in o.items()} or "steady"); bad+=any(v[0]>=4 and v[1]>2 for k,v in o.items())      # two dots of 01.01, digging in the sand, change side in the original too; I+=ims
    I and sheet(I,sys.argv[2],8); print("FAIL" if bad else "PASS")
