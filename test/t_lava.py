# the ground that costs two points of life (property 11) on the roads and in stages f and 10 is lava: every cell of it on the screen has background palette 3 with the lava's colours, in every
# frame of its animation, and nothing else there has them. In the first and third stage the same tiles are harmless and keep their colours. t_lava.py rom [out.png]
import sys,ctypes; sys.path[:0]=["core","test","tools"]; from t_cling import *; import colors as C; from gqmap import *
five=lambda c:(lambda t:t[0]|t[1]<<5|t[2]<<10)([min(31,round(v*31/255)) for v in C.rgb(c)])
def one(a):
    rom,n,ad,k=a; M=region(0,n); T=tileset(0,n); vs={int(v) for v in np.unique(M) if bgtile(T,int(v)) and ad<=bgtile(T,int(v))<ad+0x40}; L=sorted((int(y),int(x)) for v in vs for y,x in zip(*np.nonzero(M==v))); y,x=L[k*len(L)//4]
    g=to(rom,n,0,(x*8+8,y*8-30)); want=[five(C.LAVA[0x6c>>2*i&3]) for i in range(4)]; lava=n not in(0,3); own={bytes(R[z+16*i:z+16*i+16]):(5 if z==0x1ea80 else 6 if z==0x1a6c0 else 3) for z in((ad,0x1eec0) if n==3 else (ad,)) for i in range(4)}      # stage 3: the gate's bars (brown) come under the same numbers
    own=own; bad={}; seen=0; img=set(); I=None
    px,py=G(g,0xc206),G(g,0xc203)
    for k in range(130):        # flown there, and held in the air
        setp(g,0xc206,px); setp(g,0xc203,py); alive(g); g.run(1)
        if k<90: continue
        v0,v1=g.vram(0),g.vram(1); io=g.io(); p=g.pal()[24:32]; p=[p[2*i]|p[2*i+1]<<8 for i in range(4)]; here=0
        for q in range(20*16):
            m=0x1800+(((io[0x42]>>3)+q//20&31)*32)+((io[0x43]>>3)+q%20&31)
            t=v0[m]; b=bytes(v0[(0x1000+t*16 if t<128 else t*16):][:16])
            if t in {v&255 for v in vs} and (lava or b in own):
                here+=1
                if v1[m]&7!=(3 if lava else own[b]): bad["palette %d"%(v1[m]&7)]=bad.get("palette %d"%(v1[m]&7),0)+1
            elif lava and v1[m]&7==3: bad["lava elsewhere, tile %02x"%v0[m]]=1
        seen+=here
        if here:
            img.add(tuple(bytes(v0[(0x1000+v%256*16 if v%256<128 else v%256*16):][:16]) for v in vs))
            if lava and p!=want: bad["colours"]=bad.get("colours",0)+1
        I=g.img()
    return "%x"%n,seen,len(img),bad,I
if __name__=="__main__":
    J=[(sys.argv[1],n,a,k) for n,a,k in((6,0x1ea80,1),(0xa,0x1ea80,2),(0xd,0x1ea80,1),(0xe,0x1ea80,3),(0xf,0x1a6c0,1),(0x10,0x1a6c0,2),(3,0x1a6c0,1),(0,0x1ea80,1))]
    with ProcessPoolExecutor(3) as e: Q=list(e.map(one,J))
    f=0
    for (n,s,k,b,_),j in zip(Q,J): x=b or not s or j[1] not in(0,3) and k<3; f+=bool(x); print("scene",n,"cells seen",s,"pictures of the tiles",k,b or "ok")
    if len(sys.argv)>2: sheet([(q[0],q[4]) for q in Q],sys.argv[2],4,2)
    print("FAIL" if f else "PASS")
