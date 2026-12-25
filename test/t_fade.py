# fades where spikes stand before an open sky (C.PLACES): on every picture of a fade to white and back they keep the borrowed palette, and that palette
# holds its own colours, faded as far as the sky's. Seen from every place of the list. t_fade.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; import t_sky; from t_sky import *
mix=lambda c,l:(lambda t:t[0]|t[1]<<5|t[2]<<10)([min(31,round((v+(255-v)*(0,.4,.72,1)[l])*31/255)) for v in C.rgb(c)])
LV={0x6c:0,0x18:1,0x08:1,0x04:2,0x00:3}
def pal(g,k): p=g.pal()[k*8:k*8+8]; return [p[2*i]|p[2*i+1]<<8 for i in range(4)]
def one(a):
    rom,n=a; lo,hi,mr,full,cols,mask,recs=next(p for p in C.PLACES if p[0]<=n<=p[1]); g=boot(rom,1); warp(g,0,n,0,0); T=dict(pictures=0,blocks=0,block=0,colour=0); ims=[]
    for i in range(280): g.run(1); g.rd(0xc20a) and alive(g)
    x,y=G(g,0xc206),G(g,0xc203); O=openmap(n,0); H8,W8=O.shape; base=x&~0x7ff if n==5 else 0; s=lambda d:max(-1,min(1,d)); mode=g.rd(0xdf01); cell=lambda x,y:(min(H8-1,max(0,(y-16)//8)),min(W8-1,max(0,(x-base-8)//8)))
    for by,bx,w in recs:
        if by>=mr+8: continue
        for c in path(O,cell(x,y),cell(bx*16+8+base,by*16+48))[0]:
            ty,tx=c[0]*8+20,c[1]*8+12+base
            while abs(tx-x)>1 or abs(ty-y)>1:
                cx,cy=G(g,0xc364),G(g,0xc362); setp(g,0xc364,cx+s(max(base,min(x-0x58,base+W8*8-160))-cx)); setp(g,0xc362,cy+s(max(0,min(y-0x50,H8*8-128))-cy))
                x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1)
                if g.rd(0xdf01)!=mode: return n,T,g.bad(),ims,"left"
        for z in range(4): setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1)
        for step,bgp in enumerate([0x6c]*6+[0x18]*8+[4]*8+[0]*8+[4]*8+[0x18]*8+[0x6c]*6):
            g.wr(0xc669,bgp); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1); io=g.io()
            v0,v1=g.vram(0),g.vram(1); b=ctypes_b(g); CX,CY=G(g,0xc364),G(g,0xc362); vis=e=0
            if CX&255!=io[0x43] or CY&255!=io[0x42] or CY>>4>=mr: continue
            for yy in range(16):
                for xx in range(20):
                    wx,wy=(CX>>3)+xx,(CY>>3)+yy; m=0x1800+(wy&31)*32+(wx&31); cl=b[v0[m]]
                    if cl&7==5 and any(wy>>1==ry and rx<=(wx>>1)&mask<rx+w_ for ry,rx,w_ in recs): vis+=1; e+=v1[m]!=full
            if not vis: continue
            p=pal(g,full&7); f=[]
            f=[l for l in range(4) if p==[mix(cols[k],l) for k in SH]]; sky=[l for l in range(4) if pal(g,0)==[mix(C.SETS[C.setof(n)][0][k],l) for k in SH]]
            T["pictures"]+=1; T["blocks"]+=vis; T["block"]+=bool(e); T["colour"]+=not(f and sky and f[0]==sky[0])
            if len(ims)<8 and step in(5,9,17,38,46): ims.append(("%02x step %d"%(n,step),g.img()))
    return n,T,g.bad(),ims,""
if __name__=="__main__":
    with ProcessPoolExecutor(5) as ex: Q=list(ex.map(one,[(sys.argv[1],n) for n in(2,5,0x11,0x15,0x18)]))
    bad=0
    for n,T,b,im,w in Q: f=T["block"] or T["colour"] or any(b[:2]) or not T["blocks"]; bad+=bool(f); print("scene %02x"%n,T,"bad writes",b,w)
    sheet(sum([(q[3]+[("",Image.new("RGB",(160,144)))]*8)[:8] for q in Q],[]),sys.argv[2],8,1); print("FAIL %d"%bad if bad else "PASS")
