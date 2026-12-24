# stage bosses with the graphics their own markers load: bigs.py rom out.png scale cols stage:type[+type..]:loader[,loader][:x,y offset] ...
import sys; sys.path[:0]=["core","test","tools"]; from foes import *
def two(a):
    n,t,l,*o=a.split(":"); n=int(n,16); ts=[int(q,16) for q in t.split("+")]; ox,oy=[int(q) for q in o[0].split(",")] if o else (0x40,-0x10)
    g=start(sys.argv[1],"%x"%n); E=[]; 
    for i in range(0x20,0x100):
        r=[g.rd(0xca00+i+p*256) for p in range(10)]
        if r[0]==0xff: break
        E.append(r)
    X=lambda d:(g.rd(0xc206)|g.rd(0xc207)<<8)+d; Y=lambda:g.rd(0xc203)|g.rd(0xc204)<<8; out=[]
    for h in range(7,24): g.wr(0xc200+h*256,0)
    for p in l.split(","):
        if p: put(g,[0x10,0x18,0,0,0,0,0,6,0,0],6,int(p,16),X(8),Y()); [ (alive(g),g.run(1)) for _ in range(90)]
    for h in range(7,24): g.wr(0xc200+h*256,0)
    B=[r for r in E if r[7] in ts][:len(ts)]; b=B[0]; w=lambda r,i:r[i]|r[i+1]<<8
    for r in B: put(g,r,r[7],r[8],X(ox)+w(r,4)-w(b,4),Y()+oy+w(r,2)-w(b,2))
    for z in range(240):
        for q in range(4): g.run(1,["","b","left","right","a",""][z//8%6] if q else ""); alive(g)
        if z%20==5: out.append((a+" %d"%z,g.img().crop((0,0,160,128))))
    return out
if __name__=="__main__":
    with ProcessPoolExecutor(8) as e: R=sum(e.map(two,sys.argv[5:]),[])
    sheet(R,sys.argv[2],int(sys.argv[4]),int(sys.argv[3]))
