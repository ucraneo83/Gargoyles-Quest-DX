# the autosave at the end of every stage: the game's own ways out after the stage's boss (0:26d0, 27f5, 287b, 28fc, 2973). Switched off and continued: same place, spot, deeds, items, and
# what the first person there says. t_save5.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; import t_save as T; from t_save import *
from warp import boot as BT, warp as WP
def read(g):       # what is said there, page by page
    o=[]
    for z in range(40): g.run(20,"a" if z%2 else ""); v=g.vram(0); w=bytes(v[0x1c00:0x1c00+32*8]); w not in o and o.append(w)
    return o
def one(a):
    rom,n,pc=a; T.F.CUR=None; T.F.MODEL=1; bad=[]; g=BT(rom,1); WP(g,0,n,0,300); g.wr(0xdf18,21); g.wr(0xdf17,5); sram(g,bytes(0x800)); g.brk(-1); g.wr(0xc3c5,1); g.wr(0x3000,1); L.gb_setpc(g.p,pc)
    g.brk(0x01e1); hit=[z for z in range(600) if g.run(1)][:1]; g.brk(-1); s=sram(g); any(s) or bad.append("no save"); hit or bad.append("no change of place"); want=kept(g)
    h=on(rom,1,s); item(h)=="CONTINUE" or bad.append("no CONTINUE"); h.brk(0x01e1); h.run(5,"start"); [0 for z in range(300) if h.run(1) and 0]; h.brk(-1)
    g.run(400); h.run(400); I=[("stage %d left"%(n+1),g.img()),("continued",h.img())]; p=place(g),place(h); p[0]==p[1] or bad.append("%s / %s"%p)
    q=[tuple(x.rd(c) for c in(0xc206,0xc207,0xc203,0xc204,0xdf31,0xdf2e)) for x in(g,h)]; q[0]==q[1] or bad.append("stands %s / %s"%tuple(q)); r=read(g),read(h); set(r[0])==set(r[1]) or len(set(r[0])^set(r[1]))<=2 or bad.append("other words: %d pages, %d"%(len(r[0]),len(r[1])))
    k=kept(g),kept(h); D=[hex(i) for i in range(512) if k[0][i]!=k[1][i] and i-0x180 not in(0,1,9,5,0xa,0xb,0xc,0xd,0x33,0x34)]; D and bad.append("bytes %s"%D[:6])
    return n,"room %02x, vials %d"%(h.rd(0xdf03),h.rd(0xdf18)),bad,I
if __name__=="__main__":
    with ProcessPoolExecutor(3) as e: Q=list(e.map(one,[(sys.argv[1],n,p) for n,p in((0,0x26d0),(1,0x27f5),(2,0x287b),(3,0x28fc),(4,0x2973))]))
    for q in Q: print("stage",q[0]+1,q[1],q[2] or "ok")
    sheet(sum([q[3] for q in Q],[]),sys.argv[2],4); print("FAIL" if any(q[2] for q in Q) else "PASS")
