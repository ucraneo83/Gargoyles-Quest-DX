import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
def cov(rom,n):
    g=boot(rom,0); g.log((COV,)); warp(g,0,n,0,500); return g,g.cov()
g0,a=cov('roms/gq1.gb',0x20); _,b=cov('roms/gq1.gb',0)
P=[(0x38,0x40),(0x90,0xa0),(0x101,0x104),(0x9bb,0xb31),(0x195b,0x195e),(0x1988,0x198e),(0x1ff0,0x1ff6)]
print('only in 20, patched area:',[hex(x) for l,h in P for x in range(l,h) if a[x] and not b[x]])
g1,c=cov('build/gq-dx.gb',0x20)
first=[hex(x) for x in range(0x20000) if c[x] and not a[x] and not any(l<=x<h for l,h in P)]
print('new rom runs, original does not:',len(first),first[:20])
# lock step on the main loop halt; show state before the first difference
H=open('build/gq-dx.gb','rb').read().index(bytes.fromhex('afea67c276c9'),0x9c2)+4
A=boot('roms/gq1.gb',0);B_=boot('build/gq-dx.gb',0); warp(A,0,0x20,0,0);warp(B_,0,0x20,0,0);A.brk(0x94);B_.brk(H)
for z in range(400):
    ra,rb=A.run(400),B_.run(400); wa,wb=A.wram(),B_.wram(); d=[hex(0xc000+q) for q in range(0x2000) if wa[q]!=wb[q] and not 0xa0<=q<0x100]
    if d or ra!=rb: print('step',z,ra,rb,'frames',A.reg('frame'),B_.reg('frame'),'pc',hex(A.reg('pc')),hex(B_.reg('pc')),'bank',A.reg('bank'),B_.reg('bank'),d[:12],[(hex(wa[int(x,16)-0xc000]),hex(wb[int(x,16)-0xc000])) for x in d[:6]]); break
