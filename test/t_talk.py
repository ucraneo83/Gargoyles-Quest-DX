# everybody in every town, room and den is talked to, to the end of what they say, with vials in the bag: colour beside the original. Same texts (tiles of the
# window), every cell of the boxes in the palette of its tile, and every dot of box and arrow that is dark on light there is light on dark here. t_talk.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; from t_ink import *; from gqmap import TOWNS
def win(g):         # what the window shows: tiles of the visible rows, or None
    io=g.io(); 
    if not io[0x40]&0x20 or io[0x4a]>=140: return None
    M=0x1c00 if io[0x40]&0x40 else 0x1800; v=g.vram(0); return io[0x4a],io[0x4b],bytes(v[M+y*32+x] for y in range((144-io[0x4a]+7)//8) for x in range(min(20,(167-io[0x4b]+7)//8)))
def talk(a):
    rom,md,(t,n,sub),vials,yes=a; F.CUR=None; F.MODEL=md; g=BOOT(rom,md); warp(g,t,n,sub,150); g.wr(0xdf18,vials); s=g.save(); H=[h for h in range(1,24) if g.rd(0xc200+h*256)&1 and g.rd(0xc209+h*256) not in(0,)]; out=[]
    for h in H[:12]:
        g.load(s); p=0xc200+h*256
        def put_():
            setp(g,p+6,G(g,0xc206)+16); setp(g,p+3,G(g,0xc203))
        for q in range(12): put_(); F.raw(g,1,"right")
        for b,c in (("",6),("a",4),("",30),("a",4)):
            for q in range(c): put_(); F.raw(g,1,b)
        pages=[]; last=None; same=0; txt=bytearray(); lost=0; cells=0; low=0
        for z in range(1500):
            put_(); F.raw(g,1,("up" if yes and z%64==40 else "a") if z%64 in(40,41,42,56,57,58) and z>60 else ""); w=win(g)
            if z%64==36:
                if md: 
                    lost+=len([1 for q in check(g) if g.rd(0xdf01)&1 and g.rd(0xff8b)>=0x30]); v0,v1=g.vram(0),g.vram(1); io=g.io(); M=0x1c00 if io[0x40]&0x40 else 0x1800; tb=ctypes.string_at(L.gb_wram(g.p),0x8000)[0x2100:0x2200]
                    if w and not g.rd(0xff92): cells+=sum(1 for y in range((144-w[0]+7)//8) for x in range(20) if x*8+w[1]-7<160 for m in [M+y*32+x] if v1[m]!=(tb[v0[m]] if v0[m]>=128 else 0))
                o=g.oam(); cur=tuple(sorted((o[i*4+2],o[i*4+1],o[i*4]) for i in range(40) if o[i*4+2]>=0xc0 and 0<o[i*4]<160))
                k=(w,cur)
                if k!=last: pages.append((w,cur,g.img())); last=k; same=0
                else: same+=1
                if same>=3: break
        out.append((h,g.rd(p+9) if 0 else h,pages,lost,cells))
    return a,out
def text(ps):       # letters of the lower box, in order: c0.. font
    r=[]
    for w,c,im in ps:
        if w: r.append(bytes(q for q in w[2] if q>=0xc7))
    return r
if __name__=="__main__":
    rom=sys.argv[1]; P=[x for x in TOWNS if x[1]<=0x14]; J=[(r,m,x,v,y) for x in P for v,y in((24,0),(24,1)) for r,m in((rom,1),("roms/gq1.gb",0))]
    with ProcessPoolExecutor(int(sys.argv[3]) if len(sys.argv)>3 else 8) as e: Q=list(e.map(talk,J))
    people=boxes=bad=0; I=[]; seen=set()
    for i in range(0,len(Q),2):
        (a,A),(b,B)=Q[i],Q[i+1]
        for x,y in zip(A,B):
            people+=1; ta,tb=text(x[2]),text(y[2]); boxes+=len(ta); ea,eb=set(ta),set(tb); d=len(eb-ea); 
            ca={c for _,c,_ in x[2] if c}; cb={c for _,c,_ in y[2] if c}
            f=x[3] or x[4] or (eb and not ea) or bool(cb and not ca); bad+=bool(f)
            if f or d>len(eb)//2+1: print("%02x person %d vials %02x: hidden sprites %d, cells %d, pages %d/%d, not alike %d, arrows %d/%d"%(a[2][1],x[0],a[3],x[3],x[4],len(ea),len(eb),d,len(ca),len(cb)))
            for (w,c,im),(w2,c2,im2) in list(zip(x[2],y[2]))[1:]:
                k=w and w[2]
                if k and k not in seen and len(I)<140 and (len(set(k))>14): seen.add(k); I+=[("%02x.%d"%(a[2][1],x[0]),im),("",im2)]
    print("conversations",people,"boxes",boxes,"faults",bad); sheet(I,sys.argv[2],14); print("FAIL" if bad else "PASS")
