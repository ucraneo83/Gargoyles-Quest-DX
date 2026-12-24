# spikes before an open sky (C.PLACES): from every side they have the borrowed palette with its colours, no other cell has, and the palette is
# the owner's again as soon as none of them is on the screen. Compared on every frame of flights around them. t_sky.py rom out.png
import sys,random; sys.path[:0]=["core","test","tools"]; from route import *
rgb5=lambda c:(lambda t:t[0]|t[1]<<5|t[2]<<10)([min(31,round(v*31/255)) for v in C.rgb(c)])
MODEL=1; GOALS=16
SH=[0x6c>>2*i&3 for i in range(4)]
def one(a):
    rom,n,seed=a; lo,hi,mr,pal,cols,mask,recs=next(p for p in C.PLACES if p[0]<=n<=p[1]); full=pal; pal&=7; g=boot(rom,MODEL); warp(g,0,n,0,0); r=random.Random(seed); ims=[]; T=dict(frames=0,blocks=0,none=0,cell=0,colour=0,late=0,undrawn=0); pc=pp=0; D=[]
    want=[rgb5(cols[s]) for s in SH]; own=[rgb5(C.SETS[C.setof(n)][pal][s]) for s in SH]
    for i in range(280): g.run(1); g.rd(0xc20a) and alive(g)
    x,y=G(g,0xc206),G(g,0xc203); O=openmap(n,0); MAP=region(0,n); base=x&~0x7ff if n==5 else 0; H8,W8=O.shape; cell=lambda x,y:(min(H8-1,max(0,(y-16)//8)),min(W8-1,max(0,(x-base-8)//8))); s=lambda d:max(-1,min(1,d)); mode=g.rd(0xdf01)
    goals=[(bx*16+dx,by*16+dy) for by,bx,w in recs for dx,dy in((8,48),(w*16+60,40),(-60,40),(8,140),(230,30))]
    if seed: r.shuffle(goals)
    for k,(ex,ey) in enumerate(goals[:GOALS]):
        for c in path(O,cell(x,y),cell(ex+base,ey))[0]:
            ty,tx=c[0]*8+20,c[1]*8+12+base
            while abs(tx-x)>1 or abs(ty-y)>1:
                cx,cy=G(g,0xc364),G(g,0xc362); setp(g,0xc364,cx+s(max(base,min(x-0x58,base+W8*8-160))-cx)); setp(g,0xc362,cy+s(max(0,min(y-0x50,H8*8-128))-cy))
                x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1); T["frames"]+=1
                if g.rd(0xdf01)!=mode: return n,seed,T,g.bad(),ims,"left %s"%D
                if g.rd(0xc669)!=0x6c or T["frames"]%2: continue
                v0,v1,io=g.vram(0),g.vram(1),g.io(); CX,CY=G(g,0xc364),G(g,0xc362)
                if CX&255!=io[0x43] or CY&255!=io[0x42] or g.rd(0xff92): pc=pp=0; continue
                b=ctypes_b(g); e=vis=own_on=0; on=CY>>4<mr
                for yy in range(17 if CY&7 else 16):
                    for xx in range(21 if CX&7 else 20):
                        wx,wy=(CX>>3)+xx,(CY>>3)+yy; m=0x1800+(wy&31)*32+(wx&31); cl=b[v0[m]]
                        if v0[m]!=MAP[wy%MAP.shape[0],wx%MAP.shape[1]]: T['undrawn']+=1; continue      # the forced camera left out a column (in the original too)
                        bx,by=(wx>>1)&mask,wy>>1
                        sky=on and cl&7==5 and any(by==ry and rx<=bx<rx+w for ry,rx,w in recs); vis+=sky; own_on+=cl&7==pal; f=v1[m]!=(full if sky else cl); e+=f
                        if f and pc and len(D)<4: D.append((hex(CX),hex(CY),'block',bx,by,'tile',hex(v0[m]),'class',cl,'has',v1[m],'sweep',g.rd(0xff92),'ly'))
                p=g.pal()[pal*8:pal*8+8]; p=[p[2*i]|p[2*i+1]<<8 for i in range(4)]; q=bool(vis and p!=want or own_on and p!=own); T["blocks"]+=vis; T["none"]+=not vis
                T["cell"]+=bool(e and pc); T["colour"]+=bool(q and pp); T["late"]+=bool(e or q); pc,pp=e,q
        if seed==0 and k<9: ims.append(("%02x cam %x,%x"%(n,G(g,0xc364),G(g,0xc362)),g.img()))
    return n,seed,T,g.bad(),ims,D or ""
def ctypes_b(g): import ctypes; return ctypes.string_at(L.gb_wram(g.p),0x8000)[0x2100:0x2200]
if __name__=="__main__":
    J=[(2,0),(5,0),(0x11,0),(2,1),(2,2),(2,3),(5,1),(0x12,1),(0x15,2),(0x18,3)]
    with ProcessPoolExecutor(8) as ex: Q=list(ex.map(one,[(sys.argv[1],)+j for j in J]))
    bad=0
    for n,sd,T,b,im,w in Q: f=T["cell"] or T["colour"] or any(b[:2]) or not T["blocks"] ; bad+=bool(f); print("scene %02x seed %d"%(n,sd),T,"bad writes",b,w)
    sheet(sum([(q[4]+[("",Image.new("RGB",(160,144)))]*9)[:9] for q in Q[:3]],[]),sys.argv[2],9,1); print("FAIL %d"%bad if bad else "PASS")
