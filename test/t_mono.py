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
        if d or va!=vb or A.oam()!=B_.oam(): bad.append(('%d:%02x.%d'%(t,i,sub),z,d[:6])); break
print(bad if bad else 'ok')
