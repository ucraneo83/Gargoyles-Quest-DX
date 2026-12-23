import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
g=boot('build/gargoyles-quest-dx.gbc',0); warp(g,0,0x22,0,0)
for bp in (0x8628,0x8625,0x150,0x153,0x157,0x15b,0x15e):
    g=boot('build/gargoyles-quest-dx.gbc',0); warp(g,0,0x22,0,0); g.brk(bp); print(hex(bp),g.run(700),g.reg('frame'),hex(g.reg('sp')))
