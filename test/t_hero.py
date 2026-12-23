# Firebrand and his shots, all levels: in play no hero or shot sprite tile may have the plain blue palette unless it is a wing tile
import sys,random; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *; import redraw, colors as C
IDX={}
for a in list(range(0x1c000,0x1cc00,16))+[0x1d9e0,0x1d9f0]: IDX.setdefault(R[a:a+16],a)
WING={0x1c000+16*(int(x,16)-0x40) for x in '82 85 88 60 61 62 63 80 8c a6 ba 4f 5f'.split()}
SHOT=[a for lo,hi in((0x1d9f0,0x1da00),(0x1cba0,0x1cbe0),(0x1c920,0x1c940),(0x1c9c0,0x1c9e0),(0x1c8e0,0x1c900),(0x1c960,0x1c980),(0x1ca00,0x1ca20),(0x1cbe0,0x1cc00)) for a in range(lo,hi,16)]
ims=[]; bad=set(); n=0; shots=set()
for lv in range(4):
    g=boot(sys.argv[1],1); s=g.save(); warp(g,0,2 if lv<2 else 0,0,0); g.wr(0xdf38,lv); g.wr(0xdf16,lv); g.run(1)
    for q in range(46): g.wr(0xdf38,lv); g.wr(0xdf16,lv); g.run(10)
    if lv: g.wr(0xc7af,0x90+lv+0x0f); g.wr(0xc7b0,0); g.run(30)
    r=random.Random(lv)
    for z in range(160):
        g.wr(0xdf15,2); g.wr(0xdf38,lv); g.run(4,r.choice(['b','b','a','right','right+a','left','b','a','','']))
        o,v=g.oam(),g.vram(0)
        for i in range(40):
            y,x,t,at=o[i*4:i*4+4]
            if not(0<y<160 and 0<x<168): continue
            a=IDX.get(v[t*16:t*16+16]); 
            if a is None or not any(v[t*16:t*16+16]): continue
            n+=1; p=at&7
            if a in SHOT: shots.add((lv,hex(a),p)); (p!=1 and bad.add((lv,'shot',hex(a),p)))
            elif 0x1c000<=a<0x1c800 and p==2 and a not in WING: bad.add((lv,'body',hex(a),p))
            elif a in redraw.HERO and at&15!=15: bad.add((lv,'mixed',hex(a),at))
        if z in(9,40,41): ims.append(('lv%d'%lv,g.img()))
print('hero sprites checked',n,'bad',sorted(bad),'\nshots',sorted(shots))
sheet(ims,sys.argv[2],6)
