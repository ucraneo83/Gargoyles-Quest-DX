import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
g=boot('build/gq-dx.gb',1); print('bad',g.bad()); g.brk(-1); ims=[]; last=None
def snap(t): ims.append((t+' %02x/%d'%(g.rd(0xff8b),g.rd(0xdf01)&1),g.img()))
g.run(200); snap('begin')
for z in range(60):
    g.press('a',5,25)
    if z%12==11: snap('a%d'%z)
for z in range(70):
    g.run(16,['down','down','right','down','left'][z%5 if z>25 else 0]); g.press('a',4,6)
    sc=(g.rd(0xff8b),g.rd(0xdf01)&1)
    if sc!=last or z%14==0: snap('d%d'%z); last=sc
sheet(ims,sys.argv[1],6)
