# look.py out.png cols scale scene[@frames[:buttons]] ... ; scene = t:hex.sub or 'title' 'intro' 'pass'
import sys; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *
from concurrent.futures import ProcessPoolExecutor
ROM='build/gq-dx.gb'
def one(a):
    sc,_,rest=a.partition('@'); fr,_,bt=rest.partition(':'); fr=int(fr or 460)
    if sc=='title':
        g=GB(ROM,1); g.run(fr or 700)
        for b in bt.split(',') if bt else []: k,_,c=b.partition('*'); g.run(int(c or 8),'' if k=='-' else k)
        return a,g.img()
    old=sc[0]=='o'; sc=sc.lstrip('o'); g=boot(ROM,1)
    if sc!='start':
        t,n=sc.split(':'); n,_,sub=n.partition('.'); warp(g,int(t),int(n,16),int(sub or 0),0); old and L.gb_setpc(g.p,0x1e1); g.run(fr)
    else: g.brk(-1); g.run(fr)
    for b in bt.split(',') if bt else []:
        k,_,c=b.partition('*'); g.run(int(c or 8),'' if k=='-' else k); 
    return a,g.img()
if __name__=='__main__':
    with ProcessPoolExecutor(8) as e: L=list(e.map(one,sys.argv[4:]))
    sheet(L,sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
