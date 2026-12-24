# fly Firebrand through the open passages of a stage to its boss, then fight: route.py rom out.png scale cols stage[.sub]:x,y ... (hex, map position of the goal)
import sys,random,heapq; sys.path[:0]=["core","test","tools"]; from boss import *; from gqmap import *; import colors as C
G=lambda g,a:g.rd(a)|g.rd(a+1)<<8
def setp(g,a,v): g.wr(a,v&255); g.wr(a+1,v>>8)
def openmap(n,sub):
    M=region(0,n,sub); T=tileset(0,n,sub); ok={}
    for v in np.unique(M): a=bgtile(T,int(v)); ok[int(v)]=a is None or C.klass(a)&7 in(C.FAR,C.PLANT,C.DARK)
    O=np.vectorize(ok.get)(M); return O
def path(O,s,e,dist=0):
    h,w=O.shape; cost=np.where(O,1,60); C2=cost.copy()
    for dy in(-1,0,1):
        for dx in(-1,0,1): C2=np.maximum(C2,np.roll(np.roll(cost,dy,0),dx,1))
    D={s:0}; P={}; Q=[(0,s)]
    while Q:
        d,p=heapq.heappop(Q)
        if p==e: break
        if d>D[p]: continue
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
            q=(p[0]+dy,p[1]+dx)
            if 0<=q[0]<h and 0<=q[1]<w:
                c=d+int(C2[q])
                if c<D.get(q,1e9): D[q]=c; P[q]=p; heapq.heappush(Q,(c,q))
    if dist: return D
    r=[e]
    while r[-1]!=s: r.append(P[r[-1]])
    return r[::-1],D[e]
def fly(a):
    rom,job,F=a; st,pos=job.split(":"); n,_,sub=st.partition("."); n=int(n,16); sub=int(sub or 0); W=[[int(q,16) for q in w.split(",")] for w in pos.split("/")]
    g=boot(rom,1); warp(g,0,n,sub,0); ims=[]; log=""
    for i in range(280): g.run(1); g.rd(0xc20a) and alive(g)
    x,y=G(g,0xc206),G(g,0xc203); O=openmap(n,sub); cell=lambda x,y:(max(0,(y-16)//8),(x-8)//8)
    r=[]; c=0; p0=cell(x,y)
    for ex,ey in W: q,c1=path(O,p0,cell(ex,ey)); r+=q; c+=c1; p0=cell(ex,ey)
    k=0; m=(g.rd(0xdf01),g.rd(0xdf02)); n0=0; stuck=0
    while k<len(r) and n0<20000:
        ty,tx=r[k][0]*8+20,r[k][1]*8+12; s=lambda d:max(-1,min(1,d)); 
        if abs(tx-x)<2 and abs(ty-y)<2: k+=1; continue
        cx,cy=G(g,0xc364),G(g,0xc362)          # the camera is moved with him, one dot per picture
        mx,my=G(g,0xc3a4),0
        wx=max(0,min(x-0x58,O.shape[1]*8-160)); wy=max(0,min(y-0x58,O.shape[0]*8-128))
        setp(g,0xc364,cx+s(wx-cx)); setp(g,0xc362,cy+s(wy-cy))
        x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.wr(0xc20c,g.rd(0xc20c)); g.run(1); n0+=1
        if (g.rd(0xdf01),g.rd(0xdf02))!=m: log="left at step %d of %d"%(k,len(r)); ims.append((job+log,g.img())); break
        if F and n0%F==0: ims.append((job+" %d x%x y%x"%(n0,x,y),g.img()))
    rr=random.Random(5); T={}
    for z in range(400 if not log else 0):
        for q in range(4): g.run(1,["","b","","b","right","left","a","b"][z//8%8] if q else ""); alive(g)
        for h in range(5,24):
            p=0xc200+h*256
            if g.rd(p)&1: T.setdefault("%02x"%g.rd(p+9),set()).add("%02x"%g.rd(p+14))
        if z%25==5: ims.append((job+" fight %d"%z,g.img()))
    return ims,(job,log,"cost",c,len(r),T,g.bad())
if __name__=="__main__":
    with ProcessPoolExecutor(8) as e: R=list(e.map(fly,[(sys.argv[1],j,0 if "-f" not in sys.argv else 60) for j in sys.argv[5:] if j!="-f"]))
    for r in R: print(*r[1])
    sheet(sum([r[0] for r in R],[]),sys.argv[2],int(sys.argv[4]),int(sys.argv[3]))
