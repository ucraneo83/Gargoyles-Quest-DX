import sys,collections; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
IDX={}
for a in range(0x18000,0x20000,16): IDX.setdefault(R[a:a+16],[]).append(hex(a))
print('shot kinds in rom: action code uses df13..; tiles by slot')
for lv in range(4):
    g=boot('build/gq-dx.gb',1); g.brk(-1); warp(g,0,2,0,0); 
    for f in range(470): 
        g.run(1); 
    for ad in (0xdf0e,0xdf13,0xdf14,0xdf16,0xdf38): g.wr(ad,lv)
    def slots(): return {h:(g.rd(0xc200+h*256+0xe),g.rd(0xc200+h*256+0xf)) for h in range(24) if g.rd(0xc200+h*256)&1}
    a=slots(); g.run(4,'b'); out=collections.Counter()
    for t in range(16):
        g.run(1); b=slots()
        for h,v in b.items():
            if h not in a: out[(h,hex(v[0]),v[1])]+=1
    o=g.oam(); v=g.vram(0); px=g.rd(0xc212)
    print(lv,dict(out),[(o[i*4+1],o[i*4],hex(o[i*4+2]),o[i*4+3]&7,IDX.get(v[o[i*4+2]*16:][:16])) for i in range(40) if 0<o[i*4]<160 and 24<o[i*4+1]-8-px<90])
from sprites import *
for a in range(0x08,0x1e):
    try: print('%02x'%a,[[('%02x'%p[2]) for p in frame(f)] for f in dict.fromkeys(anim(a))][:4])
    except Exception as e: pass
