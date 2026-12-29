# the first stage's tree: holding on to its trunk (both sides, still and shooting) nothing of him is blue; standing on its top nothing blinks and the
# hole's rim (placed there by the game) is not seen. Nothing of him is an enemy's blue; of his wings only the other one below him when he spits fire; never over the wall.
# ceiling: the pale blocks of the second half are the grey of the wall. t_cling.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; from route import *; from foes import put,lst
import numpy as np
from sprites import frame,anim
def to(rom,n,sub,pos):      # flown through the open passages
    g=boot(rom,1); warp(g,0,n,sub,0)
    for i in range(280): g.run(1); g.rd(0xc20a) and alive(g)
    x,y=G(g,0xc206),G(g,0xc203); O=openmap(n,sub); cell=lambda x,y:(max(0,(y-16)//8),(x-8)//8); r,c=path(O,cell(x,y),cell(*pos)); k=0; n0=0
    while k<len(r) and n0<9000:
        ty,tx=r[k][0]*8+20,r[k][1]*8+12; s=lambda d:max(-1,min(1,d))
        if abs(tx-x)<2 and abs(ty-y)<2: k+=1; continue
        cx,cy=G(g,0xc364),G(g,0xc362); wx=max(0,min(x-0x58,O.shape[1]*8-160)); wy=max(0,min(y-0x58,O.shape[0]*8-128))
        setp(g,0xc364,cx+s(wx-cx)); setp(g,0xc362,cy+s(wy-cy)); x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1); n0+=1
    return g
def ceiling(rom):       # as after a lost life: the stage, then its second half
    g=boot(rom,1); warp(g,0,0,0,280); warp(g,0,0,1,200); t=__import__("ctypes").string_at(L.gb_wram(g.p),0x8000)[0x2100:0x2200]; v0,v1=g.vram(0),g.vram(1); from gqmap import R
    bad=[] if v0[0x1740:0x1780]==R[0x1ef40:0x1ef80] else ["the second half's tiles are not there"]; n=0
    for m in range(0x1800,0x1c00):
        if 0x74<=v0[m]<0x78: n+=1; v1[m]&7!=5 and bad.append("palette %d"%(v1[m]&7))
    return "ceiling",n,sorted(set(bad+[] if n else ["no block seen"])),[("ceiling",g.img())]*4,1
import redraw; WINGT={0xb6,0x46,*redraw.WALLP.values()}      # the wings' palette on a wall: the wing below him when he spits fire; holding on, the tip below his face and the three sprites behind arm, head and feet
def job(a):
    rom,what=a
    if what=="ceiling": return ceiling(rom)
    pos={"left":(0x174,0x118),"right":(0x1c4,0x138),"top":(0x198,0xf0)}[what]; g=to(rom,0,0,pos); bad=set(); ims=[]; n=0; poses=set()
    if what=="top":
        g.run(60); r=lst(g)[(4,2)]; b=put(g,r,4,2,r[4]|r[5]<<8,r[2]|r[3]<<8); rim=0; seen={}
        for f in range(240):
            alive(g); g.run(1); x,y=G(g,0xc206)-G(g,0xc364),G(g,0xc203)-G(g,0xc362)
            if not(g.rd(b)&1 and g.rd(b+9)==4): bad.add("the rim is gone"); break
            if f>8:
                seen.setdefault(g.img().crop((x-24,y-24,x+24,y+30)).tobytes(),f); o=g.oam(); v=[g.vram(0),g.vram(1)]; tile=[(o[i*4+2],o[i*4+3]) for i in range(40) if 0<o[i*4]<160 and G(g,b+6)-G(g,0xc364)-16<=o[i*4+1]-8<G(g,b+6)-G(g,0xc364)+16]
                n+=1
            if f in(20,21,22,23): ims.append((what+" %d"%f,g.img()))
        if len(seen)>1: bad.add("%d pictures while he stands still"%len(seen))
        return what,n,sorted(bad),ims,g.rd(0xc20e)
    same=last=0; side="right" if what=="left" else "left"
    for f in range(150):
        alive(g); g.run(1,"a+"+side if f<24 and what=="left" else "a" if f in(1,2,3) else side if f<60 else "b" if f%20<4 else "")
        a=g.rd(0xc20e); (a in(8,9)) and poses.add(a); same=same+1 if a in(8,9) and a==last else 0; last=a
        if same>2:
            n+=1; o=g.oam()
            x,y=G(g,0xc206)-G(g,0xc364),G(g,0xc203)-G(g,0xc362)
            for i in range(40):
                yy,xx,t,at=o[i*4:i*4+4]
                if abs(yy-16-y+4)<22 and abs(xx-8-x+4)<22 and 0x40<=t<0xc0 and (at&7==2 or at&7==7 and t not in WINGT): bad.add("tile %02x palette %d"%(t,at&7))
        if same>4:
            im=np.array(g.img()).astype(int); q=im[max(0,y-34):y+6,max(0,x-34):x+34]; near=lambda c:(np.abs(q-np.array(c)).sum(-1)<=14); w=near((90,115,156)); red=near((181,49,32))|near((254,129,112))
            if a==8:
                if w.sum()!=17: bad.add("%d blue dots while he clings, not the 17 of the border of his wing parts"%w.sum())      # until build 24 none: the wing parts were black, not to be seen before black
            elif w.sum()<5: bad.add("wing of %d dots"%w.sum())
            if w.any() and red.any():
                a,b=np.nonzero(w.any(0))[0],np.nonzero(red.any(0))[0]
                if (a.max()>b.max() if what=="left" else a.min()<b.min()): bad.add("the wing is over the wall")
        if f in(58,62,63,66): ims.append((what+" %d"%f,g.img()))
    if poses!={8,9}: bad.add("poses met %s"%sorted(poses))
    return what,n,sorted(bad),ims,poses
if __name__=="__main__":
    with ProcessPoolExecutor(3) as e: R=list(e.map(job,[(sys.argv[1],w) for w in("left","right","top","ceiling")]))
    for w,n,b,i,p in R: print(w,n,"pictures",b or "ok",p)
    sheet(sum([r[3] for r in R],[]),sys.argv[2],4,3); print("FAIL" if any(r[2] for r in R) else "PASS")
