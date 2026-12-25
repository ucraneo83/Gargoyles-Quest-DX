# the autosave in play: he walks at random through towns, rooms and maps, meets enemies on the map and comes back from them; after every save a second machine is switched on with that battery,
# CONTINUE chosen, and has to show the same place, the same man at the same spot. t_save2.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; from t_save import *; import random
def one(a):
    rom,md,m,seed=a; bad=[]; I=[]; F.CUR=None; F.MODEL=md; g=BT(rom,md); sram(g,bytes(0x800)); warp(g,1,m,0,200); r=random.Random(seed); s=sram(g); saves=0; kinds=set(); battles=0; z=0
    while z<7000 and saves<4:
        b=r.choice(["left","right","up","down"]*4+["a",""]); w=r.choice([16,32,64])
        for q in range(w):
            g.run(1,b if b!="a" or q<4 else ""); z+=1; t=sram(g)
            if g.rd(0xdf01)&3==2 and md>=0 and g.rd(0xdf02)>=0x19:      # an enemy on the map: some pictures there, then won, as the game ends it (0:2b26)
                go(g,"",300); battles+=1; ok0=sram(g)==s; ok0 or bad.append("written on entering a battle"); g.wr(0xdf32,0); L.gb_setpc(g.p,0x2b26); go(g,"",60); t=sram(g); t!=s or bad.append("no save after a battle"); kinds.add("battle")
            if t!=s: break
        if t==s: continue
        s=t; saves+=1; go(g,"",330); z+=330; p=place(g); kinds.add("%02x"%g.rd(0xdf03)); h=on(rom,md,s); go(h,"start",5); go(h,"",420); q_=place(h)
        A=[G(x,k) for x in(g,h) for k in(0xc206,0xc203,0xc364,0xc362)]
        if p!=q_: bad.append("%02x: %s / %s"%(m,p,q_))
        if A[:4]!=A[4:]: bad.append("%02x: at %s / %s"%(m,A[:4],A[4:]))
        if any(h.bad()): bad.append("bad writes")
        if len(I)<4: I+=[("%02x played"%m,g.img()),("continued",h.img())]
    return "%d:%02x.%d"%(md,m,seed),saves,battles,sorted(kinds),bad,I
if __name__=="__main__":
    J=[(sys.argv[1],md,m,s) for md,m,s in((1,1,1),(1,2,2),(1,0,3),(1,0x15,4),(1,0x25,5),(1,4,6),(0,1,7),(0,0,8),(0,0x15,9))]
    with ProcessPoolExecutor(3) as e: Q=list(e.map(one,J))
    for q in Q: print(q[0],"saves",q[1],"battles",q[2],q[3],q[4] or "ok")
    sheet(sum([q[5] for q in Q],[]),sys.argv[2],8); n=sum(q[1] for q in Q); print(n,"saves"); print("PASS" if n>=12 and sum(q[2] for q in Q)>=2 and not any(q[4] for q in Q) else "FAIL")
