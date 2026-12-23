import sys,collections; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
IDX={}
for a in range(0x18000,0x20000,16): IDX.setdefault(R[a:a+16],[]).append(a)
g=boot('build/gq-dx.gb',1); s=g.save(); seen=collections.OrderedDict()
for t,n in ((0,0xa),(0,1),(1,0),(1,1),(1,7)):
    g.load(s); warp(g,t,n,0,460 if not t else 200); 
    for seq in (('start',),('b',),('a',),('select',)):
        for b in seq: g.run(5,b); g.run(70)
        v=g.vram(0); io=g.io()
        if io[0x4a]<144:
            for y in range((144-io[0x4a])//8):
                for x in range(20):
                    c=v[0x1c00+y*32+x]
                    if 128<=c: seen.setdefault((c,tuple(map(hex,IDX.get(v[(0x800 if c>127 else 0x1000)+(c&127)*16:][:16],[0])[:3])),t),[]).append((n,y,x))
for k,p in seen.items():
    if k[0]<0xc0: print('%02x'%k[0],k[1],'t%d'%k[2],p[0],len(p))
