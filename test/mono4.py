import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
rom='build/gargoyles-quest-dx.gbc'; h=open(rom,'rb').read().index(bytes.fromhex('afea67c276c9'),0x9c2)+4
A=boot('roms/gq1.gb',0);B_=boot(rom,0); warp(A,0,0x22,0,0);warp(B_,0,0x22,0,0); A.brk(0x94);B_.brk(h)
for z in range(180): A.run(400);B_.run(400)
wa,wb=A.wram(),B_.wram(); d=[q for q in range(0x2000) if wa[q]!=wb[q]]
print(len(d),[(hex(0xc000+q),hex(wa[q]),hex(wb[q])) for q in d[:14]],'...',[(hex(0xc000+q),hex(wa[q]),hex(wb[q])) for q in d if 0xa0<=q<0x100])
for g in (A,B_):
    sp=g.reg('sp'); print('sp',hex(sp),'stack',[hex(g.rd(sp+i)|g.rd(sp+i+1)<<8) for i in range(0,10,2)],'c26a',g.rd(0xc26a),'halt pc',hex(g.reg('pc')))
ims=[]
for n,g in (('org',A),('new',B_)):
    g.brk(-1)
    for i in range(8): g.run(60); ims.append(('%s +%d'%(n,60*i+60),g.img()))
sheet(ims,sys.argv[1],8)
