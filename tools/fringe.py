"""The original draws a light line round its characters, white on white there, to part them from dark places. In colour that line is a coloured fringe.
fringe.py poses.pkl [pictures] : finds it in every pose recorded in play (test/collect.py) and writes tools/fringe.txt, one row mask of 8 bytes for each
tile (rom address). src/mask.asm takes these dots off when a tile is loaded, in colour only."""
import sys,os,pickle,collections; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import numpy as np; from gqmap import R,gfx,region,tileset,ACTION,TOWNS
HERE=os.path.dirname(os.path.abspath(__file__))
N4=[(-1,0),(1,0),(0,-1),(0,1)]; N8=N4+[(-1,-1),(-1,1),(1,-1),(1,1)]
# pictures (animation numbers) that keep it: shots, sparks and bursts, which have to be seen well; READY; the gates of the map; platforms and chains
KEEP={0x0d,0x0f,0x13,0x17,0x18,0x19,0x1a,0x1e,0x21,0x24,0x2a,0x3e,0x42,0x43,0x45,0x48,0x58,0x59,0x70,0x99}
FEET={0x50,0x51,0x94,0x95}      # pictures of the winged boss and of the big green one in the rooms: the toes, light and outside the outline, are no line
ARM={0x8b}          # the ghost from the side: his sleeve is nothing but line
WHOLE={0x40,0x41,0x45,0x46,0x4a,0x4f}      # the last boss and the king with their arms, the brute, the fish: drawn without that line; what is light at their edge are fingers, claws and fins
BITS={0x31}         # the eye: its rays are single dots
HALF={(6,0x22,'01'),(0x25,0x22,'01'),(0x2f,0x3f,'01'),(0x2f,0x40,'01'),(0x45,0x64,'04'),(0x46,0x66,'04'),(0x46,0x67,'04')}      # caught while their tiles were still coming in: type, animation, stage
KEEPA=[(0x1c000,0x1cc00),(0x1d9e0,0x1da00)]      # Firebrand in the stages (tools/redraw.py) and his shots
def compose(ps):    # colour numbers of the whole pose, and which dot of which tile stands there
    y0=min(p[0] for p in ps)-2; x0=min(p[1] for p in ps)-2; h=max(p[0] for p in ps)-y0+10; w=max(p[1] for p in ps)-x0+10; g=np.zeros((h,w),int); o={}
    for y,x,a,at in reversed(ps):
        if not a: continue
        t=gfx(a)
        for b in range(8):
            for c in range(8):
                sy,sx=(7-b if at&0x40 else b),(7-c if at&0x20 else c)
                if t[sy,sx]: q=(y-y0+b,x-x0+c); g[q]=t[sy,sx]; o[q]=(a,sy,sx)
    return g,o
def flood(ok,start):
    h,w=ok.shape; E=np.zeros((h,w),bool); todo=[start]
    while todo:
        y,x=todo.pop()
        if 0<=y<h and 0<=x<w and not E[y,x] and ok[y,x]: E[y,x]=True; todo+=[(y+a,x+b) for a,b in N4]
    return E
def fringe(g):
    E=flood(g==0,(0,0)); h,w=g.shape; H=np.zeros((h,w),bool)
    for y in range(1,h-1):
        for x in range(1,w-1):
            if g[y,x]>=2 and any(E[y+a,x+b] and g[y-a,x-b]==1 for a,b in N8): H[y,x]=True
    # what is left over of the line: light dots that hang on nothing but the outside and the black
    L=(g>=2)&~H; seen=np.zeros((h,w),bool)
    for y in range(1,h-1):
        for x in range(1,w-1):
            if L[y,x] and not seen[y,x]:
                c=[(y,x)]; seen[y,x]=True
                for u,v in c:
                    for a,b in N8:
                        q=(u+a,v+b)
                        if L[q] and not seen[q]: seen[q]=True; c.append(q)
                if len(c)<=2 and all(any(E[u+a,v+b] or H[u+a,v+b] for a,b in N4) for u,v in c) and any(E[u+a,v+b] for u,v in c for a,b in N8):
                    for q in c: H[q]=True
    while True:         # and dots that stick out of it, with nothing round them any more
        X=[(y,x) for y in range(1,h-1) for x in range(1,w-1) if g[y,x]>=2 and not H[y,x] and sum(E[y+a,x+b] or H[y+a,x+b] for a,b in N8)>=5]
        if not X: return H
        for q in X: H[q]=True
def alone(g,H): n=int((g>=2).sum()); return n>0 and H.sum()>.62*n      # little more than that line: it is the thing itself
def gone(M,a,y,x): return a in M and not M[a][y]&(0x80>>x)
def pieces(g,o,M):  # what is light and hangs together
    left={q for q,(a,y,x) in o.items() if g[q]>=2 and not gone(M,a,y,x)}; L=[]
    while left:
        c=[left.pop()]
        for y,x in c:
            for a,b in N8:
                if (y+a,x+b) in left: left.remove((y+a,x+b)); c.append((y+a,x+b))
        L.append(c)
    return L
def inside(P,M):    # dots taken off although black stands between them and the line outside: they are part of the body (its ribs, fingertips, soles). Not those that are the line in another pose
    yes=set(); no=set()
    for ps,ids in P.items():
        if all((i[1],i[2],i[4]) in HALF for i in ids): continue
        g,o=compose(ps); E=flood(g==0,(0,0)); left={q for q,(a,y,x) in o.items() if g[q]>1 and gone(M,a,y,x)}
        while left:
            c=[left.pop()]
            for y,x in c:
                for a,b in N4:
                    if (y+a,x+b) in left: left.remove((y+a,x+b)); c.append((y+a,x+b))
            (no if any(E[y+a,x+b] for y,x in c for a,b in N4) else yes).update(o[q] for q in c)
    return {z for z in yes-no if z[1:] not in MORE.get(z[0],[])}
def grounds():      # tiles that also stand on a background
    B=set()
    for t,n,sub in ACTION+TOWNS+[(0,0x21,0)]:
        if (t,n)==(0,0x22): continue
        T=tileset(t,n,sub); B|={T[v if v>=128 else v+256] for v in map(int,np.unique(region(t,n,sub))) if (v if v>=128 else v+256) in T}
    return B
def limbs(H,a):
    if a in FEET: H[-9:]=False
    if a in ARM: H[6:13,:7]=False
def masks(P):
    yes=collections.Counter(); no=collections.Counter(); B=grounds(); lone=[]
    for ps,ids in P.items():
        if all((i[1],i[2],i[4]) in HALF for i in ids): continue
        if all(i[2] in KEEP for i in ids): continue       # where they share a tile with a creature, the creature goes first
        g,o=compose(ps); H=fringe(g)
        if alone(g,H) and not all(i[1] in WHOLE for i in ids): lone.append((min(ids),int(H.sum()),int((g>=2).sum()))); continue
        if all(i[1] in WHOLE for i in ids): H[:]=False
        limbs(H,min(ids)[2])
        for q,z in o.items():
            if g[q]>=2: (yes if H[q] else no)[z]+=1
    M={}
    for z,n in yes.items():
        a,y,x=z
        if n>=no[z] and a not in B and not any(l<=a<h for l,h in KEEPA): M.setdefault(a,[255]*8)[y]&=~(0x80>>x)
    bits={}; firm=set()         # what hung on the line only, one to three dots, would stand alone now: it goes too, unless it is part of something elsewhere
    for ps,ids in P.items():
        if all(i[2] in KEEP or i[1] in WHOLE or (i[1],i[2],i[4]) in HALF for i in ids): continue
        if min(ids)[2] in FEET|ARM: continue
        g,o=compose(ps); c0,c1=pieces(g,o,{}),pieces(g,o,M); small={q for c in c0 if len(c)<4 for q in c}; n=g.copy()
        for q,(a,y,x) in o.items():
            if gone(M,a,y,x): n[q]=0
        E=flood(n==0,(0,0))
        for c in c1:
            out=len(c)<4 and not set(c)<=small and not all(i[2] in BITS for i in ids) and any(E[y+a,x+b] for y,x in c for a in(-2,-1,0,1,2) for b in(-2,-1,0,1,2) if 0<=y+a<g.shape[0] and 0<=x+b<g.shape[1])
            for q in c: (bits.__setitem__(o[q],1) if out else firm.add(o[q]))
    for z in bits:
        a,y,x=z
        if z not in firm and a not in B and not any(l<=a<h for l,h in KEEPA): M.setdefault(a,[255]*8)[y]&=~(0x80>>x)
    print('loose bits',len(bits),'left because they belong to something elsewhere',len(set(bits)&firm))
    back=inside(P,M); print('put back, inside the outline',len(back))
    for a,y,x in back: M[a][y]|=0x80>>x
    M={a:m for a,m in M.items() if m!=[255]*8}
    same={}             # some tiles stand twice or more in the rom; the recording knows only the first
    for a in range(0x18000,0x20000,16): same.setdefault(R[a:a+16],[]).append(a)
    for a,m in list(M.items()):
        for b in same[R[a:a+16]]:
            if b not in B and not any(l<=b<h for l,h in KEEPA): M[b]=m
    return M,B,lone
def shots(P):       # shots, sparks and bursts would be too small without their light line: it becomes the middle colour (3 -> 2), unless hardly any light would be left
    D={}; B=grounds(); same={}
    for a in range(0x18000,0x20000,16): same.setdefault(R[a:a+16],[]).append(a)
    for ps in P:
        g,o=compose(ps); E=flood(g==0,(0,0)); e=[q for q in o if g[q]==3 and any(E[q[0]+a,q[1]+b] for a,b in N8)]; n=int((g==3).sum())-len(e)
        if n<4 or n<.2*len(e): continue
        for q in e:
            a,y,x=o[q]
            for b in same[R[a:a+16]]:
                if b not in B: D.setdefault(b,[255]*8)[y]&=~(0x80>>x)
    return D
# Firebrand on the map from the side: dots of the line in the gap between his leg and his wing, shut in on nearly every side, and a black one hanging from the wing's tip (seen by the user)
MORE={0x18940:[(4,4)],0x18950:[(3,3),(4,5)],0x18970:[(4,4),(4,5),(5,4),(5,5)]}
def load(low=0):
    M={int(l[0],16):bytes.fromhex(l[1]) for l in (l.split() for l in open(HERE+'/fringe.txt') if l[0]!='#') if (len(l)>2)==bool(low)}
    for a,z in MORE.items():
        if not low: b=bytearray(M[a]); [b.__setitem__(y,b[y]&~(0x80>>x)) for y,x in z]; M[a]=bytes(b)
    return M
def shown(a,M,D):   # the 16 bytes of a tile as they are loaded
    b=R[a:a+16]; m=M.get(a,b'\xff'*8); d=D.get(a,b'\xff'*8); return bytes(b[i]&m[i//2]&(d[i//2] if i%2==0 else 255) for i in range(16))
def layout():       # index (2048 bytes, as the class table), bases of its 8 pages, masks: for bank 11, masks from $4100
    M=load(); D=load(1); assert not set(M)&set(D); ix=bytearray(2048); bases=b''; body=b''
    for p in range(8):
        n=0; seen={}; bases+=(0x4100+len(body)).to_bytes(2,'little')
        for k in range(256):
            a=0x18000+(p*256+k)*16; m=M.get(a) or D.get(a)
            if m is None: continue
            if m not in seen: n+=1; seen[m]=n; body+=m
            ix[p*256+k]=seen[m]+(128 if a in D else 0)      # bit 7: the first of the two bit planes only, colour 3 becomes 2
        assert n<0x7c,n
    import redraw
    for k,a in enumerate(redraw.SMALL): assert not ix[(a-0x18000)>>4]; ix[(a-0x18000)>>4]=0x7c+k      # not a mask: the picture itself is another one
    assert 0x4100+len(body)<=0x57f0,len(body); return bytes(ix),bases,body
if __name__=='__main__':
    A=pickle.load(open(sys.argv[1],'rb')); P={}
    Q={tuple(v) for k,v in A.items() if k[0]=='s'}
    for k,v in A.items():
        if k[0]!='s' and tuple(v) not in Q: P.setdefault(tuple(v),[]).append(k)
    M,B,lone=masks(P); D={a:m for a,m in shots(Q).items() if a not in M}; print('shots',len(Q),'tiles darkened',len(D)); open(HERE+'/fringe.txt','w').write('# tile: rows of dots that stay (tools/fringe.py)\n'+''.join('%05x %s\n'%(a,bytes(m).hex()) for a,m in sorted(M.items()))+''.join('%05x %s darker\n'%(a,bytes(m).hex()) for a,m in sorted(D.items())))
    print('poses',len(P),'tiles with a fringe',len(M),'dots',sum(8-bin(r).count('1') for m in M.values() for r in m),'also on a background',len({p[2] for ps in P for p in ps}&B))
    print('left alone',lone)
    if len(sys.argv)>2:
        import colors as C; from PIL import Image,ImageDraw; I=[]
        for ps,ids in sorted(P.items(),key=lambda z:min(z[1])):
            g,o=compose(ps); k=min(ids)
            if max(g.shape)>100 or all(any(l<=p[2]<h for l,h in KEEPA) for p in ps): continue
            im=[np.full((*g.shape,3),(20,20,20),np.uint8) for _ in(0,1)]
            for q,(a,y,x) in o.items():
                c=C.rgb(C.OBJ[C.oklass(a)&7][{1:0,2:1,3:2}[int(g[q])]]); im[0][q]=c
                if not(a in M and not M[a][y]&(0x80>>x)): im[1][q]=c
            if (im[0]!=im[1]).any(): I.append(('%d%02x a%02x.%d %s'%k,Image.fromarray(np.hstack(im))))
        s=[i for i in I if i[1].width<=88 and i[1].height<=36]; l=[i for i in I if i not in s]; pg=[]
        for n,Lx,W,H_,c,per in(('s',s,180,86,9,126),('l',l,300,170,5,40)):
            for p in range(0,len(Lx),per):
                X=Lx[p:p+per]; S=Image.new('RGB',(W*c,H_*((len(X)+c-1)//c)),(70,70,110)); d=ImageDraw.Draw(S)
                for i,(t,im) in enumerate(X): z=2 if im.width*2<=W-4 and im.height*2<=H_-12 else 1; S.paste(im.resize((im.width*z,im.height*z),0),(i%c*W+2,i//c*H_+12)); d.text((i%c*W+2,i//c*H_),t,fill=(255,255,0))
                S.save('%s_%s%d.png'%(sys.argv[2],n,p//per)); pg.append((n,p//per,S.size))
        print('changed poses',len(I),pg)
