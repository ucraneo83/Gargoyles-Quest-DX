# what his shots do to the scenery, beside the original: stone broken by Buster (kind 13 of the map), Claw holding on to spikes (kind 7), and each shot against a plain wall.
# After it the same tiles as in the original stand there, each cell in its tile's palette; the shot is red all the way. t_shots.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; from t_ink import *; from t_cling import to; import collections, gqmap as Q, places
R0=open("roms/gq1.gb","rb").read()
def types(n,sub=0):      # kind of every 16x16 cell of a stage, as region()
    h=Q.header(0,n,sub); s=h[0]; b=5 if s in(0,8) else 4 if s<8 else 3; A,B_,C2,D=[Q.bk(b,Q.w16(t+2*s)) for t in(0x3c80,0x3c98,0x3cb0,0x3cc8)]; cam=R0[(0x431 if sub else 0x3eb)+2*n:][:2]
    wx=(h[1]&7)*256+(h[2]&7)*32+(h[2]>>6&1)*16-176-(h[12]*256+cam[0]); wy=(h[1]>>3&7)*256+(h[2]>>3&7)*32+(h[2]>>7&1)*16+32-(h[13]*256+cam[1]); ox,oy=((wx+128)>>8)&7,((wy+128)>>8)&7; W,H=min(h[10]+1,8),min(h[11]+1,8); K=np.zeros((H*16,W*16),int)
    for sy in range(H):
        for sx in range(W):
            a=R0[A+(((oy+sy)&7)*8+((ox+sx)&7))]; q=Q.bk(b,Q.w16(B_+a*2))
            for y in range(8):
                for x in range(8):
                    m=R0[q+y*8+x]; b0,b1=R0[D+2*m],R0[D+2*m+1]; K[sy*16+y*2:sy*16+y*2+2,sx*16+x*2:sx*16+x*2+2]=[[b0>>4,b0&15],[b1>>4,b1&15]]
    return K
def cellsbad(g):
    io=g.io(); v0,v1=g.vram(0),g.vram(1); tb=ctypes.string_at(L.gb_wram(g.p),0x8000)[0x2100:0x2200]; x0,y0=io[0x43]>>3,io[0x42]>>3; return sum(not places.ok(g,m,v1[m],tb[v0[m]]) for y in range(16) for x in range(20) for m in [0x1800+((y0+y)&31)*32+((x0+x)&31)])
def one(a):
    rom,md,n,kind,w,cx,cy,side=a; F.CUR=None; F.MODEL=md; hx=cx*16+16+(-24 if side>0 else 24); hy=cy*16+24; B=None
    import t_cling; b0=t_cling.boot; t_cling.boot=lambda r,_=1:b0(r,md)
    try: g=to(rom,n,0,(hx,hy))
    finally: t_cling.boot=b0
    x,y=G(g,0xc206),G(g,0xc203); 
    if abs(x-hx)>12 or abs(y-hy)>12: return a,"not reached %d,%d for %d,%d"%(x,y,hx,hy),None,0,0,[]
    d="right" if side>0 else "left"; I=[]; shots=0; bad=0; red=set(); tiles=None; st=0
    def hold(b): 
        setp(g,0xc206,hx); setp(g,0xc203,hy); alive(g); F.raw(g,1,b)
    def snap(t): sx,sy=hx-G(g,0xc364)-8,hy-G(g,0xc362)-16; X,Y=max(0,min(96,sx-32+side*12)),max(0,min(64,sy-32)); I.append((t,g.img().crop((X,Y,X+64,Y+64)).resize((128,128),0)))
    g.wr(0xdf16,3)          # the weapon is chosen in the pause panel, which loads its picture
    def keys(b,c):
        for q in range(c): hold(b)
    for t in range(4):
        keys("start",3); keys("",80)
        if g.io()[0x4a]<120: break
    for i in range(w): keys("right",3); keys("",14)
    for t in range(4):
        keys("start",3); keys("",110)
        if g.io()[0x4a]>=120: break
    if g.rd(0xdf38)!=w: return a,"weapon %d not chosen"%w,None,0,0,[]
    for z in range(3): hold(d)
    snap("%02x %s"%(n,kind)); m0=g.vram(0)[0x1800:0x1c00]
    for z in range(3): hold("b")
    for z in range(70):
        hold(""); 
        if z in(1,4,7,10,14,20,30,60): snap(str(z))
        if md:
            bad+=cellsbad(g) if not g.rd(0xff92) else 0; o=g.oam()
            red|={at&7 for i in range(40) for t,at in [(o[i*4+2],o[i*4+3])] if t in(0x7a,0x7b,0x7c,0x7d,0x7e,0x7f) and 0<o[i*4]<160}
        shots+=sum(1 for h in range(4) if g.rd(0xc300+h*256)&1); st=max(st,max([g.rd(0xc30c+h*256) for h in range(4) if g.rd(0xc300+h*256)&1] or [0]))
    m1=g.vram(0)[0x1800:0x1c00]; ch=sorted((i,m0[i],m1[i]) for i in range(0x400) if m0[i]!=m1[i]); return a,"changed cells %d"%len(ch),ch,bad,(st,shots),I
if __name__=="__main__":
    J=[]
    for n,kind,k,w,cnt in((2,"stone",13,1,2),(3,"stone",13,1,2),(4,"stone",13,1,1),(0xc,"stone",13,1,1),(0,"claw",7,2,1),(1,"claw",7,2,1),(3,"claw",7,2,1),(4,"claw",7,2,1),(0,"wall",1,0,1),(1,"wall",1,3,1),(3,"wall",1,1,1),(4,"wall",1,2,1)):
        K=types(n); O=openmap(n,0); c=0; last=(-99,-99)
        for y,x in zip(*np.where(K==k)):
            for s in(1,-1):
                x2=x-s; free=lambda u,v:0<=u<K.shape[1] and 0<=v<K.shape[0] and K[v,u]==0
                if c<cnt and free(x2,y) and free(x2-s,y) and free(x2,y-1) and abs(x-last[0])+abs(y-last[1])>6 and x*16>200: J+=[(r,m,n,kind,w,int(x),int(y),s) for r,m in((sys.argv[1],1),("roms/gq1.gb",0))]; c+=1; last=(x,y)
    with ProcessPoolExecutor(8) as e: R_=list(e.map(one,J))
    f=0; I=[]
    for i in range(0,len(R_),2):
        a,b=R_[i],R_[i+1]; same=a[2]==b[2]; reach=a[2] is not None; x=reach and (not same or a[3]); f+=bool(x)
        print("%02x %-5s at %d,%d:"%(a[0][2],a[0][3],a[0][5]*16,a[0][6]*16),a[1],"/ original",b[1],"same" if same else "OTHER","wrong cells",a[3],"shot state",a[4],b[4]); I+=[q for t in(a,b) for q in (t[5]+[("",Image.new("RGB",(128,128)))]*9)[:9]]
    sheet(I,sys.argv[2],9); print("FAIL" if f else "PASS")
