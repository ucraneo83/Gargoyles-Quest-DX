# slopes before a wall (build 27; wish of the user, as the native version, Firebrand ReComp, color_layer.c: gq_behind): where a wall stands beside a slope, the slope's empty
# half shows that wall going on and no black triangle: a dot left of the rock's outline is the same dot of the block beside it (or above it). On the Game Boy Color this is
# done in the first of the block's four tiles, which holds most of the half (25 of 41 dots in the city, 33 of 45 in the fifth stage); the small corners of the second and third
# tile stay black, their tiles have no colour to spare. Where the night is beside a slope (one block of the city), the half is black.
# Every dot of every slope that is whole on the screen is worked out from the video memory (map, tiles of both banks, palettes) on flights past all four slopes of the first
# stage and all eight ramps of the fifth. t_behind.py rom [out.png]
import sys; sys.dont_write_bytecode=True; sys.path[:0]=["core","test","tools"]; from route import *; import redraw
rgb5=lambda c:(lambda t:t[0]|t[1]<<5|t[2]<<10)([min(31,round(v*31/255)) for v in C.rgb(c)])
SH=[0x6c>>2*i&3 for i in range(4)]; RISE=[16,16,14,11,9,8,8,7,6,4,3,3,2,1,0,0]; SLOPE=0x1ea40; WALLS=(0x1ea80,0x1eb00)
def want(MAP,T,by,bx):      # 16 by 16 colours of the slope block at this place of the map
    blk=lambda r,c:(bgtile(T,int(MAP[(2*r)%MAP.shape[0],(2*c)%MAP.shape[1]])) or 0)&~63; pic=lambda a:SH_[redraw.picture([[a]])]
    SH_=np.array(SH); rock=pic(SLOPE); P=C.SETS["city"]; out=np.zeros((16,16),int); behind=next((a for a in(blk(by,bx-1),blk(by-1,bx)) if a in WALLS),None); w=pic(behind) if behind else None
    for y in range(16):
        for x in range(16): out[y,x]=rgb5(P[C.ROCK][rock[y,x]]) if x>=RISE[y] else rgb5(P[C.SPIKE][w[y,x]]) if behind and x<8 and y<8 else rgb5(0x0f)
    return out,behind
RAMP=[11,10,10,9,9,8,7,6,5,4,3,2,1,0,0,0]
def want4(MAP,T,by,bx):     # the ramp of the fifth stage: its first tile as the native version (wall 1fb80 behind), the corners of the second and third black
    SH_=np.array(SH); pic=lambda a:SH_[redraw.picture([[a]])]; rock=pic(0x19500); w=pic(0x1fb80); P=C.SETS["temple"]; out=np.zeros((16,16),int)
    behind=(bgtile(T,int(MAP[2*by,2*bx-2])) or 0)&~63; assert behind==0x1fb80
    for y in range(16):
        for x in range(16): out[y,x]=rgb5(P[C.ROCK][rock[y,x]]) if x>=RAMP[y] else rgb5(P[C.FAR][w[y,x]]) if x<8 and y<8 else rgb5(0x0f)
    return out,behind
def shown(g,by,bx):         # the same block as the video memory has it
    v=(g.vram(0),g.vram(1)); p=g.pal(); out=np.zeros((16,16),int)
    for k in range(4):
        m=0x1800+((by*2+(k>>1))&31)*32+((bx*2+(k&1))&31); t=v[0][m]; a=v[1][m]; d=v[a>>3&1][(t if t>=128 else 256+t)*16:][:16]
        for y in range(8):
            for x in range(8): i=(d[2*y]>>(7-x)&1)|(d[2*y+1]>>(7-x)&1)<<1; out[(k>>1)*8+y,(k&1)*8+x]=p[(a&7)*8+2*i]|p[(a&7)*8+2*i+1]<<8
    return out
def one(a):
    rom,n=a; g=boot(rom,1); warp(g,0,n,0,0); MAP=region(0,n); T=tileset(0,n); ims=[]; A0,wf=(SLOPE,want) if n==0 else (0x19500,want4)
    S=[(r,c) for r in range(MAP.shape[0]//2) for c in range(MAP.shape[1]//2) if (bgtile(T,int(MAP[2*r,2*c])) or 0)&~63==A0]; W={b:wf(MAP,T,*b) for b in S}; N={b:[0,0] for b in S}; last={b:0 for b in S}
    for i in range(280): g.run(1); g.rd(0xc20a) and alive(g)
    x,y=G(g,0xc206),G(g,0xc203); O=openmap(n,0); H8,W8=O.shape; cell=lambda x,y:(min(H8-1,max(0,(y-16)//8)),min(W8-1,max(0,(x-8)//8))); s=lambda d:max(-1,min(1,d)); mode=g.rd(0xdf01); fr=0
    for by,bx in sorted(S,key=lambda b:b[1]):
        for k,(ex,ey) in enumerate([(bx*16-150,by*16+8),(bx*16+8,by*16-24),(bx*16+170,by*16+8),(bx*16+8,by*16-24)]):
            for c in path(O,cell(x,y),cell(max(16,ex),max(24,ey)))[0]:
                ty,tx=c[0]*8+20,c[1]*8+12
                while abs(tx-x)>1 or abs(ty-y)>1:
                    cx,cy=G(g,0xc364),G(g,0xc362); setp(g,0xc364,cx+s(max(0,min(x-0x58,W8*8-160))-cx)); setp(g,0xc362,cy+s(max(0,min(y-0x50,H8*8-128))-cy))
                    x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1); fr+=1
                    if g.rd(0xdf01)!=mode: return n,N,W,g.bad(),ims,"left the stage"
                    if g.rd(0xc669)!=0x6c or fr%2: continue
                    io=g.io(); CX,CY=G(g,0xc364),G(g,0xc362)
                    if CX&255!=io[0x43] or CY&255!=io[0x42] or g.rd(0xff92): continue
                    v0=g.vram(0)
                    for b in S:
                        r,q=b
                        if not(0<=q*16-CX<=144 and 0<=r*16-CY<=96): last[b]=0; continue
                        if any(v0[0x1800+((r*2+(j>>1))&31)*32+((q*2+(j&1))&31)]!=MAP[r*2+(j>>1),q*2+(j&1)] for j in range(4)): continue
                        f=int((shown(g,r,q)!=W[b][0]).sum()); N[b][0]+=1; N[b][1]+=bool(f and last[b]); last[b]=f
            if k==1: ims.append(("%02x block %d,%d: %s"%(n,by,bx,"wall %05x"%W[(by,bx)][1] if W[(by,bx)][1] else "night"),g.img()))
    return n,N,W,g.bad(),ims,""
if __name__=="__main__":
    with ProcessPoolExecutor(2) as ex: Q=list(ex.map(one,[(sys.argv[1],n) for n in(0,4)]))
    bad=0
    for n,N,W,b,im,w in Q:
        for k in sorted(N): f=N[k][1] or N[k][0]<20; bad+=bool(f); bad+=len(N)!=(8 if n else 4); print("scene %02x slope at row %d, column %d (%s): seen whole in %d pictures, wrong in %d"%(n,k[0],k[1],"wall" if W[k][1] else "night",N[k][0],N[k][1]))
        bad+=any(b[:2]) or bool(w); print("scene %02x"%n,"bad writes",b,w)
    if len(sys.argv)>2: sheet(Q[0][4]+Q[1][4],sys.argv[2],4,2)
    print("FAIL %d"%bad if bad else "PASS")
