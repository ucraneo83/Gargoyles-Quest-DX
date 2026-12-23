import pickle,glob,collections
A={};B=collections.Counter()
for f in glob.glob('out/wr*.pkl'):
    H,b,_=pickle.load(open(f,'rb')); B+=b
    for k,h in H.items():
        a=A.setdefault(k,[0,0xffff,0,set(),set()]); a[0]+=h[0];a[1]=min(a[1],h[1]);a[2]=max(a[2],h[2]);a[3]|=h[3];a[4]|=h[4]
for k,h in sorted(A.items()): print(k,h[0],'%04x-%04x'%(h[1],h[2]),len(h[3]),sorted(h[4]),sorted(h[3])[:3])
for k,v in sorted(B.items()): print('pal town=%d bgp=%02x obp0=%02x obp1=%02x'%k,v)
