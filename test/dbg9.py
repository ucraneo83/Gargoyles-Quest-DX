import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
for rom in ('roms/gq1.gb','build/gq-dx.gb'):
    g=boot(rom,0); warp(g,0,0x20,0,0); g.brk(0x1965); print(rom)
    for i in range(9):
        r=g.run(60)
        if not r: break
        hl=g.reg('h')*256+g.reg('l'); print('  loader hl %04x next %s df00 %02x frame %d sp %04x ret %04x'%(hl,bytes(g.rd(hl+k) for k in range(5)).hex(),g.rd(0xdf00),g.reg('frame'),g.reg('sp'),g.rd(g.reg('sp'))|g.rd(g.reg('sp')+1)<<8))
