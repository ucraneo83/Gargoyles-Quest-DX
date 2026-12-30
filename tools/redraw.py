"""Tiles drawn a second time for the colour machine (video bank 1); the grey game keeps the originals.
HERO: Firebrand without the light line round him, in his three reds (tools/hero_red.py).
PLACES: castles, caves and statues of the world map (their white is separated from the ground's), the doors of stage 2 (one shade darker)."""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import numpy as np
from gqmap import gfx
# Firebrand (wish of the user, 2026-12-30: "Turn him red again but we must recover the remove border work we did for everything"; chosen from a sheet of all his poses):
# the original's own drawing in his three reds, wings and all, without the light line round him. No blue, no second sprites. tools/hero_red.py has every tile of his as
# the dots that change against the ROM (from the native version, which made it from this project's outline of builds 15 to 27). Until build 27 the wings were blue
# lines on black, drawn here tile by tile (git history).
# Tiles that are drawn again go to video bank 1 under their own number (HERO; hero(t)). Nine tiles have other dots in other poses, told by a second tile of the pose
# that is on the screen too (COND): those drawings lie under spare numbers of bank 1 (ALT: $70-$7f, in bank 0 his shots), or are the ROM's own tile in bank 0, and
# src/pose.asm gives the sprite that number for the one picture. The tiles that tell the pose and those nine are always in bank 1, so that their palette says they are his.
import hero_red as _H
from gqmap import R as _R
SH_=np.array([0x6c>>2*i&3 for i in range(4)])
def _dots(t,x): b=bytes(p^q for p,q in zip(_R[0x1c000+16*(t-0x40):][:16],x)); return np.array([[(b[2*y]>>(7-i)&1)|(b[2*y+1]>>(7-i)&1)<<1 for i in range(8)] for y in range(8)])
DRAW={}             # tile -> [(second tile, drawing)], the one for every other pose (0) last
for _t,_w,_x in _H.HERO_RED: DRAW.setdefault(_t,[]).append((_w,_dots(_t,_x)))
assert all(l[-1][0]==0 and all(w for w,_ in l[:-1]) for l in DRAW.values()) and len(DRAW)==95
SUBJ=[t for t,l in DRAW.items() if len(l)>1]; COND=sorted({w for l in DRAW.values() for w,_ in l if w}); assert len(SUBJ)==9 and len(COND)==4 and not set(SUBJ)&set(COND)
HERO={0x1c000+16*(t-0x40):t for t,l in DRAW.items() if t in SUBJ or t in COND or (l[-1][1]!=gfx(0x1c000+16*(t-0x40))).any()}
def hero(t,rim=True): return DRAW[t][-1][1]
ALT={}              # (tile, second tile) -> (number, palette | 8 for video bank 1)
_free=iter(range(0x70,0x80))
for _t in SUBJ:
    for _w,_d in DRAW[_t][:-1]: ALT[(_t,_w)]=(_t,1) if (_d==gfx(0x1c000+16*(_t-0x40))).all() else (next(_free),9)
def alts(): return {n:next(d for w,d in DRAW[t] if w==cw) for (t,cw),(n,k) in ALT.items() if k==9}      # number of video bank 1 -> drawing
def pose_tables():  # for src/pose.asm: 256 bytes, one for each tile number (low half: the bit of a tile that tells the pose; high half: which of the nine tiles), and their lists
    T=bytearray(256); L=b''; P=[]
    for i,w in enumerate(COND): T[w]=1<<i
    for i,t in enumerate(SUBJ):
        T[t]=(i+1)<<4; P.append(len(L)); L+=b''.join(bytes([1<<COND.index(w),*ALT[(t,w)]]) for w,_ in DRAW[t][:-1])+b'\0'
    return bytes(T),b''.join(bytes([p]) for p in P),L
PARTNER={}; WALLP={}      # (the second sprites of builds 17 to 27 are gone; tests ask for the names)
# what is picked up (extra life, heart, jar, vial) blinks between two pictures, both with a light line round them. Without the line it would be a dot
# smaller all round: the line becomes a dark red edge
ITEMS={t:(a,i) for a,p in((0x17,((0x4b,0x59),(0x5a,0x5b))),(0x18,((0x64,0x65),(0x66,0x67))),(0x19,((0x6e,0x6f),(0x49,0x4a))),(0x1a,((0x68,0x69),(0x6c,0x6d)))) for i,l in enumerate(p) for t in l}
def item(t):
    from sprites import frame,anim; import fringe as F
    ps=[(q[0],q[1],0x1c000+16*(q[2]-0x40),q[3]&0x60) for q in frame(anim(ITEMS[t][0])[ITEMS[t][1]])]; g,o=F.compose(ps); E=F.flood(g==0,(0,0)); r=gfx(0x1c000+16*(t-0x40)).copy()
    for (y,x),(a,ty,tx) in o.items():
        if a==0x1c000+16*(t-0x40) and g[y,x]==3 and any(E[y+u,x+v] for u,v in F.N8): r[ty,tx]=2
    return r
EDGE={0x1c000+16*(t-0x40):t for t in ITEMS}
def edge(t): return item(t)
FRAME=0x1ca40      # square round the chosen shot in the pause panel, loaded as sprite $94: black in the original, white here on the black panel
def enc(g):
    o=bytearray()
    for r in g: o+=bytes([sum((int(v)&1)<<(7-i) for i,v in enumerate(r)),sum((int(v)>>1)<<(7-i) for i,v in enumerate(r))])
    return bytes(o)
RIM=0x1d380     # rim of the flames' hole on one tree top of the first stage: drawn now before, now behind his feet, which blinks. Not shown in that tile set; elsewhere it is a corner of the digger's shots
def picture(rows): return np.vstack([np.hstack([np.vstack([np.hstack([gfx(a),gfx(a+16)]),np.hstack([gfx(a+32),gfx(a+48)])]) for a in r]) for r in rows])
BUILD=[[[0x1e400,0x1e440],[0x1e480,0x1e4c0]],[[0x1e500,0x1e540],[0x1e580,0x1e5c0]],[[0x1e200]],[[0x1e2c0]],[[0x1e680]]]
IDX=lambda a:0x100+(a-0x1e000)//16      # the world tiles are loaded to 9000 from 1e000 on
def building(rows):     # colours: 0 ground, 3 pale, 2 grey, 1 black. White that is not ground becomes pale, pale becomes grey
    p=picture(rows); h,w=p.shape; out=np.zeros_like(p,bool); todo=[(y,x) for y in range(h) for x in range(w) if y in(0,h-1) or x in(0,w-1)]
    while todo:
        y,x=todo.pop()
        if 0<=y<h and 0<=x<w and not out[y,x] and p[y,x]==0: out[y,x]=True; todo+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    q=p.copy(); q[(p==0)&~out]=3; q[p==3]=2
    if rows[0][0]!=0x1e680:     # the shadow they throw to the right, two greys outside the outline, came out in the grey of the walls: left out (the skull has none)
        near=lambda y,x:any(not(0<=y+a<h and 0<=x+b<w) or out[y+a,x+b] for a,b in((1,0),(-1,0),(0,1),(0,-1)))
        todo=[(y,x) for y in range(h) for x in range(w) if p[y,x]>=2 and x>w*.35 and near(y,x)]; seen=set()
        while todo:
            y,x=todo.pop()
            if 0<=y<h and w*.3<x<w and (y,x) not in seen and p[y,x]>=2: seen.add((y,x)); q[y,x]=0; todo+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    left={(y,x) for y in range(h) for x in range(w) if q[y,x]}       # and loose marks of the ground beside them, without any black
    while left:
        c=[left.pop()]
        for y,x in c:
            for a in(-1,0,1):
                for b in(-1,0,1):
                    if (y+a,x+b) in left: left.remove((y+a,x+b)); c.append((y+a,x+b))
        if all(p[z]!=1 for z in c):
            for z in c: q[z]=0
    return q
PLACES={}
def _split(q,rows):
    for i,r in enumerate(rows):
        for j,a in enumerate(r):
            for k in range(4): yy,xx=i*16+(k>>1)*8,j*16+(k&1)*8; PLACES[a+16*k]=(IDX(a)+k if a<0x1f000 else 0x170+(a-0x1ff00)//16+k,q[yy:yy+8,xx:xx+8])
for r in BUILD: _split(building(r),r)
_d=[[0x1ff00,0x1ff40],[0x1ff80,0x1ffc0]]; _p=picture(_d); _split(np.array([3,1,1,2])[_p],_d)     # white->pale, pale->grey, grey->black
# slopes of the burning city: the empty half is the night behind them, black, not the pale colour of the rock
def slope(a):
    p=picture([[a]]); q=p.copy(); out=np.zeros_like(p,bool); todo=[(0,0)] if p[0,0]==0 or p[0,0]==1 and a==0x1ea40 else [(0,15)]
    K=np.array([0x6c>>2*i&3 for i in range(4)])[p]      # shades: 3 = the outline
    while todo:
        y,x=todo.pop()
        if 0<=y<16 and 0<=x<16 and not out[y,x] and K[y,x]!=3: out[y,x]=True; todo+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    assert 60<out.sum()<140,(hex(a),out.sum()); q[out]=[i for i in range(4) if 0x6c>>2*i&3==3][0]; return q
for a in (0x1ea40,0x1ebc0): _q=slope(a); [PLACES.__setitem__(a+16*k,(0x100+(a-0x1e800)//16+k,_q[(k>>1)*8:(k>>1)*8+8,(k&1)*8:(k&1)*8+8])) for k in range(4)]
# The same slope where the grey wall stands beside it (three blocks of the city; wish of the user, 2026-12-30, as in the native version, color_layer.c: gq_behind): its empty
# half shows the wall going on, the same dot of the wall's block. RISE: the first dot of the rock in each row. Here in the first of the four tiles, which is all empty half
# but for one black dot of the rock's outline (25 of the wall's 41 dots): the wall's own tile with that dot, in the wall's palette, in the place of the original tile in video
# bank 0 (src/boot.asm: City). The second and third tile need the rock's two browns, black and the wall's grey: the city has no such palette, and none to spare (its
# palettes also colour the pages of the ending), so their small corners stay black. Bank 1 keeps the slope with the black half, for the block that has the night beside it.
RISE=[16,16,14,11,9,8,8,7,6,4,3,3,2,1,0,0]; BRICK=0x1ea80; SLOPE=0x1ea40
def slope_wall():
    K=np.array([0x6c>>2*i&3 for i in range(4)]); s=picture([[SLOPE]])[:8,:8]; q=picture([[BRICK]])[:8,:8].copy()
    for y in range(8):
        for x in range(RISE[y],8): assert K[s[y,x]]==3; q[y,x]=s[y,x]
    return q
# slope of the fifth stage: the corner above it is the wall behind, black
def ramp():
    p=picture([[0x19500]]); q=p.copy()
    for y,w in enumerate((11,10,10,9,9,8,7,6,5,4,3,2,1,0,0,0)): q[y,:w]=1
    return q
_q=ramp(); RAMP={0x19500+16*k:_q[(k>>1)*8:(k>>1)*8+8,(k&1)*8:(k&1)*8+8] for k in range(4)}
# The same ramp as the native version has it since 0.4.6: the wall behind (1fb80, on all eight ramps) goes on into the corner. Here only in the first of the four tiles, which
# is nearly all corner (33 of the wall's 45 dots): it takes the place of the original tile in video bank 0 and has a palette of its own (src/boot.asm: City; C.SETS temple, 3:
# black, the wall's colour, the rock's two browns for the three dots of rock in it). The second and third tile have rock in four colours: with the wall's that would be five,
# so their corners stay black (six dots of the wall each).
def ramp_wall():
    K=np.array([0x6c>>2*i&3 for i in range(4)]); N=[int(np.argmax(K==v)) for v in range(4)]; r=picture([[0x19500]])[:8,:8]; w=picture([[0x1fb80]])[:8,:8]; q=w.copy(); W=(11,10,10,9,9,8,7,6)
    for y in range(8):
        for x in range(8):
            if x<W[y]: assert K[w[y,x]]<2
            else: assert K[r[y,x]] in(1,2); q[y,x]=N[K[r[y,x]]+1]
    return q
# burning windows: the lights of the frame (two outer dots) are grey, not the colour of the fire. Their tile numbers belong to other redrawn tiles elsewhere,
# so these tiles are written when their stage is loaded (src/extra.asm), and the others again when theirs is
WINDOW=[0x1ee80+16*k for k in range(4)]
def window():
    p=picture([[0x1ee80]]); q=p.copy(); sh=[0x6c>>2*i&3 for i in range(4)]; light,mid=sh.index(0),sh.index(1)
    for y in range(16):
        for x in range(16):
            if (y<2 or x<1 or x>14 or y>14) and p[y,x]==light: q[y,x]=mid
    return [q[(k>>1)*8:(k>>1)*8+8,(k&1)*8:(k&1)*8+8] for k in range(4)]
# spikes of the third stage: the dots of the wall texture around them (light, joined to no spike) go
def clean(a):
    p=picture([[a]]); s=np.array([0x6c>>2*i&3 for i in range(4)])[p]; seen=np.zeros((16,16),bool); q=p.copy()
    for y in range(16):
        for x in range(16):
            if s[y,x]==0 or seen[y,x]: continue
            c=[(y,x)]; seen[y,x]=True
            for u,v in c:
                for m,k in((u,v+1),(u+1,v),(u,v-1),(u-1,v)):
                    if 0<=m<16 and 0<=k<16 and s[m,k] and not seen[m,k]: seen[m,k]=True; c.append((m,k))
            if all(s[u,v]==1 for u,v in c):
                for u,v in c: q[u,v]=0
    return q
# the fire in the windows moves (not in the original): four pictures, written in turn by src/fire.asm. Row where each column of flame begins, and a spark
FLAMES=[([12,11,10,9,11,10,8,9,11,10,11,12],(6,11)),([12,12,11,10,9,11,10,8,9,11,10,11],(6,4)),([11,12,10,11,10,9,11,10,9,10,12,12],(7,9)),([12,10,9,11,12,10,9,8,10,11,9,12],(5,5))]
def fire():         # four pictures of four tiles, 256 bytes
    w=window(); p=np.vstack([np.hstack(w[:2]),np.hstack(w[2:])]); s=SH_[p]; ix=[SH_.tolist().index(k) for k in range(4)]; out=b''
    for tops,(sy,sx) in FLAMES:
        q=p.copy()
        for x in range(2,14):
            for y in range(4,14):
                if s[y,x]==1 or y>=8: q[y,x]=ix[0] if y>=tops[x-2] else ix[2]
        q[sy,sx]=ix[0]
        out+=b''.join(enc(q[(k>>1)*8:(k>>1)*8+8,(k&1)*8:(k&1)*8+8]) for k in range(4))
    return out
SPIKES={}
for a in (0x1fc00,0x1fc40): _q=clean(a); SPIKES.update({a+16*k:_q[(k>>1)*8:(k>>1)*8+8,(k&1)*8:(k&1)*8+8] for k in range(4)})
# dots of the ground or wall texture inside the block of an object take the object's palette and look like stray dots: they go.
# trees of the stages, hedges and trees of the towns, mountains, trees, statue and skulls of the map
SH=np.array([0x6c>>2*i&3 for i in range(4)])
def undot(p):       # colour numbers; loose groups of up to four dots of one shade become ground
    s=SH[p]; seen=np.zeros((16,16),bool); q=p.copy()
    for y in range(16):
        for x in range(16):
            if s[y,x]==0 or seen[y,x]: continue
            c=[(y,x)]; seen[y,x]=True
            for u,v in c:
                for m,k in((u,v+1),(u+1,v),(u,v-1),(u-1,v)):
                    if 0<=m<16 and 0<=k<16 and s[m,k] and not seen[m,k]: seen[m,k]=True; c.append((m,k))
            if len(c)<=4 and len({int(s[z]) for z in c})==1:
                for z in c: q[z]=0
    return q
# the burning city's dead tree: branches in the trunk's palette, black around them (white in the original); the trunk's left edge without its white rests
def branch(a):
    p=picture([[a]]); s=SH[p]; q=p.copy(); out=np.zeros((16,16),bool); todo=[(15,x) for x in range(16)]
    while todo:
        y,x=todo.pop()
        if 0<=y<16 and 0<=x<16 and not out[y,x] and s[y,x]==0: out[y,x]=True; todo+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    for c in ((0,0),(0,15)):
        if s[c]==0: out[c]=True
    q[out]=1; return q
def trunk(a):
    p=picture([[a]]); s=SH[p]; q=p.copy()
    for y in range(16):
        if s[y,0]<2 and s[y,1]==3: q[y,0]=1
    return q
TREE={a:branch(a) for a in (0x1ec80,0x1ecc0,0x1ed40)}; TREE.update({a:trunk(a) for a in(0x1ec00,0x1ec40)})
DOTS=[0x1fb00,0x19d00,0x19d80,0x19dc0,0x1e000,0x1e040,0x1e240,0x1e600,0x1e500,0x1e540,0x1e580,0x1e5c0,0x1e680,0x1e700,0x1e740,0x1e780,0x1e7c0]
# the stone bridge over the pits, on the roads (palette 6, light and dark changed round) and in the first stage (the light greys of the text's palette): without its black outline, the sky
# of the stage right round the stones (wish of the user)
BRIDGE=[0x1d000,0x1d010]
NEW={a:g for a,(t,g) in PLACES.items()}; NEW.update(RAMP); NEW.update({a:np.array([0,0,3,2])[gfx(a)] for a in BRIDGE}); NEW.update(SPIKES); NEW.update(zip(WINDOW,window())); NEW.update({a+16*k:g[(k>>1)*8:(k>>1)*8+8,(k&1)*8:(k&1)*8+8] for a,g in TREE.items() for k in range(4)})      # rom address of a tile -> how it is drawn in colour
for a in DOTS:
    _o=np.vstack([np.hstack([NEW.get(a+16*(2*r+c),gfx(a+16*(2*r+c))) for c in(0,1)]) for r in(0,1)]); _n=undot(_o)
    for k in range(4):
        g=_n[(k>>1)*8:(k>>1)*8+8,(k&1)*8:(k&1)*8+8]
        if a+16*k in NEW or (g!=gfx(a+16*k)).any(): NEW[a+16*k]=g
# gravestones (towns): the loose dots round the stone would be grass, but stand in the stone's tile and had its orange: plain ground
_g=undot(picture([[0x19d40]])); _g[15,8:]=0      # (the dot under its left foot stays: the towns' list of tiles has no room for a fourth tile, tools/build.py)
# boulders (caves): what is round the stone is the cave's floor (C.CAVE: 17, 07, a darker brown), not a box of paving. The tile has the paving's palette for the stone, of which
# only 17 and black suit the floor: its two lighter shades become 17, the third black.
# Rows of the stone, from..to, as in the native version (Firebrand ReComp, color_layer.c)
BOULDER=[(4,10),(3,11),(1,14),(1,16),(2,16),(2,16),(1,16),(1,16),(1,16),(1,16),(1,16),(1,14),(1,14),(2,13),(3,11),(4,7)]
_b=picture([[0x19b40]]); _r=np.array([0,3,2,1])
for _y,(_f,_t) in enumerate(BOULDER):
    for _x in [*range(_f),*range(_t,16)]: _b[_y,_x]=_r[[2,2,3,3][SH[_b[_y,_x]]]]
for _a,_p in((0x19d40,_g),(0x19b40,_b)):
    for k in range(4):
        g=_p[(k>>1)*8:(k>>1)*8+8,(k&1)*8:(k&1)*8+8]
        if (g!=gfx(_a+16*k)).any(): NEW[_a+16*k]=g
# the small Firebrand beside the lives in the pause panel. The original draws him white with black lines on white; with the panel black his lines shone and his body was holes.
# Here his body has the colour and his lines are black: white -> light red, light grey -> red, dark grey -> dark red, black and what is outside him -> black
SMALL=[0x1cb00+16*k for k in range(4)]
def small():
    g=np.vstack([np.hstack([gfx(SMALL[2*r+c]) for c in(0,1)]) for r in(0,1)]); out=np.zeros((18,18),bool); p=np.pad(g,1); todo=[(0,0)]
    while todo:
        y,x=todo.pop()
        if 0<=y<18 and 0<=x<18 and p[y,x]==0 and not out[y,x]: out[y,x]=True; todo+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    n=np.array([3,0,2,1])[g]; n[out[1:-1,1:-1]]=0; return n
def small_tiles(): s=small(); return b''.join(enc(s[y:y+8,x:x+8]) for y in(0,8) for x in(0,8))      # written over the tiles as they are loaded, src/mask.asm
def now(a,t,n):     # the bridge has no outline in the first stage
    return np.where(gfx(a)==1,0,gfx(a)) if a in BRIDGE and (t,n)==(0,0) else NEW[a]
_want=None
def want():         # palette set -> {tile number of video bank 1: 16 bytes}
    global _want
    if _want is None:
        import colors as C; from gqmap import tileset,region,ACTION,TOWNS
        _want={}
        for t,n,sub in ACTION+TOWNS+[(0,0x21,0)]:
            w=_want.setdefault(C.setof(n+(0x30 if t else 0x60 if sub else 0)),{})
            if (t,n)==(0,0x22): continue
            on={int(v) if v>=128 else int(v)+256 for v in np.unique(region(t,n,sub))}      # only what stands on the map: some sets are loaded with tiles that are not used
            for v,a in tileset(t,n,sub).items():
                if v in on and a in NEW: assert v>=128 and (v>=256 or v not in [*HERO.values(),*EDGE.values(),*alts(),0x94]) and w.get(v,b'')in(b'',enc(now(a,t,n))),(hex(a),v); w[v]=enc(now(a,t,n))
    return _want
def split():        # numbers with one content everywhere are written once at the start, the others with the tile set of the stage
    import collections; c=collections.defaultdict(set)
    for w in want().values():
        for v,g in w.items(): c[v].add(g)
    return {v:next(iter(g)) for v,g in c.items() if len(g)==1},{n:{v:g for v,g in w.items() if len(c[v])>1} for n,w in want().items()}
def extra():
    import colors as C; from gqmap import tileset
    num=lambda s,f:sorted(v for v,a in tileset(0,s).items() if v>=128 and a>=0x18000 and f(a))
    wall=[a+16*k for a in(0x1ea80,0x1eb00) for k in range(4)]; cl=lambda c,l:bytes([c,len(l)]+[v&255 for v in l])
    pals=dict(city=cl(0,num(0,lambda a:C.klass(a)==C.SPIKE))+cl(C.SPIKE,num(0,lambda a:a in wall))+cl(8,num(0,lambda a:a in BRIDGE))+cl(0,num(0,lambda a:0x1d020<=a<0x1d040)))      # the city: grey building in palette 5; its white spikes look the same in 0
    assert num(0,lambda a:a&~63==SLOPE)==[0x124,0x125,0x126,0x127]==num(0x22,lambda a:a&~63==SLOPE) and num(4,lambda a:0x19500<=a<0x19540)==[0x150,0x151,0x152,0x153]==sorted(v for v,a in tileset(0,4,1).items() if a and 0x19500<=a<0x19540)      # src/boot.asm: City writes the first tile of these blocks and gives it its palette
    # a branch among the plants of the shore, before the sky, as first drawn. Only there (128, 2 = only before scene 2): the second half of that stage and the
    # room of the last boss have the same palettes and other things under these numbers, among them his right thigh, which was green until build 14
    pals['tower']=bytes([128,2])+cl(C.PLANT,num(1,lambda a:0x1ed40<=a<0x1ed80))
    n=num(0xd,lambda a:a in BRIDGE); assert len(n)==2
    deep=[v&255 for v,a in tileset(0,6).items() if 0x1ea80<=a<0x1eac0 and v>=256]; assert len(deep)==4 and all(deep==[v&255 for v,a in tileset(0,q).items() if 0x1ea80<=a<0x1eac0 and v>=256] for q in(7,0xa,0xb,0xd,0xe))      # the ground of the roads that costs two points: lava; the same tiles are a wall in the first stage
    calm=[v&255 for v,a in tileset(0,3).items() if 0x1a6c0<=a<0x1a700]; assert len(calm)==4; pals['cave']=cl(C.DARK,calm)
    assert num(0xe,lambda a:a in BRIDGE)==n      # the first roads load the bridge a little later, over something not shown (pink like the spikes there in builds 16 to 18)
    pals['road']=cl(3,deep)+cl(6|8,n)
    assert num(0x22,lambda a:a in wall)==num(0,lambda a:a in wall)
    holes=[v&255 for v,a in tileset(1,1).items() if a is not None and 0x198c0<=a<0x19900]; assert len(holes)==4      # holes: in the floor of a room, in the roofs of the towns (scenes 31 to 36)
    for q in('town','room','den'): pals[q]=bytes([128,0x37])+cl(C.ROOF,holes)
    sets=split()[1]
    for n in('city','tower','forest','cave','temple','hollow','road'): sets.setdefault(n,{})[0xe8]=bytes(16) if n=='city' else enc(gfx(RIM))
    eye=gfx(0x18170).copy(); assert eye[0,1]==[i for i in range(4) if 0x6c>>2*i&3==0][0]; eye[0,1]=[i for i in range(4) if 0x6c>>2*i&3==1][0]; sets.setdefault('title',{})[0x117]=enc(eye)      # the title: a dot of the sky beside his eye would be white
    fw=[enc(q) for q in window()]       # the windows are written by src/fire.asm
    return {n:b''.join(bytes([0x80+(v>>4),(v&15)<<4])+g for v,g in sorted(w.items()) if g not in fw)+b'\0'+pals.get(n,b'')+b'\0\0' for n,w in sets.items() if w or n in pals}
def table():
    assert not set(alts())&{*HERO.values(),*EDGE.values()}
    L=[(t,enc(hero(t))) for t in HERO.values()]+[(n,enc(d)) for n,d in alts().items()]+[(t,enc(edge(t))) for t in EDGE.values()]+[(0xe8,enc(gfx(RIM))),(0x94,enc(gfx(FRAME)*3))]+[(0xc8,enc(np.full((8,8),1))),(0xc9,enc(np.full((8,8),2)))]+sorted(split()[0].items())
    assert len({t for t,_ in L})==len(L)
    return b''.join(bytes([0x80+(t>>4),(t&15)<<4])+g for t,g in L)+b'\0'
def letter_v():     # a V in the title's letters (they have none), for the question before a new game
    return enc(np.array([[int(c) for c in l] for l in "00022000 20222202 20322302 22022022 22300322 22200222 22222222 22222222".split()]))
