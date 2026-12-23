import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
g=boot(); s=g.save(); bad=[]
for t,n,sub in ACTION+TOWNS:
    g.load(s); warp(g,t,n,sub,40 if t else 420); vr=g.vram(); T=tileset(t,n,sub)
    e=[i for i in range(256,384) if i in T and vr[i*16:i*16+16]!=R[T[i]:T[i]+16]]; un=[i for i in range(256,384) if i not in T]
    M=region(t,n,sub); io=g.io(); cx=g.rd(0xc364)|g.rd(0xc365)<<8; cy=g.rd(0xc362)|g.rd(0xc363)<<8
    ok=tot=0
    for y in range(2,14):
        for x in range(1,19):
            v=vr[0x1800+((io[0x42]//8+y)%32)*32+(io[0x43]//8+x)%32]; Y,X=(cy//8+y),(cx//8+x)
            X%=256;Y%=256
            if Y<M.shape[0] and X<M.shape[1]: tot+=1; ok+=M[Y,X]==v
    if ok<tot or tot<200 or e: bad.append((t,hex(n),sub,int(ok),tot,len(e),len(un),'cam %04x %04x'%(cx,cy),M.shape))
print('scenes',len(ACTION+TOWNS),'not exact:',bad)
