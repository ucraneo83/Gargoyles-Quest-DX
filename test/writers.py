# all code that writes VRAM / LCDC / palettes, over many scenes with random play. args: shard nshards
import sys,random,collections,pickle; sys.path[:0]=['core','test']; from gb import *; from warp import *
k,n=int(sys.argv[1]),int(sys.argv[2]); H={}; BG=collections.Counter()
g=boot(); s=g.save()
jobs=[(0,i,0) for i in range(0x23)]+[(0,i,1) for i in range(5)]+[(1,i,0) for i in range(0x2c)]
for j,(t,i,sub) in enumerate(jobs):
    if j%n!=k: continue
    g.load(s); g.log((0,1,3)); warp(g,t,i,sub,1); R=random.Random(j)
    for z in range(110):
        b=R.choice(['right','right','left','up','down','a','b','right+a','start','select','right+b','a'])
        g.run(R.choice([4,12,30]),b); g.run(3)
        BG[(t,g.rd(0xc669),g.rd(0xc66a),g.rd(0xc66b))]+=1
        for ty,pc,rom,ad,v,fr,ly,m in g.ev():
            if ty==3 and ad not in (0xff40,0xff4f): continue
            key=('%s %05x'%(['tile','map','','lcdc'][ty],rom)); h=H.setdefault(key,[0,0xffff,0,set(),set()])
            h[0]+=1; h[1]=min(h[1],ad); h[2]=max(h[2],ad); h[3].add((t,i,sub)); h[4].add('v' if m==1 else 'off' if not g.io()[0x40]&0x80 or ly==0 else 'm%d'%m)
pickle.dump((H,BG,g.cov() ),open('out/wr%d.pkl'%k,'wb'))
