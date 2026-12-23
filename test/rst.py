import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
for rom in ('roms/gq1.gb','build/gargoyles-quest-dx.gbc'):
    for bp in (0x100,0x101,0x150,0x15e,0x161,0x185):
        g=boot(rom,0); warp(g,0,0x22,0,0); g.brk(bp); r=g.run(700); sp=g.reg('sp'); print(rom[-8:],hex(bp),r,'frame',g.reg('frame'),'sp',hex(sp),'ret?',hex(g.rd(sp)|g.rd(sp+1)<<8),'c26a',g.rd(0xc26a),'bank',g.reg('bank'))
