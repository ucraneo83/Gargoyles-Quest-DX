# Firebrand's arms in both reds, and the folded wing behind them as sprites of their own (src/partner.asm): standing, walking and shooting in both directions, in several stages.
# On every picture each arm tile has its partner in the same place, turned the same way, in the wings' palette, behind it; no partner is left without its arm; in grey there is none. t_arms.py rom [out.png]
import sys,random; sys.path[:0]=["core","test","tools"]; from t_foes import *; import redraw
from gqmap import gfx
P=redraw.PARTNER; N=set(P.values()); RE={t:redraw.enc(redraw.edge(t)) for t in P}; UN={n:redraw.enc(np.where(redraw.hero(t)==3,3,0)) for t,n in P.items()}
def one(a):
    rom,n,model=a; g=boot(rom,model); warp(g,0,n,0,300); r=random.Random(n); T=dict(pictures=0,arms=0,partners=0,wrong=0,left=0,tile=0); seen=set(); side=set(); D=[]; I=[]; b=""; k=0
    for z in range(700):
        if k<=0: b=r.choice(["right","left","right","left","","b","right+b","left+b"]); k=r.choice([10,20,40])
        k-=1; alive(g); g.run(1,b if "b" not in b or z%8<4 else b.replace("+b","").replace("b",""))
        o=g.oam(); S=[tuple(o[i*4:i*4+4]) for i in range(40)]; T["pictures"]+=1; v1=g.vram(1) if z%8==0 else None
        if model==0: T["left"]+=any(t in N and 0<y<160 and at&15==15 for y,x,t,at in S); continue
        A=[(i,s) for i,s in enumerate(S) if s[2] in P and s[3]&15==9 and 0<s[0]<160]; W=[(i,s) for i,s in enumerate(S) if s[2] in N and s[3]&15==15 and 0<s[0]<160]; T["arms"]+=len(A); T["partners"]+=len(W)
        for i,(y,x,t,at) in A:
            seen.add(t); side.add(at>>5&1); m=[j for j,s in W if s==(y,x,P[t],at&0xf0|15)]
            if len(m)!=1 or m[0]<i: T["wrong"]+=1; D.append((z,hex(t),y,x,m))
            if v1 and (v1[t*16:t*16+16]!=RE[t] or v1[P[t]*16:P[t]*16+16]!=UN[P[t]]): T["tile"]+=1
        for j,(y,x,t,at) in W: T["left"]+=not any((y,x,at>>4)==(s[0],s[1],s[3]>>4) and P[s[2]]==t for _,s in A)
        if A and z%97==0 and len(I)<5: I.append(("%x %d"%(n,z),g.img()))
    return n,model,T,sorted(map(hex,seen)),side,D[:4],g.bad(),I
def page(rom):      # from the fight into the ending's page, whose list is made once: its corner has the number of an arm tile, and a wing stayed on it
    g=boot(rom,1); warp(g,0,0x21,0,300)
    for z in range(40): alive(g); g.run(3,"left" if z%2 else "")
    n=0; o=g.oam(); n=sum(o[i*4+2] in N and o[i*4+3]&15==15 for i in range(40)); g.brk(-1); [g.wr(0xc200+q*256,0) for q in range(5,24)]; L.gb_setpc(g.p,0x3466); g.run(400); o=g.oam()
    return n,[tuple(map(hex,o[i*4:i*4+4])) for i in range(40) if o[i*4+2] in N and 0<o[i*4]<160]
if __name__=="__main__":
    # what the tiles are: each arm has the original's two reds where it shows, nothing where the wing is, and its partner is all of the wing
    f=0
    for t in P:
        h,e,o=redraw.hero(t),redraw.edge(t),gfx(0x1c000+16*(t-0x40)); bad=((h==2)&(o>=2)&(e!=o)).sum()+((h==3)&(e!=0)).sum(); f+=bool(bad); bad and print("tile %02x"%t,bad)
    if any((redraw.hero(t)==2).any() and t!=0x85 and t not in redraw.OTHER for t in redraw.HERO.values()): f+=1; print("an arm in one red only")
    with ProcessPoolExecutor(6) as e: Q=list(e.map(one,[(sys.argv[1],n,m) for n,m in((0,1),(1,1),(2,1),(0xd,1),(4,1),(0,0))]))
    al=set()
    for n,m,T,s,sd,D,b,_ in Q:
        al|=set(s); x=T["wrong"] or T["left"] or T["tile"] or any(b[:2]) or m and (not T["arms"] or len(sd)<2); f+=bool(x); print("stage %x"%n,"colour" if m else "grey",T,"directions",len(sd),D,"bad writes",b)
    n,b=page(sys.argv[1]); print("wings in the fight",n,"left on the ending's page",b); f+=not n or bool(b)
    miss={hex(t) for t in P}-al; print("arm tiles never met",sorted(miss)); f+=bool(miss)
    if len(sys.argv)>2: sheet(sum([(q[7]+[("",Image.new("RGB",(160,144)))]*5)[:5] for q in Q[:5]],[]),sys.argv[2],5,2)
    print("FAIL" if f else "PASS")
