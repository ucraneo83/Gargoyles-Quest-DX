import sys,random,collections; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
g=boot('build/gq-dx.gb',1); s=g.save()
for sc in ((0,0,0),(0,8,0)):
    g.load(s); warp(g,*sc[:2],sc[2],1); r=random.Random(1); log=[]; prev=0
    for f in range(700):
        g.run(1,'right' if (f//40)%3 else 'right+a'); v0,v1=g.vram(0),g.vram(1); io=g.io(); w=C.string_at(L.gb_wram(g.p),0x3000); b=w[0x2100:0x2200]
        if not io[0x40]&0x80: continue
        bad=[(y,x,v0[m],v1[m],b[v0[m]]) for y in range(18) if y*8<io[0x4a] for x in range(20) for m in [0x1800+(((io[0x42]>>3)+y)&31)*32+(((io[0x43]>>3)+x)&31)] if v1[m]!=b[v0[m]]]
        k=(len(bad),g.rd(0xff92)>0)
        if k!=prev: log.append((f,'n',len(bad),'sweep',g.rd(0xff92),'bgp',hex(g.rd(0xc669)),'c690',g.rd(0xc690),bad[:2])); prev=k
    print(sc); print('\n'.join(map(str,log[:22])))
