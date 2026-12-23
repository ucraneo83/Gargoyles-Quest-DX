import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
g=boot('build/gq-dx.gb',0); warp(g,0,0x20,0,0); g.brk(0x267); print('brk',g.run(60),'a',hex(g.reg('a')),'lcdc',hex(g.io()[0x40]),'bytes',g.rd(0x267),g.rd(0x268),[hex(g.rd(0x38+i)) for i in range(3)],'sp',hex(g.reg('sp')),'hCGB',hex(g.rd(0xff8a)),'IE',g.rd(0xffff))
for a in range(0x9c2,0xb10): pass
g.log((3,),0,0); g.brk(0x26b); r=g.run(3); print('to 26b',r,'a',hex(g.reg('a')),'lcdc',hex(g.io()[0x40]),'ev',[(hex(e[2]),hex(e[3]),hex(e[4])) for e in g.ev()][:12],'sp',hex(g.reg('sp')))
print('stack',[hex(g.rd(0xc0f0+i)) for i in range(16)],'hram',[hex(g.rd(0xff80+i)) for i in range(24)])
