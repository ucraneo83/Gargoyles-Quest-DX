# on a mono Game Boy the new rom must run exactly as the original: same work ram, video ram and picture
import sys,random; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
import re,subprocess
rom,k,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); H=open(rom,'rb').read(); H=H.index(bytes.fromhex('afea67c276c9'),0x9c2)+4; A=boot('roms/gq1.gb',0); B_=boot(rom,0); sa,sb=A.save(),B_.save(); bad=[]
for j,(t,i,sub) in enumerate(ACTION+TOWNS):
    if j%n!=k: continue
    A.load(sa);B_.load(sb);warp(A,t,i,sub,0);warp(B_,t,i,sub,0);r=random.Random(j); A.brk(0x94); B_.brk(H)
    for z in range(int(sys.argv[4]) if len(sys.argv)>4 else 700):     # one step = one pass of the main loop, compared at its halt
        if z%9==0: b=r.choice(['right','right','right+a','left','a','b','right+b','up','down','start'])
        ra,rb=A.run(400,b),B_.run(400,b)
        if z%5: continue
        wa,wb=A.wram(),B_.wram()
        d=[hex(0xc000+q) for q in range(0x2000) if wa[q]!=wb[q] and not 0xa0<=q<0x100]
        va,vb=A.vram(),B_.vram()
        if va[0x1988:0x198d]==bytes.fromhex('9091929391'): va,vb=[v[:0x1980]+v[0x19e0:] for v in(va,vb)]      # the title: its menu lines stand elsewhere on purpose
        # one dot of grass in the sand of the world map (tiles 28-31) is sand (108-111) on purpose, tools/build.py. It stays in the video ram behind a door, so the swap is let through
        # everywhere, and the maps are compared below: it is in those two blocks and no other
        vb=vb[:0x1800]+bytes(p if q-p==80 and 28<=p<32 else q for p,q in zip(va[0x1800:],vb[0x1800:]))
        d=[q for q in d if not(0xc37a<=int(q,16)<0xc398 and wa[int(q,16)-0xc000]==28 and wb[int(q,16)-0xc000]==108)]      # the blocks waiting to be drawn
        if d or va!=vb or A.oam()!=B_.oam(): bad.append(('%d:%02x.%d'%(t,i,sub),z,d[:6])); break
import gqmap as Q
for t,i,sub in ACTION+TOWNS:
    Q.R=open('roms/gq1.gb','rb').read(); a=region(t,i,sub); Q.R=open(rom,'rb').read(); c=region(t,i,sub); D={(int(y)//2,int(x)//2) for y,x in np.argwhere(a!=c)}
    if D-({(39,55),(47,49)} if t==1 and (i==0 or i>0x14) else set()): bad.append(('map %d:%02x.%d'%(t,i,sub),len(D)))
print(bad if bad else 'ok')
