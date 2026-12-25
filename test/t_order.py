# overlapping characters must not trade places: the game reverses its drawing order every four pictures. The grey machine shows the left sprite in front whatever
# the order; the colour one goes by the order. Counts, from one picture to the next, dots where the same two sprites change who is in front, and of
# those the ones on lines with more than ten sprites (there the console must drop some and the game takes turns on purpose).
# Flies past everything as t_flick.py. t_order.py rom out.png [0|1 = grey or colour] [part parts]
import sys; sys.path[:0]=["core","test","tools"]; import t_flick as F; from t_flick import *
class Order(F.Watch):
    def __init__(s,job): super().__init__(job); s.last=None; s.flips=[0,0,0,0]; s.bestn=0; s.best=None; s.lag=0
    def see(s,g):
        s.n+=1; o=g.oam(); 
        S=[(o[i*4+2],o[i*4+3],o[i*4+1]-8,o[i*4]-16) for i in range(40) if 0<o[i*4]<160]
        A,s.last=s.last,(S,g.oam())
        if not A or A[1]==s.last[1]: return
        B=S; A=A[0]; k=lambda e:(e[0],e[1]&0x6f); pos={}
        for j,e in enumerate(B): pos.setdefault(k(e),[]).append(j)
        M=[]; used=set()
        for i,e in enumerate(A):
            for j in pos.get(k(e),()):
                if j not in used and abs(B[j][2]-e[2])<4 and abs(B[j][3]-e[3])<4: M.append((i,j)); used.add(j); break
        R=(lambda q,i:(q[i][2],i)) if not F.MODEL else (lambda q,i:i)
        line=[0]*176
        for e in B:
            for y in range(e[3],e[3]+8): line[y+16]+=1
        v=None; n=m=0
        for a in range(len(M)):
            for b in range(a):
                (i,j),(p,q)=M[a],M[b]
                if abs(B[j][2]-B[q][2])<8 and abs(B[j][3]-B[q][3])<8 and (R(A,i)<R(A,p))!=(R(B,j)<R(B,q)):
                    v=v or [g.vram(0),g.vram(1)]
                    def dots(e):
                        d=v[e[1]>>3&1 if F.MODEL else 0][e[0]*16:e[0]*16+16]; D={}
                        for y in range(8):
                            r=7-y if e[1]&0x40 else y
                            for x in range(8):
                                c=x if e[1]&0x20 else 7-x; t=(d[r*2]>>c&1)|(d[r*2+1]>>c&1)<<1
                                if t: D[(e[2]+x,e[3]+y)]=(t,e[1]&7 if t>1 and F.MODEL else e[1]&0x10)
                        return D
                    P,Q=dots(B[j]),dots(B[q])
                    for z in P.keys()&Q.keys():
                        if P[z]!=Q[z] and 0<=z[0]<160 and 0<=z[1]<128: n+=line[z[1]+16]<=10; m+=line[z[1]+16]>10
        if n: s.flips[0]+=1; s.flips[1]+=n
        if m: s.flips[2]+=1; s.flips[3]+=m
        if n>s.bestn: s.bestn=n; s.best=g.img()
def work(j):
    F.CAUSE=False; W0=F.Watch; F.Watch=Order; box=[]; init=Order.__init__
    class O2(Order):
        def __init__(s,job): super().__init__(job); box.append(s)
    F.Watch=O2; r=F.work(j); F.Watch=W0; w=box[0]; return r[0],r[1],w.n,w.flips,w.bestn,w.best
if __name__=="__main__":
    rom=sys.argv[1]; model=int(sys.argv[3]) if len(sys.argv)>3 else 1; part,parts=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,1)
    J=[(1,rom,n,0,model) for n in(5,4,1,2,3,0,6,8,0xa,0xc,0xd,0xf,0x11)]+[(1,rom,n,1,model) for n in range(6)]+[(0,rom,j,0,model) for j in "19 1a 1b 1c 1d 1e 20 21".split()+["%x.%d"%(n,v) for n in range(0x19,0x1f) for v in range(3)]]
    with ProcessPoolExecutor(8) as e: Q=list(e.map(work,J[part::parts]))
    T=[0]*5; I=[]
    for job,msg,n,f,bn,im in Q:
        T[0]+=n; T=[T[0]]+[a+b for a,b in zip(T[1:],f)]; 
        if any(f): print("%-5s %6d pictures: places traded in %5d (%6d dots, up to %3d); on full lines %5d (%6d dots)"%(job,n,f[0],f[1],bn,f[2],f[3]))
        if im: I.append((job+" %d"%bn,im))
    print("TOTAL %d pictures: traded in %d (%d dots); on full lines %d (%d dots)"%tuple(T)); I and sheet(I,sys.argv[2],8)
