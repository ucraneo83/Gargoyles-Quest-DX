import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
g=boot('roms/gq1.gb',0); g.log((COV,)); warp(g,0,0x22,0,700); c=g.cov(); print('header bytes run as code:',[hex(x) for x in range(0xf0,0x153) if c[x]])
first=min(x for x in range(0x100,0x150) if c[x]); g=boot('roms/gq1.gb',0); warp(g,0,0x22,0,0); g.brk(first); g.run(700); sp=g.reg('sp'); print('entry',hex(first),'sp',hex(sp),'near',[hex(g.rd(sp-2+i)|g.rd(sp-1+i)<<8) for i in range(0,6,2)],'regs',[hex(g.reg(r)) for r in 'abcdehl'])
