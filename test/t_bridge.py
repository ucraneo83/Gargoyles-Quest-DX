# the stone bridges (first stage, third road): the sky round and below them is the sky of the stage, no black outline (wish of the user), their body two greys, as seen on the screen. t_bridge.py rom [out.png]
import sys; sys.path[:0]=["core","test","tools"]; from t_cling import *; import colors as C; from gqmap import gfx,region,tileset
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
if __name__=="__main__":
    with ProcessPoolExecutor(2) as e: R=list(e.map(one,[(sys.argv[1],0xd,(0x1f0,0xc8)),(sys.argv[1],0,(0x420,0xd8))]))
    # the first roads load the bridge a little later: grey there too (pink, the spikes' colours, in builds 16 to 18)
    import colors as C; rom=open(sys.argv[1],"rb").read(); k=[rom[0x20000+0x1800+((a-0x18000)>>4)]&15 for a in BR]; k==[14,14] or R.append(("roads",99,{"class":k},R[0][3]))
    for n,s,b,_ in R: print("scene",n,"tiles",s,b or "ok")
    if len(sys.argv)>2: sheet([(n,i) for n,_,_,i in R],sys.argv[2],2,3)
    print("FAIL" if any(b or s<10 for _,s,b,_ in R) else "PASS")
