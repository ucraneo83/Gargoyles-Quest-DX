import sys; sys.path[:0]=['tools']; from sprites import *
T={0x40+i:0x1c000+16*i for i in range(0x90)}; CH='.#oW'
def pose(fr):
    xs=[p[1] for p in fr]; ys=[p[0] for p in fr]; w,h=max(xs)-min(xs)+8,max(ys)-min(ys)+8; A=[['.']*w for _ in range(h)]
    for y,x,v,at in reversed(fr):
        g=gfx(T[v]); g=g[:,::-1] if at&0x20 else g; g=g[::-1] if at&0x40 else g
        for b in range(8):
            for c in range(8):
                if g[b][c]: A[y-min(ys)+b][x-min(xs)+c]=CH[g[b][c]]
    return A,sorted((y-min(ys),x-min(xs),'%02x%s'%(v,'f' if at&0x20 else '')) for y,x,v,at in fr)
seen=set()
for a in range(0,10):
    for f in dict.fromkeys(anim(a)):
        fr=frame(f); k=tuple(fr)
        if k in seen or any(p[2] not in T for p in fr): continue
        seen.add(k); A,L=pose(fr); print('anim %02x f%d'%(a,f),' '.join('%s@%d,%d'%(n,y,x) for y,x,n in L))
        for y,r in enumerate(A): print('%2d '%y+'|'.join(''.join(r[i:i+8]) for i in range(0,len(r),8)))
