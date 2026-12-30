# the stone bridges (first stage, third road): the sky round and below them is the sky of the stage, no black outline (wish of the user), their body two greys, as seen on the screen. t_bridge.py rom [out.png]
import sys; sys.path[:0]=["core","test","tools"]; from t_cling import *; from foes import put,lst; import colors as C; from gqmap import gfx,region,tileset
BR=(0x1d000,0x1d010); GREY=[C.rgb(c) for c in(0x2d,0x00,0x10)]
def one(a):
    rom,n,pos=a; g=to(rom,n,0,pos); alive(g); g.run(4); im=np.array(g.img()).astype(int); sky=np.array(C.rgb(0x03 if n==0xd else 0x0f)); close=lambda p,c:int(np.abs(p-np.array(c)).sum())<=14
    M=region(0,n); T=tileset(0,n); io=g.io(); cx,cy=G(g,0xc364),G(g,0xc362); cx-=(cx-io[0x43]+128)%256-128; cy-=(cy-io[0x42]+128)%256-128; bad={}; seen=0
    for r,c in zip(*np.nonzero((M==min(v for v,a in T.items() if a==BR[0]))|(M==min(v for v,a in T.items() if a==BR[1])))):
        y,x=r*8-cy,c*8-cx
        if not(0<=y<=112 and 0<=x<=152): continue
        seen+=1; t=gfx(T[int(M[r,c])])
        for i in range(8):
            for j in range(8):
                p=im[y+i,x+j]; v=t[i,j]; ok=close(p,sky) if v==0 else close(p,sky) if v==1 else any(close(p,q) for q in GREY)
                if not ok: k=("sky","outline","dark","light")[v]; bad[k]=bad.get(k,0)+1
        for i in range(8,16):       # the empty tile below
            if y+i<120 and not close(im[y+i,x+4],sky): bad["below"]=bad.get("below",0)+1
        L=[im[y+i,x+j].sum() for i in range(8) for j in range(8) if t[i,j]==3]; D=[im[y+i,x+j].sum() for i in range(8) for j in range(8) if t[i,j]==2]
        if min(L)<=max(D): bad["light not lighter"]=1
    return "%x"%n,seen,bad,g.img()
def falls(a):       # a stone that falls out of the bridge keeps the bridge's two greys (until build 25 it turned light grey and white). The game puts the stones
    rom,sc,X,Y=a; g=to(rom,sc,0,(X,Y)); close=lambda p,c:int(np.abs(p-np.array(c)).sum())<=14; n=0; bad={}; pic=None      # down only while it scrolls: put here as the game does
    for i in range(0x20,0x100):
        r=[g.rd(0xca00+i+p*256) for p in range(10)]
        if r[0]==0xff: break
        x,y=r[4]|r[5]<<8,r[2]|r[3]<<8
        if r[7]==2 and abs(x-X)<0x60: put(g,r,r[7],r[8],x,y)
    for f in range(130):
        alive(g); g.run(1); o=g.oam(); im=np.array(g.img()).astype(int)
        for i in range(40):
            y,x,t,at=o[i*4:i*4+4]
            if t not in(0xd0,0xd1) or not(16<=y<=128 and 8<=x<=160): continue
            q=im[y-16:y-8,x-8:x]; d=gfx(BR[t-0xd0]); hit=sum(close(q[j,k],GREY[1] if d[j,k]==2 else GREY[2]) for j in range(8) for k in range(8) if d[j,k]>1); n+=1
            if hit<0.6*(d>1).sum(): bad["stone not in the bridge's greys"]=bad.get("stone not in the bridge's greys",0)+1; pic=pic or g.img()
        if f==60: mid=g.img()
    return "falling %x"%sc,n//5,bad,pic or mid
def lies(rom):        # the last scene of the ending has the first stage's number, and a boss lies there in his own colours: the greys are only for the stage itself
    g=boot(rom,1); warp(g,0,0,0,200); w15=lambda c:sum(min(31,round(x*31/255))<<5*i for i,x in enumerate(C.rgb(c))); two=lambda:[g.pal(1)[52+2*i]|g.pal(1)[53+2*i]<<8 for i in(0,1)]
    grey=[w15(C.FALL[1]),w15(C.FALL[2])]; boss=[w15(C.OBJ[C.BOSS][1]),w15(C.OBJ[C.BOSS][2])]; bad={}
    if two()!=grey: bad["the stage: not the greys"]=1
    g.wr(0xdf02,0x21); g.wr(0xff8c,0xff); g.run(12)      # as in the ending: another stage's number; all palettes written again
    if two()!=boss: bad["the ending: not the bosses' colours"]=1
    g.wr(0xdf02,0); g.run(12)
    if two()!=grey: bad["the stage again: not the greys"]=1
    return "ending",99,bad,g.img()
if __name__=="__main__":
    with ProcessPoolExecutor(2) as e: R=list(e.map(one,[(sys.argv[1],0xd,(0x1f0,0xc8)),(sys.argv[1],0,(0x420,0xd8))]))
    # the first roads load the bridge a little later: grey there too (pink, the spikes' colours, in builds 16 to 18)
    import colors as C; rom=open(sys.argv[1],"rb").read(); k=[rom[0x20000+0x1800+((a-0x18000)>>4)]&15 for a in BR]; k==[14,14] or R.append(("roads",99,{"class":k},R[0][3]))
    with ProcessPoolExecutor(2) as e: R+=list(e.map(falls,[(sys.argv[1],0,0x420,0xc0),(sys.argv[1],6,0x1b8,0x9c),(sys.argv[1],0xa,0x150,0x9c),(sys.argv[1],0xd,0x1f0,0xc8)]))
    R.append(lies(sys.argv[1]))
    for n,s,b,_ in R: print("scene",n,"tiles",s,b or "ok")
    if len(sys.argv)>2: sheet([(n,i) for n,_,_,i in R],sys.argv[2],2,3)
    print("FAIL" if any(b or s<10 for _,s,b,_ in R) else "PASS")
