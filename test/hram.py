# dynamic: HRAM touched, lowest SP, player tile sources; aggregated from memory snapshots (fast)
import sys,random,collections; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
k,n=int(sys.argv[1]),int(sys.argv[2]); g=boot(); s=g.save(); IDX={R[a:a+16]:a for a in range(0x18000,0x20000,16)}; PL=collections.Counter(); lo=0xffff; touched=set(); pal=set()
base=[g.rd(0xff8a+i) for i in range(0x75)]
for j,(t,i,sub) in enumerate(ACTION+TOWNS):
    if j%n!=k: continue
    g.load(s); g.wr(0xff8a,0x5a); warp(g,t,i,sub,60); r=random.Random(j); g.log((RD,WR),0xff8a,0xfffe)
    for z in range(90):
        g.run(8,r.choice(['right','right','right+a','left','a','b','right+b','up','down'])); lo=min(lo,g.reg('sp')); pal.add((g.rd(0xc669),g.rd(0xc66a),g.rd(0xc66b)))
        o=g.oam(); v=g.vram(); cx=g.rd(0xc211); cy=0
        if z%5==0:
            sx,sy=g.rd(0xc212),g.rd(0xc211)
            for q in range(40):
                y,x,tn,at=o[q*4:q*4+4]
                if abs(x-8-sx)<20 and abs(y-16-sy)<24 and x: PL[(t,hex((IDX.get(v[tn*16:tn*16+16]) or 0)>>6<<6),at&0x10)]+=1
    touched|={e[3] for e in g.ev()}
print('HRAM',sorted(map(hex,touched)),'sp',hex(lo),'pal',sorted('%02x/%02x/%02x'%p for p in pal)); print('PL',PL.most_common(22))
