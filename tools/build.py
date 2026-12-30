"""build.py [out.gb] : Gargoyle's Quest in colour, from the original ROM"""
import sys,os; sys.path[:0]=['tools']; from gbasm import assemble; import colors as C
R=bytearray(open('roms/gq1.gb','rb').read()); assert len(R)==0x20000; ORG=bytes(R)
R+=b'\xff'*0x20000
def patch(a,old,new):
    old=bytes.fromhex(old); assert ORG[a:a+len(old)]==old,hex(a); new=new+b'\0'*(len(old)-len(new)); assert len(new)==len(old); R[a:a+len(old)]=new
src0=open('src/bank0.asm').read(); defs='\n'.join(l for l in src0.split('\n') if ' = ' in l.split(';')[0])
code0,S=assemble(src0,0x9c2); assert 0x9c2+len(code0)<=0xb10,'bank 0 full: %x'%(0x9c2+len(code0))
tab=dict(SceneSet=0x5000,LevelBg=0x5100,LevelOb0=0x5200,LevelOb1=0x5300,ObPal=0x5400,ClassTab=0x5800,Class5=0x5600,BgPal=0x6000,Redrawn=0x4000,Extra=0x7a00,Over=0x7d40,Cast=0x7cb0,Letters=0x7c20,EdgeTiles=0x57b0,Ink=0x7ba0,InkPal=0x7b80,Lava=0x7be1,LavaPal=0x7d20,Wing=0x7b40,WingPal=0x7b38,Fire=0x7f00-0x6b,Flames=0x7f00,ExtraTab=0x7a50)
code8,S8=assemble(defs+'\n'+open('src/bank8.asm').read(),0x4000,{**tab,'MaskCall':S['MaskCall']}); assert S['CLH']==0x58; assert S8['LoaderEnd']-S8['Loader']==31,S8['LoaderEnd']-S8['Loader']
j=lambda n,op=0xc3:bytes([op,S[n]&255,S[n]>>8])
# the original interrupt body, for the mono machine: one absolute jump inside it has to move along
body=bytearray(ORG[0x9c2:0xb10]); m=S8['VBlankMono']; d=m-0x9c2; k=0x9ef-0x9c2; assert body[k:k+3]==bytes.fromhex('c3950a'); t=0xa95+d; body[k+1:k+3]=bytes([t&255,t>>8]); body+=b'\xc9'
code8=code8+bytes(body); assert 0x4000+len(code8)<=0x5000,'bank 8 code'
R[0x9c2:0xb10]=code0+b'\0'*(0xb10-0x9c2-len(code0))
patch(0x101,'c35001',j('Boot')); patch(0x38,'000000',j('LcdOn')); patch(0x90,'afea67c276c9',j('FrameWait'))
patch(0x9bb,'fa67c2a7c2100b',j('VBlankIn')); patch(0xb26,'fac5c3ea0030e1d1c1f1d9',j('VBlankOut'))
patch(0x195b,'fa00df',j('SetScene')); patch(0x1988,'e118da',j('ChunkDone')); patch(0x198b,'21008c',j('FontIn')); patch(0x1ff0,'fab1c7ea0030',j('StreamSrc',0xcd))
patch(0x8000+0x69c4-0x4000,'fa6ac2e604',j('DrawOrder',0xcd))
for a in(0x267,0x80cc,0x81ba,0x821a,0x826c,0x8524): patch(a,'e040',b'\xff\0')
B=0x20000-0x4000
R[0x20000:0x20000+len(code8)]=code8
def lay(a,b): R[B+a:B+a+len(b)]=b
lay(0x5000,bytes(C.ORDER.index(C.setof(i)) for i in range(256)))
enc=lambda l:(l&3)<<6|l>>2
def level(m,dflt): return bytes(enc(m.get(i,dflt)) for i in range(256))
fade={0x18:1,0x08:1,0x04:2,0x00:3}
lay(0x5100,level({0x6c:0,0xbc:4,0xfc:5,0x93:6,**fade},7)); lay(0x5200,level({0x1c:0,**fade},0)); lay(0x5300,level({0x6c:0,0x1c:0,0xbc:4,0xfc:5,**fade},0))
def col(c):
    r,g,b=(min(31,round(v*31/255)) for v in c); return bytes([(r|g<<5|b<<10)&255,(r|g<<5|b<<10)>>8])
def lv(c,l,sh=None):   # the four colours of a palette, by colour number, at a level; c is by shade
    mix=lambda x,k:tuple(v+(255-v)*k for v in x)
    if l<4: return [mix(c[0x6c>>2*i&3],(0,.4,.72,1)[l]) for i in range(4)]
    return [c[(0,0,0,0,0xbc,0xfc,0x93,0x05)[l]>>2*i&3] for i in range(4)]
assert len(C.ORDER)<=16
for k,n in enumerate(C.ORDER):
    for l in range(8): lay(0x6000+k*512+l*64,b''.join(col(x) for i,p in enumerate(C.SETS[n]) for x in lv([C.rgb(v) for v in (C.FLASH.get((n,i),p) if l==6 else p)],l)))
for l in range(6):      # sprites have no levels 6 and 7 (LevelOb0, LevelOb1): their 128 bytes hold lists
    o=b''
    for p in C.OBJ:
        k,a,b=map(C.rgb,p); o+=b''.join(col(x) for x in lv([b,b,a,k][0:1]+[a,a,k] if 0 else [(255,255,255),b,a,k],l))
    lay(0x5400+l*64,o)
lay(0x5600,bytes(0x22 if 0x20<=i<0x27 else 0x45 for i in range(64)))      # the title's tiles are 20 to 3f
import redraw; T1=redraw.table(); assert len(T1)<=0x4000; R[0x24000:0x24000+len(T1)]=T1       # bank 9, read once at the start (Loader)
codeX,_=assemble(defs+'\n'+open('src/extra.asm').read(),0x7a00,{k:v for k,v in tab.items() if k not in('Extra','Fire','Flames')}); assert len(codeX)<=0x50 and len(C.ORDER)<=13
X=redraw.extra(); at=0x7a50+2*len(C.ORDER); lay(0x7a00,codeX); lay(0x7a50,b'\0'*(2*len(C.ORDER)))
done={}; gap=[[0x4000+len(code8),0x5000],[0x5700,tab['EdgeTiles']],[0x5070,0x50c8],[0x5640,0x5700],[0x5580,0x5600]]      # behind the code; the free page before the tiles for letters.asm; the scene table's end (there are no scenes after 64)
for n,b in sorted(X.items(),key=lambda z:-len(z[1])):        # sets with the same list share it; each goes where it fits best, or behind the table of lists
    if b not in done:
        g=min((g for g in gap if g[0]+len(b)<=g[1]),key=lambda g:g[1]-g[0],default=None)
        if g: done[b]=g[0]; g[0]+=len(b)
        else: done[b]=at; at+=len(b)
        lay(done[b],b)
    lay(0x7a50+2*C.ORDER.index(n),bytes([done[b]&255,done[b]>>8]))
low=gap[0][0]
print('bank 1 tiles: %d bytes at the start, lists up to %04x and %04x'%(len(redraw.table()),low,at))
assert at<=0x8000
patch(0x14d38,'6c6c6c1c',bytes.fromhex('6c6c6c6c'))      # world map: a dot of grass in the sand of two places, not to be told from it in grey
# places with a palette of their own (src/places.asm): the lists lie after the last tile set list
heads=b''; body=b''; P0=at; at+=4*len(C.PLACES)+1; room=max(gap,key=lambda g:g[1]-g[0]); shared={}
for lo,hi,maxrow,pal,cols,mask,recs in C.PLACES:
    one=bytes([maxrow-1,pal,5|pal&8])+b''.join(col(x) for l in range(4) for x in lv([C.rgb(v) for v in cols],l))+b''.join(bytes([y,x,w,mask]) for y,x,w in recs)+b'\xff'
    if lo>=0x30: one=one[35:]      # the world map needs no colours
    p=at+len(body)
    if one in shared: p=shared[one]
    elif p+len(one)>0x7b18: p=room[0]; room[0]+=len(one); assert room[0]<=room[1]; lay(p,one)      # no room behind the others (0x7b18: src/strip.asm)
    else: body+=one
    shared[one]=p; heads+=bytes([lo,hi,p&255,p>>8])
lay(P0,heads+b'\xff'+body); at+=len(body); assert at<=0x7b18,hex(at)
lay(tab['WingPal'],b''.join(col(lv([(255,255,255),C.rgb(C.WING2),C.rgb(0x16),C.rgb(0x0f)],l)[3]) for l in range(4)))
codeW,_=assemble(defs+'\n'+open('src/wing.asm').read(),tab['Wing'],{k:v for k,v in tab.items() if k not in('Cast','Over','Fire','Flames','Letters','Ink','Wing','Lava')}); assert tab['Wing']+len(codeW)<=tab['InkPal'],len(codeW); lay(tab['Wing'],codeW)
lay(tab['InkPal'],b''.join(col(x) for l in range(4) for x in (lambda k,a,b:lv([(255,255,255),b,a,k],l))(*map(C.rgb,C.INK))))
codeI,_=assemble(defs+'\n'+open('src/ink.asm').read(),tab['Ink'],{k:v for k,v in tab.items() if k not in('Cast','Over','Fire','Flames','Letters','Ink','Lava')}); assert tab['Ink']+len(codeI)<=tab['Letters'],len(codeI); lay(tab['Ink'],codeI)
lay(tab['EdgeTiles'],b''.join(redraw.enc(redraw.hero(t)) if t in redraw.HERO.values() else ORG[0x1c000+16*(t-0x40):][:16] for t in(0x42,0x44,0x45,0x46,0x48))); assert {t for t in [*redraw.HERO.values(),*redraw.EDGE.values(),*redraw.alts()] if t<0x49}<={0x42,0x44,0x45,0x46,0x48}     # src/letters.asm puts back these
assert tab['Ink']+len(codeI)<=tab['Lava'],len(codeI); codeV,_=assemble(defs+'\n'+open('src/lava.asm').read(),tab['Lava'],dict(LevelBg=tab['LevelBg'],LavaPal=tab['LavaPal'],Strip=0x7b18)); assert tab['Lava']+len(codeV)<=tab['Letters'],len(codeV); lay(tab['Lava'],codeV); codeT,_=assemble(defs+'\n'+open('src/strip.asm').read(),0x7b18,{}); assert at<=0x7b18 and 0x7b18+len(codeT)<=tab['WingPal'],(hex(at),len(codeT)); lay(0x7b18,codeT)
codeL,_=assemble(defs+'\n'+open('src/letters.asm').read(),tab['Letters'],{k:v for k,v in tab.items() if k not in('Cast','Over','Fire','Flames','Letters')}); assert tab['Letters']+len(codeL)<=tab['Cast'],len(codeL); lay(tab['Letters'],codeL)
codeC,_=assemble(defs+'\n'+open('src/cast.asm').read(),tab['Cast'],{k:v for k,v in tab.items() if k not in('Cast','Over','Fire','Flames')}); assert tab['Cast']+len(codeC)<=tab['Over'],len(codeC); lay(tab['Cast'],codeC)
assert tab['Cast']+len(codeC)<=tab['LavaPal'],len(codeC); lay(tab['LavaPal'],b''.join(col(x) for l in range(4) for x in lv([C.rgb(v) for v in C.LAVA],l)))
codeK,SK=assemble(defs+'\n'+open('src/corner.asm').read(),room[0],{}); assert room[0]+len(codeK)<=room[1],(len(codeK),room); lay(room[0],codeK); room[0]+=len(codeK)
SP=room[0]; room[0]+=4; assert room[0]<=room[1],hex(SP); k,a,b=map(C.rgb,C.FALL); lay(SP,b''.join(col(x) for x in lv([(255,255,255),b,a,k],0)[2:]))      # src/stones.asm: colours 2 and 3
codeO,_=assemble(defs+'\n'+open('src/stones2.asm').read(),room[0],dict(Wing=tab['Wing'])); SO=room[0]; room[0]+=len(codeO); assert room[0]<=room[1],len(codeO); lay(SO,codeO)
codeN,_=assemble(defs+'\n'+open('src/stones.asm').read(),0x50c8,dict(LevelOb1=tab['LevelOb1'],Wing=tab['Wing'],StonePal=SP,StonesOut=SO,SceneSet=tab['SceneSet'],ROADS=C.ORDER.index('road'))); assert len(codeN)<=0x38,len(codeN); lay(0x50c8,codeN)
codeP,_=assemble(defs+'\n'+open('src/places.asm').read(),tab['Over'],{'Corner':SK['Corner'],'Stone':SK['Stone'],'Stones':0x50c8,**{k:v for k,v in tab.items() if k not in('Over','Fire','Flames')},'Palettes':S8['Palettes'],'Places':P0}); assert tab['Over']+len(codeP)<=tab['Fire'],len(codeP); lay(tab['Over'],codeP); at=tab['Over']+len(codeP)
codeF,_=assemble(defs+'\n'+open('src/fire.asm').read(),tab['Fire'],{k:v for k,v in tab.items() if k!='Fire'}); assert len(codeF)<=0x6b,len(codeF); assert at<=tab['Fire'],hex(at); lay(tab['Fire'],codeF); lay(0x7f00,redraw.fire())
# the autosave (src/save.asm), bank 10, and battery RAM. The ways to it lie in the gaps between the first routines of bank 0
Ug=bytes(v&0xfe|w&1 if i>=10 else v for i,(v,w) in enumerate(zip(ORG[0x143b0:0x143c0],ORG[0x1430e:0x14310]*8)))       # the U of U.S.A. without the dot at its foot (the ground is that of the T's last row)
codeS,SS=assemble(defs+'\n'+open('src/save.asm').read(),0x4000,dict(Text=0x4400,U=0x4410,AskRows=0x4430,MenuRows=0x4480)); assert len(codeS)<=0x400,len(codeS)
R[0x28000:0x28000+len(codeS)]=codeS; R[0x28400:0x28420]=bytes.fromhex('8d8898919698af97')+bytes(8)+Ug
# the question before a new game, in the title's letters (tiles 87-9a, U and V made here): four rows of 20 cells, and the menu's own rows to put back
import redraw; TL={' ':0x0f,'U':0xaf,'V':0xb0,**dict(zip('WOD',(0x87,0x88,0x89))),'C':0x8d,**dict(zip('STARPLIENBY',range(0x90,0x9b)))}; rows=lambda L:b''.join(bytes(TL[c] for c in l.center(20)) for l in L)
R[0x28420:0x28430]=redraw.letter_v(); R[0x28430:0x28480]=rows(['YOUR AUTOSAVE WILL','BE ERASED','',' '*5+'NO'+' '*5+'YES'+' '*5]); R[0x28480:0x284d0]=rows(['  START    PASSWORD ','','CONTINUE',''])
patch(0x8130,'fa62c2e60828a5',bytes.fromhex('0e04cdf80028a5'))
patch(0x76,'00'*11,bytes.fromhex('3e0aeac5c3ea0030c30040')); patch(0x96,'00'*10,bytes.fromhex('0e01c376000e00c37600')); patch(0xf6,'00'*10,bytes.fromhex('0e02cd7600c3ed00'))
patch(0x570,'fa06dfe601ea06df',bytes.fromhex('fac5c347cd9b0000')); patch(0x1de,'cdff25',bytes.fromhex('cd9600')); patch(0x8051,'cd4900',bytes.fromhex('cdf600'))
patch(0x8054,'218899',bytes.fromhex('218299')); patch(0x805c,'21c899',bytes.fromhex('218b99')); patch(0x80dc,'fac0c7e601cb37c670ea00c03e38ea01c0',bytes.fromhex('0e03cdf800')); patch(0x8111,'2808',bytes.fromhex('1808')); patch(0x813b,'fac0c70fd0c32444',bytes.fromhex('fac0c73dc0c32444'))
R[0x147]=3; R[0x149]=2
# the fringe round the characters (src/mask.asm, tools/fringe.txt), bank 11
PT,PI,PL=redraw.pose_tables(); assert len(PI)+len(PL)<=0x100; R[0x2cf00:0x2d000]=PT; R[0x2d000:0x2d000+len(PI)+len(PL)]=PI+PL      # bank 11, $4f00 and $5000: his tiles that differ by the pose (src/pose.asm)
codeB,SB=assemble(defs+'\n'+open('src/city.asm').read()+open('src/pose.asm').read(),0x6000,dict(SlopeTiles=0x4d80,PoseTab=0x4f00,PoseIdx=0x5000,PoseList=0x5000+len(PI))); R[0x2e000:0x2e000+len(codeB)]=codeB      # bank 11, $6000: slopes before a wall (src/city.asm), and src/pose.asm
import fringe; codeM,_=assemble(defs+'\n'+open('src/mask.asm').read(),0x4000,dict(Bases=0x57f0,Index=0x5800,Small=0x4dc0,City=SB['City'])); assert len(codeM)<=0x100,len(codeM)
ix,bases,body=fringe.layout(); R[0x2c000:0x2c000+len(codeM)]=codeM; R[0x2c100:0x2c100+len(body)]=body; R[0x2d7f0:0x2d800]=bases; R[0x2d800:0x2e000]=ix; assert 0x4100+len(body)<=0x4d80; R[0x2cdc0:0x2ce00]=redraw.small_tiles(); R[0x2cd80:0x2cda0]=redraw.enc(redraw.slope_wall())+redraw.enc(redraw.ramp_wall()); codeN,_=assemble(defs+'\n'+open('src/partner.asm').read(),0x4e00,dict(Night=SB['Night'],Pose=SB['Pose'],Back=SB['Back'])); assert len(codeN)<=0x100,len(codeN); R[0x2ce00:0x2ce00+len(codeN)]=codeN; print('fringe masks end at %04x'%(0x4100+len(body)))
patch(0x2021,'3e01ea9dc7c9',bytes.fromhex('3e01')+j('MaskCall')+b'\xc9'); patch(0x202b,'3e01ea9dc7eab0c7c9',bytes.fromhex('3e01eab0c7')+j('MaskCall')+b'\xc9')
lay(0x5800,bytes(C.oklass(a)<<4|C.bgklass(a) for a in range(0x18000,0x20000,16)))
R[0x143]=0x80; R[0x148]=3
x=0
for a in range(0x134,0x14d): x=(x-R[a]-1)&255
R[0x14d]=x; R[0x14e:0x150]=b'\0\0'
# the global checksum is made 0 with filler bytes: a stray jump into the header then runs into $0150, as in the original
s=sum(R)&0xffff; p=0x3ff00
while s: v=min(s,255); assert R[p]==255; R[p]-=v; s-=v; p-=1
assert sum(R)&0xffff==0
out=sys.argv[1] if len(sys.argv)>1 else 'build/gq-dx.gb'; os.makedirs(os.path.dirname(out) or '.',exist_ok=True); open(out,'wb').write(R)
for n,b in X.items(): p=R[B+0x7a50+2*C.ORDER.index(n)]|R[B+0x7a51+2*C.ORDER.index(n)]<<8; assert bytes(R[B+p:B+p+len(b)])==b,'the list of %s at %04x is overwritten'%(n,p)
import zlib; print(out,len(R),'crc32 %08X'%zlib.crc32(R),'bank0 free',0xb10-0x9c2-len(code0),'bank8 code',len(code8))
