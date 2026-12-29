# Firebrand's body in every pose of the stages, put together from the tiles in the rom as the colour machine shows them: no loose bit of him (a red piece of less than
# four dots that touches nothing), and no light line left round him. t_limbs.py rom
import sys; sys.path[:0]=["core","test","tools"]; from sprites import *; import redraw, fringe
rom=open(sys.argv[1],"rb").read(); T={}; p=0x24000        # bank 9: address (high, low), 16 bytes; 0 ends
while rom[p]: T[(rom[p]&31)*16+(rom[p+1]>>4)]=rom[p+2:p+18]; p+=18
dec_=lambda d:np.array([[(d[2*y]>>(7-x)&1)|(d[2*y+1]>>(7-x)&1)<<1 for x in range(8)] for y in range(8)])
UN={t:dec_(T[n]) for t,n in redraw.PARTNER.items() if n in T}
for n in redraw.PARTNER.values(): T.pop(n,None)       # the wing's own tiles (test/t_arms.py): in bank 0 these numbers are other parts of him
WW={t:T.pop(n,None) for t,n in redraw.WALLP.items()}      # holding on to a wall: his wing's parts behind head, arm and feet (redraw.WALL)
FB={0x40+i:0x1c000+16*i for i in range(0x90)}; WING=set(redraw.HERO.values())
def dec(d): return np.array([[(d[2*y]>>(7-x)&1)|(d[2*y+1]>>(7-x)&1)<<1 for x in range(8)] for y in range(8)])
# his anklets: a band (row, column of its dots) with black before and behind, in every pose; until build 14 the legs were filled with red. A band is no loose bit
BAND={0xa1:[(5,2),(5,3)],0xa2:[(5,0),(5,1)],0xa4:[(5,2),(5,3),(5,6),(5,7)],0xa7:[(3,6)],0xa8:[(3,0),(5,0)],0xaa:[(2,1),(3,0)],0xab:[(3,2)],0x5d:[(5,2),(5,3)],0x5e:[(5,0),(5,1)],0x51:[(4,0),(5,1)],0xac:[(4,7)],0x53:[(4,7)],0x58:[(1,5),(2,5)]}
gone=[]
for v,z in BAND.items():
    g=dec(T[v]) if v in T else gfx(FB[v]); b=lambda y,x:not(0<=y<8 and 0<=x<8) or g[y][x]==1
    if any(g[y][x]<2 or not any(b(y+u,x+w) and b(y-u,x-w) for u,w in((1,0),(0,1),(1,1),(1,-1))) for y,x in z) and any(g[y][x]<2 or not(b(y-1,x) and b(y+1,x) or b(y,x-1) and b(y,x+1) or b(y-1,x-1) and b(y+1,x+1) or b(y-1,x+1) and b(y+1,x-1)) for y,x in z): gone.append('%02x'%v)
# spitting fire at the wall: the shape below him is his other wing (palette 7, colour 3), with its form: black in the original is wing, its light lines are black, none is red,
# and no blue dot touches the sky but at the tile's edge
g,o=dec(T[0xb6]),gfx(FB[0xb6]); z=[(y,x) for y in range(8) for x in range(8) if (g[y][x]==3)!=(redraw.hero(0xb6)[y][x]==3)]      # since build 25 not filled with blue: its border and lines blue, the inside black (wish of the user)
if 0xb6 not in WING or not 8<=(g==3).sum()<=30 or (g[1:]==2).any() or (dec(T[0xb5])[:3,6:]>1).any(): gone.append('other wing')
if z or any(o[y][x] and g[y][x] not in(1,3) for y in range(2,7) for x in range(7)): gone.append('other wing: form %s'%z)
for v_,g_ in [*((v,dec(T[v])) for v in redraw.HERO.values() if v in T),*UN.items()]:      # no area of his wings is filled with blue (until build 24: the inner part of the open wings, the wing below him at a wall)
    if any(g_[y][x]==3 and all(g_[y+a][x+b]==3 for a,b in((1,0),(-1,0),(0,1),(0,-1))) for y in range(1,7) for x in range(1,7)): gone.append('wing %02x: an area filled with blue'%v_)
# a light dot alone before his face, spitting fire and shooting (the line round him)
if dec(T[0x8f])[7,4]: gone.append('dot before the face')
# clinging: behind his head stands his raised arm with the bracelets, in both reds (dark only until build 15); no wing over it (until build 14)
for v in(0xb8,0xbb):
    g=dec(T[v]) if v in T else gfx(FB[v])
    if v in WING or int((g[2:5]>=2).sum())<{0xb8:9,0xbb:6}[v] or int((g[2:5]==3).sum())<1 or int((g[2:5]==2).sum())<4: gone.append('raised arm %02x'%v)
# as long as in the original: it begins two dots behind his head, and the thin line of the elbow goes down to his shoulder (build 17: on to the head, build 16: loose blocks)
g=lambda v:dec(T[v]); a,b,c,d=g(0xb7),g(0xb8),g(0xb9),g(0xbb); o,q,z=gfx(FB[0xb7]),gfx(FB[0xb8]),gfx(FB[0xbb])
for v_ in redraw.WALL:       # the wing's parts: nothing in his own tile, blue in the sprite behind it, black in the original; no other dot of the tile is touched
    m_=g(v_); w_=WW[v_] is not None and dec(WW[v_]); k_=set(redraw.WALL[v_])
    if w_ is False or any((m_[y,x]!=0 or w_[y,x]!=3 or gfx(FB[v_])[y,x]!=1) if (y,x) in k_ else w_[y,x]!=0 for y in range(8) for x in range(8)): gone.append('wing part behind %02x'%v_)
for v_,m_ in((0xb7,a),(0xb8,b)):
    for y_,x_ in redraw.WALL[v_]: m_[y_,x_]=1
if (a[2:5,5:]!=o[2:5,5:]).any() or (b[4:7,0]!=q[4:7,0]).any() or (c[2,5:]<2).any() or (c[2,1:5]>1).any() or (c[3,6:]<2).any() or g(0xaf)[2,5] or g(0xaf)[3,6]: gone.append('raised arm: length')
# his bracelet on that arm: every black line across it, and what is between them, dot for dot as in the original
if (b[2:4,:7]!=q[2:4,:7]).any() or (b[4,1:7]!=q[4,1:7]).any() or (d[2:5,:4]!=z[2:5,:4]).any(): gone.append('raised arm: bracelet')
# his hand and foot flat on the wall, each whole with its black line: the last two columns as in the original, but for the light line between them (build 15 had some of their dots,
# build 16 and 17 none)
for v,no in((0x48,{(5,6),(6,5),(6,7)}),(0x58,set())):
    g,o=dec(T[v]),gfx(FB[v])
    if any(g[y][x]!=(0 if (y,x) in no else o[y][x]) for y in range(8) for x in(6,7)): gone.append('hand or foot on the wall %02x'%v)
if any(dec(T[v])[5:,7].tolist()!=[1,2,3] for v in(0xb8,0xbb)): gone.append('fingers on the wall')
# below the tip of the folded wing hung a black dot, seen before a sky that is not black; at his hip in the long step a blue line
for v,z in{0xa2:(3,7),0xa5:(1,7),0xa8:(0,7),0x5e:(2,6)}.items():
    if dec(T[v])[z]: gone.append('dot below the wing %02x'%v)
if (dec(T[0x9b])[7]==3).any() or (dec(T[0x5e])[0,3:5]==3).any() or 0xab in WING: gone.append('blue at the hip')
LEG={v:{y for y,x in z} for v,z in BAND.items()}; LEG.update({**{v:set(range(8)) for v in(0x48,0x58,0xb8,0xb9,0xbb)},0xb7:{2,3,4},0xa7:{1,2,3,4,5},0xa8:{3,4,5},0x50:{3,4,5},0x51:{3,4,5,6},0x52:{2,3,4,5,6},0xa5:{5},0x57:{1,2},0xad:{4,5},0xb5:{1,2,3},0xb6:{2},0x54:{4,5}})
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
