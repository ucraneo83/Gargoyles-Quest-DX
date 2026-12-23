import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
rom='build/gargoyles-quest-dx.gbc'
A=boot('roms/gq1.gb',0);B_=boot(rom,0); warp(A,0,0x22,0,0);warp(B_,0,0x22,0,0); same=diff=0; first=None; shifts={}
ia=[];ib=[]
for f in range(2600): A.run(1);B_.run(1);ia.append(hash(A.img().tobytes()));ib.append(hash(B_.img().tobytes()))
for f in range(8,2592):
    k=[d for d in (0,1,-1,2,-2,3,-3,4,-4,5,6,7,8) if ib[f+d]==ia[f]] if f+8<2600 else [0]
    if k: shifts[k[0]]=shifts.get(k[0],0)+1
    else: diff+=1; first=first or f
print('pictures equal (by frame shift)',shifts,'not found',diff,'first',first)
def H(g,a): 
    n=0
    return n
A=boot('roms/gq1.gb',0);B_=boot(rom,0); warp(A,0,0x22,0,0);warp(B_,0,0x22,0,0)
h=open(rom,'rb').read().index(bytes.fromhex('afea67c276c9'),0x9c2)+4; A.brk(0x94);B_.brk(h)
for z in range(700):
    ra,rb=A.run(400),B_.run(400); wa,wb=A.wram(),B_.wram(); d=[hex(0xc000+q) for q in range(0x2000) if wa[q]!=wb[q] and not 0xa0<=q<0x100 and not 0x1d40<=q<0x1f00]
    if d: print('no input: step',z,'frames',A.reg('frame'),B_.reg('frame'),ra,rb,'bank/pc',A.reg('bank'),B_.reg('bank'),d[:8]); break
else: print('no input: identical for 700 steps')
