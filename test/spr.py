import sys,random,collections,pickle; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
k,n=int(sys.argv[1]),int(sys.argv[2]); S=collections.defaultdict(lambda:[0,set(),set()])
g=boot(); s=g.save(); J=ACTION+TOWNS; OBJ=collections.Counter()
for j,(t,i,sub) in enumerate(J):
    if j%n!=k: continue
    g.load(s); warp(g,t,i,sub,60); T=tileset(t,i,sub); R_=random.Random(j)
    for z in range(150):
        g.run(R_.choice([6,14,24]),R_.choice(['right','right','right+a','left','a','b','right+b','up','down','a'])); 
        if not t: g.wr(0xdf0e+0,g.rd(0xdf0e))
        o=g.oam()
        for q in range(40):
            y,x,v,at=o[q*4:q*4+4]
            if 0<y<160 and 0<x<168: e=S[(T.get(v),at&0x90)]; e[0]+=1; e[1].add((t,i,sub)); e[2].add(v)
        for h in range(24):
            b=0xc200+h*256
            if g.rd(b)&1: OBJ[(t,g.rd(b+0xe),g.rd(b+0xf))]+=1
pickle.dump((dict(S),OBJ),open('out/spr%d.pkl'%k,'wb'))
