# every enemy type of every stage, placed in front of Firebrand: foes.py rom out.png [type ...]
import sys,random; sys.path[:0]=["core","test","tools"]; from boss import *
def lst(g):
    L={}
    for i in range(0x20,0x100):
        r=[g.rd(0xca00+i+p*256) for p in range(10)]
        if r[0]==0xff: break
        L.setdefault((r[7],r[8]),r)
    return L
def put(g,r,t,p,x,y):
    for h in range(7,24):
        if not g.rd(0xc200+h*256)&1: b=0xc200+h*256; break
    for o,v in ((1,r[1]),(3,y&255),(4,y>>8&255),(6,x&255),(7,x>>8&255),(8,0xff),(9,t),(10,p),(11,r[9]),(12,0),(0x13,0),(0,r[0]&0xfe|1)): g.wr(b+o,v)
    return b
def one(n):
    g=start(sys.argv[1],"%x"%n); s=g.save(); out=[]
    for (t,p),r in lst(g).items():
        if WANT and "%02x"%t not in WANT: continue
        best=[]
        for dy in (0,-0x20):
            g.load(s); x=(g.rd(0xc206)|g.rd(0xc207)<<8)+0x48; y=(g.rd(0xc203)|g.rd(0xc204)<<8)+dy; b=0xce00 and 0xd000
            b=None
            for h in range(7,24):
                if not g.rd(0xc200+h*256)&1: b=0xc200+h*256; break
            for o,v in ((1,r[1]),(3,y&255),(4,y>>8&255),(6,x&255),(7,x>>8&255),(8,0xff),(9,t),(10,r[8]),(11,r[9]),(12,0),(0x13,0),(0,r[0]&0xfe|1)): g.wr(b+o,v)
            rr=random.Random(t)
            for z in range(60):
                for q in range(4): g.run(1,"b" if z%6==0 else ""); alive(g)
                if z in((8,20,40) if dy==0 else (12,30,55)): best.append(("%02x: %02x.%02x"%(n,t,p),g.img().crop((0,0,160,128))))
        out+=best
    return out
WANT=set(sys.argv[3:])
if __name__=="__main__":
    S=[0,1,2,3,4,5,6,8,0xa,0xc,0xd,0xf,0x11]
    with ProcessPoolExecutor(8) as e: R=sum(e.map(one,S),[])
    seen=set(); K=[]
    for i in range(0,len(R),6):
        k=R[i][0][4:] 
        if k not in seen: seen.add(k); K+=R[i:i+6]
    print(len(K)//6,"types")
    for i in range(0,len(K),72): sheet(K[i:i+72],sys.argv[2]%(i//72),12)
