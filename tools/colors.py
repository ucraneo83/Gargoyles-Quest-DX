"""Colours. Every value is a NES colour number, as in Gargoyle's Quest II; the comment says which place it comes from."""
NES=[0x666666,0x002A88,0x1412A7,0x3B00A4,0x5C007E,0x6E0040,0x6C0600,0x561D00,0x333500,0x0B4800,0x005200,0x004F08,0x00404D,0,0,0,
0xADADAD,0x155FD9,0x4240FF,0x7527FE,0xA01ACC,0xB71E7B,0xB53120,0x994E00,0x6B6D00,0x388700,0x0C9300,0x008F32,0x007C8D,0,0,0,
0xFFFEFF,0x64B0FF,0x9290FF,0xC676FF,0xF36AFF,0xFE6ECC,0xFE8170,0xEA9E22,0xBCBE00,0x88D800,0x5CE430,0x45E082,0x48CDDE,0x4F4F4F,0,0,
0xFFFEFF,0xC0DFFF,0xD3D2FF,0xE8C8FF,0xFBC2FF,0xFEC4EA,0xFEC8C5,0xF7D8A5,0xE4E594,0xCFEF96,0xBDF4AB,0xB3F3CC,0xB5EBF2,0xB8B8B8,0,0]
WING=0x40; WING2=0x41; DEEP=0x42; rgb=lambda n:(76,98,130) if n==WING else (90,115,156) if n==WING2 else (0x2b,0x0e,0) if n==DEEP else (NES[n]>>16,NES[n]>>8&255,NES[n]&255)      # 40: not a colour of the NES: his wings, a quiet slate blue; 41: a little lighter, before the grey bricks of the burning city (src/wing.asm)
# ---- class (= palette number) of every tile, by the rom address of its 16x16 block; default 2
FAR,ROCK,STONE,PLANT,SPIKE,DARK,ICON=1,2,3,4,5,6,7
CLASS={}
def put(c,s):
    for x in s.split():
        a,_,b=x.partition('-'); a=int(a,16); b=int(b or a.__format__('x'),16)
        for q in range(a,b+1,0x40):
            for t in range(4): CLASS[q+16*t]=c
put(FAR,'1a240-1a340 1a3c0 1a580-1a680 19200-19280 1d340 1d800-1d840 1d900 1da00 1da80-1dac0 1dc00 1dcc0 1eb00 1ea80 1f2c0 1f680-1f7c0 1fa00-1fa40 1fa80 1fb40-1fbc0')
put(ROCK,'19080-191c0 1a000-1a200 1ea00-1ea40 1eac0 1ebc0 1ef00-1efc0 1e840 1e8c0 1f900-1f940 1fac0 1a500 1fc80 1d940-1d980')
put(STONE,'1f000-1f040 1f1c0-1f240 1f3c0-1f540 1f600-1f640 1f800 1f880 1fe80 1fec0 1eec0 1e980 1eb40 1ee80 1ec00-1ec40 1ff00-1ffc0')
put(PLANT,'1d880-1d8c0 1ed00 1ed80-1ee40 1fb00 1fdc0 1eb80')
put(SPIKE,'19400-19500 1a400-1a4c0 1da40 1e880 1e900-1e940 1e9c0 1f080-1f100 1f180 1f280 1f580 1fc00-1fc40 1ec80-1ecc0 1ed40')
put(DARK,'1fcc0 1fe00-1fe40 1a700-1a7c0 1fd80 19040 192c0-193c0 195c0 1f140 1f300-1f380 1f5c0 1a6c0 1f840 1a380 1fd00-1fd40 1dc40 1a540 1dc80 1f8c0')
# overhead maps and towns
GRASS,WALL,TREE,ROOF,FLOOR,WATER=1,2,3,4,5,6
put(GRASS,'19800 19880 1e1c0 1e280 1e3c0 1e6c0'); put(WALL,'198c0-19940 19a40 19b80 19980 19a00 19a80 19840')
put(TREE,'19d80-19dc0 1e240 1e600-1e640 19d00'); put(ROOF,'19e00-19fc0'); put(FLOOR,'199c0 19ac0-19b40 19bc0-19cc0 19d40')
put(WATER,'1e080-1e180'); put(ROOF,'1e000-1e040 1e700-1e7c0'); put(WALL,'1e200 1e2c0-1e380 1e400-1e5c0 1e680')
put(GRASS,'19980'); put(ROOF,'19a40 19b80'); put(FLOOR,'1e340-1e380 1e3c0 1e6c0'); put(FLOOR,'198c0 1e2c0-1e300 1e200 1e680'); put(TREE,'19d40'); put(GRASS,'1e3c0')      # holes (in a roof: tools/redraw.py), gravestones, stones and crater on sand (on grass: PLACES)
CAVE=6; put(CAVE,'19e00-19e80 19fc0')      # the caves (scenes 3c, 3d): floor, its shadow and edge, the hatch: dark brown, the walls keep the roofs' palette (choice of the user, 2026-12-30, as in the native version)
put(FAR,'1dc40-1dc80'); put(STONE,'1ec80-1ecc0 1ed40'); put(DARK,'1ee80')   # burning windows
TITLEMAP='''1b1b1b1b1b261b1b1b1b1b1c1b1b1b1b1b1b1b1b 1b1b1b1b13141b1b1b1b2b2c1b1b1b1b1b1b1b1b 1b1b000102030405060708090a0b0c0d0e1b1b1b 1b261011122222151617181 91a22221d1e1f1b26 13142021222324252227282 92a2222222e2f1314
2d803031323334353637383 93a3b3c3d3e3f8386 2d814041424344454647484 94a4b4c4d4e4f842d 2d825051525354555657585 95a5b5c5d5e5f852d 2d2d6061626364656667686 96a6b6c6d6e6f2d2d 2d2d702d2d2d2d2d762d2d792d2d2d2d2d7f2d2d'''
_t=bytes.fromhex(''.join(TITLEMAP.split())); assert len(_t)==200
TITLE={}                # rom address -> palette, only for the title's own tiles (vram 9000 = 6:4000, 8800 = 5:4200)
for _y in range(10):
    for _x in range(20):
        _v=_t[_y*20+_x]
        if _v<0x80: TITLE.setdefault(0x18000+16*_v,1 if _y<5 or _y==9 else 2 if _y<8 else 3)
for _v in (0x71,0x72,0x73,0x74,0x75,0x77,0x0f): TITLE[0x18000+16*_v]=4
for _v in (0x17,0x18,0x27,0x28): TITLE[0x18000+16*_v]=7      # his eyes and teeth; 17 has a hole of the flames too, closed in tools/redraw.py (video bank 1)
TITLE[0x18170]|=8
# ---- background palettes: shade 0 (white in the original), 1, 2, 3 (black). Towns, rooms and caves (town, room, den): 6 is the caves' floor; DEEP is no colour of the NES, half as light as 07
TEXT=(0x0f,0x10,0x00,0x30); IC=(0x0f,0x26,0x06,0x16)      # the pictures of the status bar and the pause panel: reds only, as the shots themselves
SETS=dict(
 title=[(0x30,0x10,0x00,0x07),(0x0f,0x16,0x06,0x12),(0x25,0x16,0x05,0x12),(0x38,0x16,0x06,0x12),(0x30,0x16,0x0f,0x0f),(0x30,0x10,0x0f,0x0f),(0x0f,0x38,0x27,0x0f),(0x30,0x16,0x06,0x12)],      # 7: eyes and teeth of the gargoyle, white   # 0: the story, brown ink on white paper; 5: the letters, 6: the edge of the page
 city =[TEXT,(0x0f,0x01,0x0c,0x0f),(0x37,0x27,0x17,0x0f),(0x10,0x00,0x0c,0x0f),(0x0f,0x09,0x19,0x0f),(0x0f,0x2d,0x00,0x0f),(0x27,0x00,0x06,0x0f),IC],
 tower=[TEXT,(0x02,0x12,0x03,0x0f),(0x37,0x27,0x17,0x0f),(0x30,0x10,0x00,0x0f),(0x02,0x0a,0x1a,0x0f),(0x0f,0x25,0x15,0x0f),(0x02,0x13,0x03,0x0f),IC],
 forest=[TEXT,(0x0f,0x01,0x0c,0x0f),(0x37,0x27,0x17,0x0f),(0x38,0x28,0x18,0x0f),(0x0f,0x19,0x09,0x0f),(0x0f,0x25,0x15,0x0f),(0x21,0x12,0x02,0x0f),IC],
 cave =[TEXT,(0x0f,0x01,0x0c,0x0f),(0x30,0x27,0x17,0x0f),(0x37,0x17,0x07,0x0f),(0x0f,0x19,0x09,0x0f),(0x0f,0x26,0x15,0x0f),(0x21,0x11,0x01,0x0f),IC],
 temple=[TEXT,(0x0f,0x0c,0x0c,0x0f),(0x37,0x27,0x17,0x0f),(0x0f,0x0c,0x27,0x17),(0x0f,0x19,0x09,0x0f),(0x0f,0x2c,0x1c,0x0f),(0x2c,0x1c,0x0c,0x0f),IC],
 # (temple, 3: the first tile of a ramp before the wall: black, the wall's dark blue-green, the rock's browns. No background tile of that stage had the palette)
 hollow=[TEXT,(0x0f,0x0c,0x0c,0x0f),(0x37,0x27,0x17,0x0f),(0x38,0x28,0x18,0x0f),(0x0f,0x19,0x09,0x0f),(0x0f,0x2c,0x1c,0x0f),(0x27,0x07,0x06,0x0f),IC],
 password=[TEXT,(0x0f,0x01,0x0c,0x0f),(0x37,0x27,0x17,0x0f),(0x30,0x10,0x00,0x0f),(0x0f,0x19,0x09,0x0f),(0x0f,0x26,0x15,0x0f),(0x21,0x11,0x01,0x0f),IC],
 road=[TEXT,(0x03,0x13,0x04,0x0f),(0x37,0x27,0x17,0x0f),(0x16,0x27,0x06,0x0f),(0x03,0x19,0x0a,0x0f),(0x03,0x35,0x25,0x0f),(0x03,0x00,0x10,0x0f),IC],      # 3: lava, 6: the stone bridge
 den=[TEXT,(0x38,0x28,0x18,0x08),(0x30,0x10,0x00,0x0f),(0x38,0x2a,0x1a,0x0f),(0x27,0x17,0x07,0x0f),(0x37,0x27,0x17,0x0f),(0x17,0x07,DEEP,0x0f),IC],
 world=[TEXT,(0x18,0x08,0x08,0x0f),(0x18,0x30,0x00,0x0f),(0x18,0x29,0x0a,0x0f),(0x18,0x30,0x10,0x0f),(0x37,0x27,0x17,0x0f),(0x15,0x05,0x06,0x0f),IC],
 town=[TEXT,(0x19,0x09,0x0a,0x0f),(0x30,0x10,0x00,0x0f),(0x19,0x27,0x17,0x0f),(0x24,0x14,0x04,0x0f),(0x37,0x27,0x17,0x0f),(0x17,0x07,DEEP,0x0f),IC],
 room =[TEXT,(0x38,0x28,0x18,0x08),(0x30,0x10,0x00,0x0f),(0x38,0x2a,0x1a,0x0f),(0x34,0x25,0x15,0x0f),(0x38,0x28,0x18,0x0f),(0x17,0x07,DEEP,0x0f),IC])
ORDER=list(SETS)
# spike blocks before an open sky or lit water: first and last scene, block row from which the palette's owner may be on the screen, borrowed palette (+8: tiles of video bank 1), its colours
# (background, light, dark, outline), mask of block columns (the bone stage repeats every 32), and the blocks: row, column, width
PLACES=[(0x02,0x02,14,4|8,(0x12,0x25,0x15,0x0f),0xff,[(7,84,2),(10,108,2),(11,61,3),(12,70,2),(12,99,2),
            (13,64,5),(13,88,5),(13,94,2),(13,101,3),(13,106,2)]),     # borrowed from the trees below
        (0x05,0x05,0x7f,6,(0x0c,0x2c,0x1c,0x0f),0x1f,[(47,0,12),(48,22,2),(52,4,2)]),                         # from the burning windows at the top
        (0x11,0x18,0x7f,4,(0x11,0x35,0x15,0x0f),0xff,[(7,20,4)]),
        (0x30,0x30,0x80,2,(0x18,0x30,0x00,0x0f),0xff,[(15,54,1),(18,34,2),(19,35,1),(20,8,2),(21,9,1),(26,46,2),(27,46,2),(33,14,1),(33,18,1),(34,32,2),(35,32,2),(58,6,2),(59,6,2)])]      # world map: the crater, stones and idols that stand on grass, in the map's own palette 2
PLACES.append((0x36,0x36,0x80,5,(0x37,0x27,0x17,0x0f),0xff,[(4,96,1),(4,99,1),(5,96,1),(5,98,2)]))      # the first town: the trees round the well stand on paving, not on squares of grass (their own palette 3 becomes 5, the paving's)
PLACES.append((0x45,0x5c)+PLACES[-2][2:])      # the same map under the numbers it has after a road or stage (places 15 to 2b), and 2c: the field with the crater, as the story shows it
                                                # no plants in these caves
NIGHT=((0x00,0x22),0x1b5c,ROCK|8)      # the city's slope with the night beside it: scenes, map cell, what it has (src/city.asm: Night)
def setof(scene):
    if scene>=0x60: return {0:'city',1:'tower',2:'forest',3:'cave',4:'temple'}.get(scene-0x60,'cave')
    if scene==0x24: return 'title'
    if scene==0x25: return 'password'
    if scene>=0x30:
        n=scene-0x30; return 'town' if 1<=n<=6 else 'den' if n in(0xc,0xd) else 'room' if 7<=n<=0x14 else 'world'
    return {0:'city',0x22:'city',1:'tower',8:'tower',9:'tower',0x20:'tower',0x21:'tower',2:'forest',4:'temple',5:'hollow',3:'cave',0xc:'cave'}.get(scene,'cave' if 0x11<=scene<=0x18 else 'road' if scene in(6,7,0xa,0xb,0xd,0xe) else 'forest')
# ---- sprite palettes: colours 1 (black in the original), 2, 3. 0-5 follow OBP0, 6-7 follow OBP1
WHITE,RED,BLUE,FIRE,PINK,GREEN,BOSS,MIXED=range(8)
OBJ=[(0x0f,0x10,0x30),(0x0f,0x16,0x26),(0x0f,0x12,0x31),(0x0f,0x27,0x38),(0x0f,0x14,0x35),(0x0f,0x1a,0x38),(0x0f,0x1c,0x3c),(0x0f,0x16,WING)]   # MIXED: his red arm and his wings, in one tile; nobody else uses it
FALL=(0x0f,0x00,0x10)     # a stone falling out of a bridge (tiles 1d000, 1d010 as sprites): the bridge's greys, in palette BOSS in the first stage and on the roads (src/stones.asm)
INK=(0x30,0x10,0x0f)      # palette 7 on the maps, title and password screen (src/ink.asm): what is a black sprite in the original
OCLASS={}   # sprite tile by rom address
def oput(c,s):
    for x in s.split():
        a,_,b=x.partition('-'); a=int(a,16); b=int(b,16) if b else a+0xf
        for t in range(a,b+1,16): OCLASS[t]=c
# Firebrand in the stages: tiles 40-cf of the set at 1c000. Red body, blue wings, as in the sequel
def fb(c,s):
    for x in s.split(): OCLASS[0x1c000+16*(int(x,16)-0x40)]=c
for t in range(0x40,0xc0): OCLASS[0x1c000+16*(t-0x40)]=RED
# the wings are redrawn (redraw.py), in palette MIXED
fb(FIRE,'6a 70 71 72 77 78 79'); fb(RED,'cc cd ce'); fb(WHITE,'7a 7b 7c 7d 7e 7f c0 c1 c2 c3 c4 c5 c8 ca cb')
oput(RED,'18800-1887f'); oput(PINK,'18880-188ff'); oput(FIRE,'18900-189ff'); oput(BLUE,'18a00-18a1f'); oput(FIRE,'18a20-18a5f'); oput(GREEN,'18a60-18a9f'); oput(WHITE,'18aa0-18aff')
oput(GREEN,'18b00-18bff'); oput(FIRE,'18c00-18c5f'); oput(WHITE,'18c60-18caf'); oput(PINK,'18cb0-18d7f'); oput(BLUE,'18d80-18dff'); oput(GREEN,'18e00-18eff'); oput(FIRE,'18f00-18fff'); oput(PINK,'19000-190ff')
oput(PINK,'1a800-1a9ff'); oput(BLUE,'1aa00-1aaff'); oput(GREEN,'1af00-1afff'); oput(PINK,'1b200-1b3ff'); oput(PINK,'1b400-1b6ff'); oput(FIRE,'1b700-1b8ff'); oput(GREEN,'1b900-1baff'); oput(RED,'1bb00-1bdff'); oput(FIRE,'1be00-1beff'); oput(GREEN,'1bf00-1bf8f'); oput(PINK,'1bf90-1bfff')
oput(WHITE|8,'1cc00-1cc8f'); oput(FIRE,'1cc90-1ccff'); oput(FIRE,'1cd00-1cdff'); oput(WHITE,'1d000-1d0ff'); oput(BOSS,'1d000-1d01f'); oput(BOSS,'1d100-1d2ff 1d600-1d6ff'); oput(FIRE,'1d300-1d38f'); oput(BLUE,'1d390-1d3ff'); oput(GREEN,'1d400-1d4ff'); oput(GREEN,'1d500-1d5ef'); oput(BLUE,'1d5f0-1d5ff')
oput(PINK,'1d700-1d7ff'); oput(FIRE,'1f800-1f83f'); oput(FIRE,'1f900-1f9ff')
# people of the towns, whole characters (made from the animation tables)
PEOPLE='080108110821083108410851086108710884089408a408b408c508d508e508f5090109110921093109410951096109710984099409a409b409c509d509e509f50a020a120a250a350a450a550a650a750a820a920aa00ab00ac30ad30ae30af30b020b120b250b350b450b550b650b750b820b920ba00bb00bc30bd30be30bf30c030c130c250c350c440c540c640c740c840c940ca40cb40cc40cd20ce40cf40d450d550d640d720d820d920da20db20dc20dd20de20df50e050e150e250e350e450e550e650e740e840e940ea40eb40ec40ed30ee30ef5'
for _i in range(0,len(PEOPLE),4): OCLASS[0x18000+16*int(PEOPLE[_i:_i+3],16)]=int(PEOPLE[_i+3])
oput(PINK,'1d5f0'); oput(BOSS,'1d700-1d71f')
# the people have pictures from the front, from behind and from the side: one person, one colour, whichever way he turns (test/t_people.py)
oput(BLUE,'18a00-18a7f 18b00-18b7f'); oput(PINK,'18880-188ff 18980-189ff'); oput(WHITE,'18a80-18aff 18b80-18bff'); oput(FIRE,'18c00-18c5f 18d40-18d5f')
oput(RED,'1d9e0-1d9ff 1cba0-1cbff 1c920-1c93f 1c9c0-1c9df 1c8e0-1c8ff 1c960-1c97f 1ca00-1ca1f')   # his shots, all levels
oput(WHITE,'1aad0-1aaef')   # castle door
# one character, one colour: seen by flying past every enemy and boss (test/t_foes.py)
oput(FIRE,'1b900-1b92f')                    # feet of the winged boss
oput(PINK,'1b700-1b75f')                    # long arm of the trunk boss
oput(FIRE,'1bc60-1bd4f')                    # head and arms of the seated king: his body is background, gold
oput(FIRE,'1b300-1b41f')                    # head and arms of Breager: his body is background, gold
oput(BLUE,'1bd50-1bdff 19000-190ff')        # the flying boss, blue in every pose
oput(GREEN,'1d390-1d3af')                   # cap of the digger
oput(FIRE,'1d7d0-1d7ff 1b2c0-1b2ef')        # head of the octopus; open pod
oput(FIRE,'19380-193af')                    # torn edge of the story page: paper, as its margin (title set, 6)
oput(PINK,'1bf40-1bf4f 1bf50-1bf5f 1bf60-1bf6f 1bf70-1bf7f 1bf80-1bf8f')      # the insect of the second stage, flying: pink as when it crawls
oput(BLUE,'1af00-1af1f')      # the boss of the fourth stage: two tiles of him were green
oput(BLUE,'1b200-1b2bf')      # the boss of the third stage: his wings were blue in one picture and purple in the next
# status bar: background tiles c0-cf of the same set
BAR={0x1c800+16*i:(ICON if i in(7,9) else 0) for i in range(16)}  # c6, the empty ring of a lost life: white, not to be taken for a full dot; c8 is also the blink of READY and the middle of explosions
BAR.update({0x1c900+16*i:(ICON if i<0x15 or 0x20<=i<0x24 else 0) for i in range(0x30)})   # items, lives; letters

FLASH={('title',7):(0x0f,0x16,0x06,0x30),('title',5):(0x30,0x16,0x0f,0x0f),('title',2):(0x0f,0x16,0x06,0x30),('title',3):(0x0f,0x16,0x06,0x38)}      # when the title flashes (its shades turned round) the letters stand on the red of the ground, not on grey boxes; the wings are black and the ground dark red in all three parts of the picture, without a frame between them
CLASS.update({0x1bf00+16*i:0 for i in range(4)})      # D E F G of FIREBRAND in the ending
CLASS.update({0x1ef40+16*i:SPIKE for i in range(4)})     # second half of the burning city: the pale blocks under the ceiling, as the grey wall below them
CLASS.update({0x1d000+16*i:DARK for i in range(4)})     # stone bridge over a pit, and the sky below it (until build 15 in the colours of the text: white outline, black sky)
CLASS.update({0x1f080+16*i:STONE for i in range(4)}); CLASS.update({0x19500+16*i:ROCK for i in range(4)})      # slopes to walk on, stages 2 and 5: until build 17 in the colours of the spikes (test/t_slopes.py)
LAVA=(0x16,0x27,0x06,0x0f); CLASS.update({0x1a6c0+16*i:STONE for i in range(4)})      # ground that costs two points of life, stages f and 10 (src/lava.asm); in stage 3 the same tiles are harmless: redraw.extra()
CLASS.update({0x1df40+16*i:0 for i in range(6)})      # CAPCOM on the last page: ink on paper as the other letters
def oklass(a):          # as a sprite; +8 = the redrawn tile of video bank 1
    import redraw
    return MIXED|8 if a in redraw.HERO else RED|8 if a in redraw.EDGE else FIRE|8 if a==redraw.RIM else WHITE|8 if a==redraw.FRAME else OCLASS[a] if a in OCLASS else klass(a)&7
def bgklass(a):
    import redraw
    return klass(a)|(8 if a in redraw.NEW else 0)
def klass(a): return TITLE[a] if a in TITLE else BAR[a] if a in BAR else CLASS[a] if a in CLASS else OCLASS.get(a,2)
