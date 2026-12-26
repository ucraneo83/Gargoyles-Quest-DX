# Firebrand's body in every pose of the stages, put together from the tiles in the rom as the colour machine shows them: no loose bit of him (a red piece of less than
# four dots that touches nothing), and no light line left round him. t_limbs.py rom
import sys; sys.path[:0]=["core","test","tools"]; from sprites import *; import redraw, fringe
rom=open(sys.argv[1],"rb").read(); T={}; p=0x24000        # bank 9: address (high, low), 16 bytes; 0 ends
while rom[p]: T[(rom[p]&31)*16+(rom[p+1]>>4)]=rom[p+2:p+18]; p+=18
for n in redraw.PARTNER.values(): T.pop(n,None)       # the wing's own tiles (test/t_arms.py): in bank 0 these numbers are other parts of him
FB={0x40+i:0x1c000+16*i for i in range(0x90)}; WING=set(redraw.HERO.values())
def dec(d): return np.array([[(d[2*y]>>(7-x)&1)|(d[2*y+1]>>(7-x)&1)<<1 for x in range(8)] for y in range(8)])
# his anklets: a band (row, column of its dots) with black before and behind, in every pose; until build 14 the legs were filled with red. A band is no loose bit
BAND={0xa1:[(5,2),(5,3)],0xa2:[(5,0),(5,1)],0xa4:[(5,2),(5,3),(5,6),(5,7)],0xa7:[(3,6)],0xa8:[(3,0),(5,0)],0xaa:[(2,1),(3,0)],0xab:[(3,2)],0x5d:[(5,2),(5,3)],0x5e:[(5,0),(5,1)],0x51:[(4,0),(5,1)],0xac:[(4,7)],0x53:[(4,7)],0x58:[(1,2),(2,2)]}
gone=[]
for v,z in BAND.items():
    g=dec(T[v]) if v in T else gfx(FB[v]); b=lambda y,x:not(0<=y<8 and 0<=x<8) or g[y][x]==1
    if any(g[y][x]<2 or not any(b(y+u,x+w) and b(y-u,x-w) for u,w in((1,0),(0,1),(1,1),(1,-1))) for y,x in z) and any(g[y][x]<2 or not(b(y-1,x) and b(y+1,x) or b(y,x-1) and b(y,x+1) or b(y-1,x-1) and b(y+1,x+1) or b(y-1,x+1) and b(y+1,x-1)) for y,x in z): gone.append('%02x'%v)
# spitting fire at the wall: the shape below him is his other wing (palette 7, colour 3), not a black leg
if sum(int((dec(T[v])==3).sum()) for v in(0xb5,0xb6) if v in T and v in WING)<20: gone.append('other wing')
# clinging: behind his head stands his raised arm with the bracelets, in both reds (dark only until build 15); no wing over it (until build 14)
for v in(0xb8,0xbb):
    g=dec(T[v]) if v in T else gfx(FB[v])
    if v in WING or int((g[2:5]>=2).sum())<{0xb8:9,0xbb:6}[v] or int((g[2:5]==3).sum())<1 or int((g[2:5]==2).sum())<4: gone.append('raised arm %02x'%v)
# and it reaches his head, sideways (until build 16 it was two loose blocks before a black sky)
if (dec(T[0xb7])[2:4,5:]<2).any() or (dec(T[0xb8])[2:4,:3]<2).any() or (dec(T[0xb9])[2,3:]<2).any() or (dec(T[0xb9])[1,4:]<2).any() or dec(T[0xaf])[2,5]: gone.append('arm not joined')
# nothing of him ends as loose dots on the rock: the last column over the wall is empty, the one before it only outline (until build 15 there were bits of a hand and a foot)
for v in(0x48,0x58):
    g=dec(T[v]) if v in T else gfx(FB[v])
    if g[:,7].any() or (g[:,6]>1).any(): gone.append('dots on the wall %02x'%v)
# below the tip of the folded wing hung a black dot, seen before a sky that is not black; at his hip in the long step a blue line
for v,z in{0xa2:(3,7),0xa5:(1,7),0xa8:(0,7),0x5e:(2,6)}.items():
    if dec(T[v])[z]: gone.append('dot below the wing %02x'%v)
if (dec(T[0x9b])[7]==3).any() or (dec(T[0x5e])[0,3:5]==3).any() or 0xab in WING: gone.append('blue at the hip')
LEG={v:{y for y,x in z} for v,z in BAND.items()}; LEG.update({**{v:set(range(8)) for v in(0x48,0xb8,0xb9,0xbb)},0xa7:{1,2,3,4,5},0xa8:{3,4,5},0x50:{3,4,5},0x51:{3,4,5,6},0x52:{2,3,4,5,6},0xa5:{5},0x57:{1,2},0xad:{4,5},0xb5:{1,2,3},0xb6:{2},0x54:{4,5}})
bad=0; n=0
for a in range(0,10):
    for i,f in enumerate(anim(a)[:8]):
        fr=frame(f)
        if any(q[2] not in FB for q in fr): continue
        n+=1; own={}; red=set(); y0=min(q[0] for q in fr); x0=min(q[1] for q in fr); G={}
        for y,x,v,at in reversed(fr):
            g=dec(T[v]) if v in T else gfx(FB[v])
            for b in range(8):
                for c in range(8):
                    k=g[7-b if at&0x40 else b][7-c if at&0x20 else c]
                    if k: z=(y+b,x+c); G[z]=k; own[z]=(v,7-b if at&0x40 else b); (red.add if k>=2 and not(v in WING and k==3) else red.discard)(z)
        left=set(red)
        while left:
            c=[left.pop()]
            for y,x in c:
                for u in(-1,0,1):
                    for w in(-1,0,1):
                        z=(y+u,x+w)
                        if z in left: left.remove(z); c.append(z)
            if len(c)<4 and not any(own[z][1] in LEG.get(own[z][0],()) for z in c): bad+=1; print("pose %02x.%d: a loose bit of %d dots at %s"%(a,i,len(c),[(y-y0,x-x0) for y,x in c]))
light=0         # what is picked up: no light line round it in either of its two pictures
for a in(0x17,0x18,0x19,0x1a):
    for i,f in enumerate(anim(a)[:2]):
        G={}
        for y,x,v,at in reversed(frame(f)):
            g=dec(T[v]) if v in T else gfx(FB[v])
            for b in range(8):
                for c in range(8):
                    k=g[7-b if at&0x40 else b][7-c if at&0x20 else c]
                    if k: G[(y+b,x+c)]=k
        e=[z for z,k in G.items() if k==3 and any((z[0]+u,z[1]+w) not in G for u,w in fringe.N4)]; light+=len(e)>4
        if len(e)>4: print("pickup %02x.%d: %d light dots at its edge"%(a,i,len(e)))
print("faults in his pictures (anklet missing, arm, wing, dots)",gone); bad+=len(gone); print("poses",n,"loose bits",bad,"pickups with a light line",light); bad+=light; print("FAIL" if bad or n<15 else "PASS")
