import sys,collections,pickle; sys.path[:0]=['tools']; from gqmap import *; from PIL import ImageDraw
SP=sys.argv[1]
def quads(scenes):
    U=collections.OrderedDict()
    for t,n,sub in scenes:
        M=region(t,n,sub); T=tileset(t,n,sub); Q=M[::2,::2]
        for v,c in zip(*np.unique(Q,return_counts=True)):
            a=tuple(bgtile(T,(int(v)+k)&255) for k in range(4)); e=U.setdefault(a,[0,set(),int(v)]); e[0]+=int(c); e[1].add((t,n,sub))
    return U
def show(U,out,cols=16,s=3):
    G=np.array([(255,255,255),(170,170,170),(85,85,85),(0,0,0)],np.uint8); lut=G[[BGP>>(2*i)&3 for i in range(4)]]
    K=sorted(U,key=lambda a:(a[0] or 0)); W=16*s+6; H=16*s+13
    S=Image.new('RGB',(cols*W,((len(K)+cols-1)//cols)*H),(120,40,40)); d=ImageDraw.Draw(S)
    for i,a in enumerate(K):
        g=np.vstack([np.hstack([gfx(a[0]),gfx(a[1])]),np.hstack([gfx(a[2]),gfx(a[3])])])
        S.paste(Image.fromarray(lut[g]).resize((16*s,16*s),0),(i%cols*W+2,i//cols*H+11)); d.text((i%cols*W+2,i//cols*H),'%05x'%(a[0] or 0),fill=(255,255,0))
    S.save(out); return K
A=quads([x for x in ACTION if x[1] not in(0x21,0x22)]); B=quads(TOWNS)
print('action quads',len(A),'town quads',len(B))
ka=show(A,SP+'/qa.png'); kb=show(B,SP+'/qb.png')
pickle.dump((A,B),open('out/quads.pkl','wb'))
nc=[a for a in list(A)+list(B) if any(x is None or a[0] is None or x-a[0]!=16*i for i,x in enumerate(a))]; print('non-consecutive',len(nc))
sets=collections.defaultdict(list)
for x in ACTION: sets[tuple(sorted(tileset(*x).items()))].append(x)
print('distinct action tile sets',len(sets)); 
for v in sets.values(): print([('%02x'%n)+('u' if s else '') for _,n,s in v],end=' ')
print(); st=collections.defaultdict(list)
for x in TOWNS: st[tuple(sorted(tileset(*x).items()))].append('%02x'%x[1])
print('distinct town sets',len(st),list(st.values()))
print('bank free (trailing ff/00 runs):',[ (b,len(R[b*0x4000:b*0x4000+0x4000])-len(R[b*0x4000:b*0x4000+0x4000].rstrip(b'\xff\x00'))) for b in range(8)])
