"""Tiles drawn a second time for the colour machine (video bank 1); the grey game keeps the originals.
HERO: arm and wing edge share a tile: arm greys and whites become red (colour 2), wing ones slate blue (colour 3).
PLACES: castles, caves and statues of the world map (their white is separated from the ground's), the doors of stage 2 (one shade darker)."""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import numpy as np
from gqmap import gfx
# wing pixels: function of row y, column x
W={0x92:lambda y,x:x>=4, 0x95:lambda y,x:x>=5, 0x98:lambda y,x:x>=5,
   0x9b:lambda y,x:x>=6 or y==7, 0x8b:lambda y,x:y<=5 or x>=5, 0xbe:lambda y,x:y<=6 or x>=6,
   0x4e:lambda y,x:x>=6 or (y>=6 and x>=4), 0xa2:lambda y,x:y<=3 and x>=4, 0xa5:lambda y,x:y<=2 and x>=5 or y==3 and x>=2,
   0xa8:lambda y,x:y==0 and x>=4 or y==1 and x>=3, 0x5e:lambda y,x:y<=2 and x>=(2,2,3)[y]}    # b8 48 58 bb (holding on to a wall, his wings pressed flat on it) are not here: see STRIP
# top of the folded wing, standing and walking: the few middle dots between its edges looked like stray blue dots on the shoulder: black, and those of the shoulder red
FOLD={0x82:[],0x85:[(7,0)],0x88:[(6,0),(7,0),(7,1)]}
SH_=np.array([0x6c>>2*i&3 for i in range(4)])
WINGS=[0x60,0x61,0x62,0x63,0x80,0x8c,0xa6,0xba,0x4f,0x5f]      # open wings: one colour, and black
# arm and folded wing in one tile (standing, walking, shooting): the arm keeps both its reds, as in the original, and the wing comes with a sprite of its own behind it
# (src/partner.asm): tile -> number of the wing's tile in video bank 1, numbers of his that are not drawn again and not in these poses
PARTNER={0x92:0x50,0xa2:0x53,0x95:0x54,0x98:0x6a,0x88:0xac,0x9b:0xad,0x8b:0xb0,0x4e:0xb3,0xbe:0xb4,0x5e:0x9c}
PLAIN=[0xa5,0xa8]      # no blue but for one dot: no partner
HERO={0x1c000+16*(t-0x40):t for t in [*W,*FOLD,*WINGS] if t not in PARTNER and t not in PLAIN}
# flying: the light outline of head, shoulder and arm lies on top of the wing and looked like red bleeding into it: those dots are left out (row, columns)
EDGE_={0x8e:{5:[0],6:[1],7:[1,2]},0x9e:{0:[3,4,5],1:[6],**{y:[7] for y in range(2,8)}},0x45:{0:[6],**{y:[7] for y in range(1,7)},7:[6]},0xb2:{3:[0],4:[1],5:[1],6:[2,3],7:[4,5]},
       0x42:{0:[6],**{y:[7] for y in range(1,7)},7:[6]},0xae:{0:[6]},0x8f:{2:[7],3:[6],4:[5],5:[5],6:[4],7:[4]},0xaf:{1:[0,1,2]}}
# holding on to a wall: his hand and his foot are pressed flat on it, tall and one dot deep, with a black line between them and wrist and ankle: dot for dot as in the original, but
# for the light line round him (LINE). Build 15 showed only some of their dots, which looked like dirt on the rock, build 16 none of them; the user missed them
LINE={0x48:[(5,5),(5,6),(6,5),(6,7),(7,4),(7,5)],0x58:[(4,0),(5,0)]}
GRIP=[0x48,0x58]
# he wears anklets as he wears bracelets: a band between two black lines above each foot. They look like holes in the legs, and until build 14 they were filled: leave them
# his outline: the original draws a light halo round him to part him from dark places. In colour its dots behind the head, behind the legs and between them were
# loose red dots: they go (0 = nothing, 1 = black), and the legs, black with a few lights, are filled so that they join body and feet. tile: {(row, column): colour}
def _f(zero="",black="",red=""): d={}; [d.__setitem__((int(q[0]),int(q[1])),v) for l,v in((zero,0),(black,1),(red,2)) for q in l.split()]; return d
FIX={0x81:_f(black="25 36 47"), 0x84:_f(black="24 35 37 46"), 0x87:_f(black="14 25 27 36"), 0x8a:_f(black="14 25 27 36"), 0x8d:_f(black="45 56 67"), 0xb1:_f(black="25 36 47"),
     0xaf:_f("23 25 36",black="34 45 47"), 0x44:_f(black="06 07"),
     0xa1:_f("45 55 65 75"), 0xa2:_f("43 53 54 65 76"),                      # standing
     0xa5:_f("41 51 61 72"),                                                  # walking
     0xa8:_f("22 32 42 52 61"),
     0xaa:_f("32 42 52 62"), 0xab:_f("15 26 36 46 56 65"),
     0x5d:_f("35 45 55 65"), 0x5e:_f("33 42 53 64"),                                # shooting
     0xae:_f("14 15 24 34 44 53 63 72"), 0x55:_f("14 24 34 44 53 63 72"),      # jumping, flying
     0xb7:_f(black="27 37 46"), 0xb9:_f(black="24 25"), 0x57:_f("37"), # on a wall
     }
# hovering: only the light line outside goes
FIX.update({0x51:_f("45 54 63 72"),0x52:_f("03 04 05 14 15 45 54 63 72")})
# loose dots at hip, hand and arm
FIX[0xa5].update(_f(black="22")); FIX.setdefault(0x96,{}).update(_f(red="37")); FIX.setdefault(0x4e,{}).update(_f(black="62 63"))
# black dots hanging below the tip of the folded wing, to be seen before a sky that is not black; blue dots at his hip (shooting; the long step, whose back foot has both reds now)
for t,z,b in((0xa2,"37",""),(0xa5,"17",""),(0xa8,"07",""),(0x5e,"26","03 04"),(0x9b,"74 75","70 71 72 73"),(0xab,"03 04","")): FIX.setdefault(t,{}).update(_f(z,b))
# on a wall: his raised arm begins two dots behind his head, as in the original, and a thin line goes down from it to his shoulder (the elbow, not the light line round him; build
# 17 had drawn the arm on to the head, too long). Its black lines are the bracelet, a band between two of them: none may be closed (seen by the user)
FIX.setdefault(0xb7,{}).update({(2,7):2,(3,7):3,(4,6):2})
FIX.setdefault(0xb9,{}).update({**{(2,x):1 for x in range(1,5)},(2,5):3,(2,6):3,(2,7):3,(3,4):1,(3,5):1,(3,6):3,(3,7):2})      # spitting fire: the tile of his head lies over the rest
# the dot before his face (0x8f) goes; shooting on the ground it joins two dots of his hand, there the tile below has it
FIX.setdefault(0xbc,{}).update({(7,4):3})
# what is picked up (extra life, heart, jar, vial) blinks between two pictures, both with a light line round them. Without the line it would be a dot
# smaller all round: the line becomes a dark red edge
ITEMS={t:(a,i) for a,p in((0x17,((0x4b,0x59),(0x5a,0x5b))),(0x18,((0x64,0x65),(0x66,0x67))),(0x19,((0x6e,0x6f),(0x49,0x4a))),(0x1a,((0x68,0x69),(0x6c,0x6d)))) for i,l in enumerate(p) for t in l}
def item(t):
    from sprites import frame,anim; import fringe as F
    ps=[(q[0],q[1],0x1c000+16*(q[2]-0x40),q[3]&0x60) for q in frame(anim(ITEMS[t][0])[ITEMS[t][1]])]; g,o=F.compose(ps); E=F.flood(g==0,(0,0)); r=gfx(0x1c000+16*(t-0x40)).copy()
    for (y,x),(a,ty,tx) in o.items():
        if a==0x1c000+16*(t-0x40) and g[y,x]==3 and any(E[y+u,x+v] for u,v in F.N8): r[ty,tx]=2
    return r
# holding on to a wall: what stands up behind his head is his right arm with the bracelets, not a wing (seen by the user), in the two reds of the rest of him; so nothing in
# these tiles can be blue, and the gap below the arm is black. b8 clinging, bb spitting fire, b5 the foot on the left when he spits fire
ARM={0xb8:["........","######..","#**#o*#.","#oo#*o#.","*###oo#.","*#####.#","o####.#o","#####.#*"],
     0xbb:["........","###.....","#*o#....","#oo#....","#oo#....","###....#","###...#o","#####.#*"],
     0xb5:["..#*o###","..#*o###","..######","..#o*o##","..#*oo#.","...###..","........","........"]}
# spitting fire at the wall: the black shape below him is his other wing (seen by the user), in the colours of the others: black is blue, its light lines are black, never red (wish of the
# user). Dot for dot from the original (until build 17 the rib stood one dot too far to the right), with a black border where the original has the white sky or a light line round it
OTHER={0xb6:["SSS###oo","SSSSSS##","#SSSSS##","S##SSS#.","#SS##SS#",".##SS##S","...##SSS",".....###"]}
# Wings (wish of the user, 2026-12-29, for every pose: "black inside with only blue borders", and "separations ... should be blue pixels as well, where the wings fold"):
# his wings are blue lines, the outline and where they fold (the original's black, hero()); where the original has a whole black area, as in the open wings' inner part and
# the wing below him when he spits fire, it was filled with blue until build 24: now only its border is blue and the inside black (inner()). border(): for the wall.
# Holding on to a wall, still, four black areas of the original are wing as well (he saw it on build 24, where they could not be told from the black behind him): between his
# head and the raised arm, under the arm, behind his feet (where the wing is when he spits fire), and the tip below his face. The arm's and the body's tiles keep every dot and
# both reds: the border dots are left out there (WALL, from border()) and a sprite behind has them (WALLP: number of its tile in video bank 1; src/partner.asm, three at most,
# as many as here). The tip (0x46) shares its tile with two dots of his head only: one tile in the wings' palette; its light rim is black, and so is the end of that rim in 0x56.
WALLAREA={0xb7:[(1,2),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5),(2,6),(3,4),(3,5),(3,6)],
          0xb8:[(4,1),(4,2),(4,3),(5,1),(5,2),(5,3),(5,4),(5,5),(6,1),(6,2),(6,3),(6,4),(7,0),(7,1),(7,2),(7,3),(7,4)],
          0x57:[(1,5),(1,6),(1,7),(2,5),(2,6),(2,7),(3,5),(3,6),(4,5),(4,6),(4,7),(5,5),(5,6),(5,7)]}
WALLP={0xb7:0x4c,0xb8:0x4d,0x57:0x5c}
OTHER[0x46]=[".......#",".......#","......#o","......#o",".....SS#","....S##o","...S###o","...S####"]
FIX.setdefault(0x56,{}).update({(0,5):1})
def wallwing(t):
    g=np.zeros((8,8),int)
    for y,x in WALL[t]: g[y,x]=3
    return g
EDGE={0x1c000+16*(t-0x40):t for t in [*EDGE_,*GRIP,*ARM,*PARTNER,*PLAIN,*[t for t in [*FIX,*ITEMS] if t not in W and t not in FOLD and t not in WINGS]]}
HERO.update({0x1c000+16*(t-0x40):t for t in OTHER})
def fix(t,g):
    for (y,x),v in FIX.get(t,{}).items(): g[y,x]=v
    return g
def edge(t):
    g=edge_(t)
    if t in WALL:
        g=g.copy(); o=gfx(0x1c000+16*(t-0x40))
        for y,x in WALL[t]: assert g[y,x]==1 and o[y,x]==1,(hex(t),y,x); g[y,x]=0
    return g
def edge_(t):
    if t in ITEMS: return item(t)
    if t in PARTNER or t in PLAIN:
        h,g=hero(t,t in PARTNER),gfx(0x1c000+16*(t-0x40)); return np.where((h==0)|(h==3)&(t in PARTNER),0,np.where((h==1)|(h==3),1,np.where(g>=2,g,2)))
    if t in ARM: return np.array([['.#o*'.index(c) for c in l] for l in ARM[t]])
    g=gfx(0x1c000+16*(t-0x40)).copy()
    for y,x in LINE.get(t,[]): g[y,x]=0
    for y,c in EDGE_.get(t,{}).items():
        for x in c: assert g[y,x]==3,(hex(t),y,x); g[y,x]=0
    return fix(t,g)
FRAME=0x1ca40      # square round the chosen shot in the pause panel, loaded as sprite $94: black in the original, white here on the black panel
def enc(g):
    o=bytearray()
    for r in g: o+=bytes([sum((int(v)&1)<<(7-i) for i,v in enumerate(r)),sum((int(v)>>1)<<(7-i) for i,v in enumerate(r))])
    return bytes(o)
def wingdots(t):    # which dots of a tile are wing
    if t in WALLAREA: return np.array([[(y,x) in WALLAREA[t] for x in range(8)] for y in range(8)])
    if t==0x46: return np.zeros((8,8),bool)
    if t in OTHER: return np.array([[c in '#S' for c in l] for l in OTHER[t]])
    g=lines(t); return np.array([[bool(g[y,x] in(1,3) and (t in WINGS or t in FOLD or W[t](y,x))) for x in range(8)] for y in range(8)])
def shape(t):       # what of a tile is drawn at all
    if t in HERO.values() or t in PARTNER or t in PLAIN: return hero(t,False)!=0
    if t in EDGE.values(): return edge_(t)!=0
    return gfx(0x1c000+16*(t-0x40))!=0
_B=None
def border(t):      # the wing dots of a tile that stand at the edge of him in one of his poses: up, down, left or right of them is the open background
    global _B
    if _B is None:
        from sprites import frame,anim; _B={}; B={}
        for a in [*range(10),0x0c]:
            for f in dict.fromkeys(anim(a)):
                fr=frame(f)
                if any(not 0x40<=p[2]<0xd0 for p in fr): continue
                y0=min(p[0] for p in fr)-2; x0=min(p[1] for p in fr)-2; h=max(p[0] for p in fr)-y0+10; w=max(p[1] for p in fr)-x0+10; S=np.zeros((h,w),bool); own={}
                for y,x,v,at in reversed(fr):
                    sh=shape(v); wd=wingdots(v) if v in HERO.values() or v in PARTNER or v in WALLAREA else None
                    for b in range(8):
                        for c in range(8):
                            sy,sx=(7-b if at&0x40 else b),(7-c if at&0x20 else c)
                            if sh[sy,sx]: q=(y-y0+b,x-x0+c); S[q]=True; own[q]=(v,sy,sx) if wd is not None and wd[sy,sx] else None
                E=np.zeros((h,w),bool); todo=[(0,0)]
                while todo:
                    y,x=todo.pop()
                    if 0<=y<h and 0<=x<w and not E[y,x] and not S[y,x]: E[y,x]=True; todo+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
                for (y,x),k in own.items():
                    if k and (E[y-1,x] or E[y+1,x] or E[y,x-1] or E[y,x+1]): B.setdefault(k[0],set()).add(k[1:])
        _B=B
    return _B.get(t,set())
_I=None
def inner(t):       # the dots of a tile that lie inside a blue area in every pose it is part of: all four dots round them are blue too
    global _I
    if _I is None:
        from sprites import frame,anim; _I={}; I={}; O={}
        for a in [*range(10),0x0c]:
            for f in dict.fromkeys(anim(a)):
                fr=frame(f)
                if any(not 0x40<=p[2]<0xd0 for p in fr): continue
                own={}
                for y,x,v,at in reversed(fr):
                    hv=hero(v,False) if v in HERO.values() or v in PARTNER else None; sh=shape(v)
                    for b in range(8):
                        for c in range(8):
                            sy,sx=(7-b if at&0x40 else b),(7-c if at&0x20 else c)
                            if sh[sy,sx]: own[(y+b,x+c)]=(v,sy,sx) if hv is not None and hv[sy,sx]==3 else None
                for y,x,v,at in fr:             # round a dot: inside its own tile the tile says what is there, beyond its edge the pose does
                    if not(v in HERO.values() or v in PARTNER): continue
                    hv=hero(v,False); fl=lambda b,c:(7-b if at&0x40 else b,7-c if at&0x20 else c)
                    for b in range(8):
                        for c in range(8):
                            if hv[fl(b,c)]!=3: continue
                            ok=all(hv[fl(b+u,c+w)]==3 if 0<=b+u<8 and 0<=c+w<8 else bool(own.get((y+b+u,x+c+w))) for u,w in((1,0),(-1,0),(0,1),(0,-1)))
                            (I if ok else O).setdefault(v,set()).add(fl(b,c))
        _I={v:d-O.get(v,set()) for v,d in I.items()}
    return _I.get(t,set())
def hero(t,rim=True):      # the wings: what is black in the original has the colour, their light lines are black (wish of the user, build 12); and no area is filled with the colour:
    if t==0x46: return np.array([['.#oS'.index(c) for c in l] for l in OTHER[t]])      # inside it is black, only its border blue (his wish of 2026-12-29)
    if t in OTHER: g=np.array([['.#oS'.index(c) for c in l] for l in OTHER[t]])
    else:
        g=lines(t)
        for y in range(8):
            for x in range(8):
                if g[y,x] in(1,3) and (t in WINGS or t in FOLD or W[t](y,x)): g[y,x]=4-g[y,x]
    if rim:
        for y,x in inner(t): g[y,x]=1
    for y,x in {0xa8:[(0,4)],0x4e:[(6,4)],0x8b:[(5,0),(5,1),(5,2)]}.get(t,[]): g[y,x]=1      # loose dots beside the wing
    return fix(t,g)
def lines(t):       # as in the original: light lines, black inside
    g=gfx(0x1c000+16*(t-0x40)).copy()
    if t in WINGS: g[g==2]=3; return g
    if t in FOLD:
        for y in range(8):
            for x in range(8):
                if g[y,x]==2 and (y,x) not in FOLD[t]: g[y,x]=1
        return g
    for y in range(8):
        for x in range(8):
            if g[y,x]>=2: g[y,x]=3 if W[t](y,x) else 2
    return g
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
                if v in on and a in NEW: assert v>=128 and (v>=256 or v not in [*HERO.values(),*EDGE.values(),*PARTNER.values(),*WALLP.values(),0x94]) and w.get(v,b'')in(b'',enc(now(a,t,n))),(hex(a),v); w[v]=enc(now(a,t,n))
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
    assert not {*PARTNER.values(),*WALLP.values()}&{*HERO.values(),*EDGE.values()} and not set(WALLP)&set(PARTNER)
    L=[(n,enc(np.where(hero(t)==3,3,0))) for t,n in PARTNER.items()]+[(n,enc(wallwing(t))) for t,n in WALLP.items()]+[(t,enc(hero(t))) for t in HERO.values()]+[(t,enc(edge(t))) for t in EDGE.values()]+[(0xe8,enc(gfx(RIM))),(0x94,enc(gfx(FRAME)*3))]+[(0xc8,enc(np.full((8,8),1))),(0xc9,enc(np.full((8,8),2)))]+sorted(split()[0].items())
    assert len({t for t,_ in L})==len(L)
    return b''.join(bytes([0x80+(t>>4),(t&15)<<4])+g for t,g in L)+b'\0'
def letter_v():     # a V in the title's letters (they have none), for the question before a new game
    return enc(np.array([[int(c) for c in l] for l in "00022000 20222202 20322302 22022022 22300322 22200222 22222222 22222222".split()]))
WALL={t:sorted(border(t)&set(WALLAREA[t])|{0xb8:{(5,5),(6,4),(7,4)}}.get(t,set())) for t in WALLAREA}      # under the arm the border faces the gap where the original has a light line      # the border of those areas: left out of his tiles, shown by the sprites behind
