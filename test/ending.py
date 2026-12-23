import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
ims=[]
for rom,m in (('roms/gq1.gb',0),('build/gq-dx.gb',1)):
    for k in (1,2):
        g=boot(rom,m); g.brk(-1); sp=g.reg('sp'); g.wr(0xdf39,k); g.wr(sp,0x85); g.wr(sp+1,0x01); L.gb_setpc(g.p,0xed)
        for f in (120,260,500,900): g.run(f); ims.append(('%s end%d f%d sc%02x bad%s'%(rom[-6:-3],k,f,g.rd(0xff8b),g.bad()[0]),g.img()))
sheet(ims,sys.argv[1],8)
