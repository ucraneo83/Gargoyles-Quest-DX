# where the mono comparison differs: are the two machines at the same frame count, and does game state (not sound) agree?
import sys,random; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
rom='build/gargoyles-quest-dx.gbc'; H=open(rom,'rb').read().index(bytes.fromhex('afea67c276c9'),0x9c2)+4
J=ACTION+TOWNS; todo=[(0,4,0),(0,3,1),(1,0x1d,0),(0,0x22,0)]; sc=todo[int(sys.argv[1])]; j=J.index(sc)
A=boot('roms/gq1.gb',0);B_=boot(rom,0); warp(A,*sc,0);warp(B_,*sc,0); r=random.Random(j); A.brk(0x94);B_.brk(H); f0=(A.reg('frame'),B_.reg('frame')); out=[]; prev=None; game=0
for z in range(700):
    if z%9==0: b=r.choice(['right','right','right+a','left','a','b','right+b','up','down','start'])
    A.run(400,b);B_.run(400,b); df=(B_.reg('frame')-f0[1])-(A.reg('frame')-f0[0])
    wa,wb=A.wram(),B_.wram(); g=[q for q in range(0x2000) if wa[q]!=wb[q] and not 0xa0<=q<0x100 and not 0x1d40<=q<0x1f00]
    game+=bool(g)
    if df!=prev: out.append((z,'frame shift',df,'snd/other diff',sum(x!=y for x,y in zip(wa,wb)),'game bytes',len(g))); prev=df
print(sc,'steps with game-state difference',game,out[:5])
