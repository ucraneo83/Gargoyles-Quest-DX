import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
for rom in ('roms/gq1.gb','build/gq-dx.gb'):
    g=boot(rom,0); print(rom,'IE at 01e1',g.rd(0xffff),'LCDC',hex(g.io()[0x40]),'frame',g.reg('frame'),'ly',g.reg('ly'),'df00..',[hex(g.rd(0xdf00+i)) for i in range(16)])
    g.log((WR,),0xffff,0xffff); warp(g,0,0x20,0,60)
    print([('%05x'%e[2],e[4],'f',e[5],'ly',e[6]) for e in g.ev()][:12]); print('sp',hex(g.reg('sp')),'pc',hex(g.reg('pc')))
for i in (0x1f,0x20,0x21): 
    from gqmap import *; q=w16(0x19a6+2*i); print(hex(i),hex(q),R[q:q+20].hex())
