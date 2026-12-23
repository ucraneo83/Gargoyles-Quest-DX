import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *; import pickle,random
k,n=int(sys.argv[1]),int(sys.argv[2]); g=boot(); s=g.save(); out={}
for j,(t,i,sub) in enumerate(ACTION+TOWNS):
    if j%n!=k: continue
    g.load(s); warp(g,t,i,sub,60); T=tileset(t,i,sub); r=random.Random(j)
    for z in range(120):
        g.run(8,r.choice(['right','right','right+a','left','a','b','right+b','up','down']))
        for h in range(24):
            b=0xc200+h*256
            if g.rd(b)&1:
                key=(t,g.rd(b+0xe),g.rd(b+0xf)); 
                if key not in out: out[key]=(i,sub)
pickle.dump(out,open('out/ch%d.pkl'%k,'wb'))
