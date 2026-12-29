# the world map as walked: under each of its 24 numbers (at the start, after each road or stage) from its own starting place, random steps; in every second picture the stones, idols and
# craters on the screen have the palette of the ground they stand on, also while the map scrolls (build 23: only under the first number, and only when he stood still). t_walk.py rom
import sys,random; sys.path[:0]=["core","test","tools"]; from warp import *; from gqmap import tileset; import colors as C
GRASS={(y,x+i) for y,x,w in C.PLACES[-1][6] for i in range(w)}; ID={v&255 for v,a in tileset(1,0).items() if a and a&~63 in(0x1e200,0x1e2c0,0x1e300)}
g=boot(sys.argv[1],1); s0=g.save(); seen=bad=0; ex=[]; late={}
for n in [0]+list(range(0x15,0x2c)):
    for seed in(1,2):
        g.load(s0); warp(g,1,n,0,200); r=random.Random(n*8+seed); b=""; G=lambda a:g.rd(a)|g.rd(a+1)<<8
        for z in range(900):
            if z%48==0: b=r.choice(["up","down","left","right"])
            g.run(1,b)
            if g.rd(0xdf01)&3!=1 or g.rd(0xdf03)!=n: break
            if z%2 or g.rd(0xc669)!=0x6c or g.rd(0xff92): continue
            v=g.vram(0); at=g.vram(1); cx,cy=G(0xc364),G(0xc362)
            for y in range((cy+15)//16,(cy+144)//16):
                for x in range((cx+15)//16,(cx+160)//16):
                    q=0x1800+(y&15)*64+(x&15)*2
                    if v[q] in ID:
                        k={at[q+o]&7 for o in(0,1,32,33)}; seen+=1
                        if k!={2 if (y&127,x&127) in GRASS else 5}: bad+=1; len(ex)<8 and ex.append((hex(n),z,(y&127,x&127),k))
print("spots seen",seen,"wrong",bad,ex,"forbidden writes",g.bad()); print("FAIL" if bad or seen<500 or any(g.bad()) else "PASS")
