import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
ims=[]
for rom,m in (('roms/gq1.gb',0),('build/gq-dx.gb',1)):
    g=boot(rom,m); s=g.save()
    for n in (0x20,0x22):
        g.load(s); g.brk(-1); g.wr(0xdf01,0); g.wr(0xdf02,n); g.wr(0xdf06,0); g.wr(0xdf2d,1); L.gb_setpc(g.p,0x590)
        for f in (90,60,100,150,200): g.run(f); ims.append(('%s %02x f%d sc%x bgp%02x'%(rom[-6:-3],n,g.reg('frame'),g.rd(0xff8b),g.rd(0xc669)),g.img()))
sheet(ims,sys.argv[1],5)
g=GB('build/gq-dx.gb',1); g.run(300); g.press('start',6,200); v=g.vram(0); IDX={}
for a in range(0x18000,0x20000,16): IDX.setdefault(R[a:a+16],a)
print('title scene %02x'%g.rd(0xff8b), 'set entries', [R[w16(0x19a6+2*k):w16(0x19a6+2*k)+14].hex() for k in (0x23,0x24,0x25)])
for y in range(18): print('%2d'%y,' '.join('%02x'%v[0x1800+y*32+x] for x in range(20)))
g.press('down',6,10); g.press('start',6,120); print('password scene %02x'%g.rd(0xff8b)); v=g.vram(0)
for y in range(18): print('%2d'%y,' '.join('%02x'%v[0x1800+y*32+x] for x in range(20)))
T=tileset(0,0x24); print({hex(k):hex(T[k]) for k in sorted(T) if k%16==0})
