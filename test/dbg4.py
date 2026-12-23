import sys,random,collections; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
g=boot('roms/gq1.gb',0); s=g.save(); N=collections.Counter()
for sc in ((0,0x19,0),(0,0x1c,0),(0,0x14,0)):
    g.load(s); warp(g,*sc[:2],sc[2],0); g.brk(0xa5a)
    for f in range(1200):
        if g.run(1): 
            n=0
            while g.rd(0xca68+n)!=0xff and n<250:n+=1
            N[(sc,n,hex(g.rd(0xca66)|g.rd(0xca67)<<8) if len(N)<6 else '')]+=1; g.brk(-1); g.run(1); g.brk(0xa5a)
print(N.most_common(12))
