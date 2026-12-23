import sys,collections; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
for rom in ('roms/gq1.gb','build/gq-dx.gb'):
    g=boot(rom,0); warp(g,0,0x20,0,0); g.log((WR,),0xff80,0xfffe); g.run(60); e=g.ev(); print(rom,len(e),collections.Counter('%05x'%x[2] for x in e).most_common(5), e[:1])
    if e: 
        g=boot(rom,0); warp(g,0,0x20,0,0); g.log((WR,),0xdf00,0xdf40); g.run(e[0][5]-g.reg('frame')+1); ev=g.ev(); print([('%05x'%x[2],hex(x[3]),hex(x[4]),x[5],x[6]) for x in ev][-14:])
