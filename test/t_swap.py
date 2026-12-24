# tiles of video bank 1 that differ by stage are right after every change of scene, in any order. t_swap.py rom out.png
import sys,random,ctypes; sys.path[:0]=["core","test","tools"]; from gb import *; from warp import *; from gqmap import *; import redraw, colors as C
rom=sys.argv[1]; g=boot(rom,1); s0=g.save(); r=random.Random(3); bad=[]; ims=[]
S=[(0,0),(0,5),(0,2),(1,0),(1,0x16),(1,1),(0,1),(0,4),(0,0xc),(0,0xf),(1,0xd),(1,7),(0,6)]; prev=None
for k in range(48):
    t,n=r.choice(S) if k>5 else [(0,0),(1,0x16),(0,5),(0,2),(0,0),(1,0)][k]; keep=g.vram(1); g.load(s0); ctypes.memmove(L.gb_vram(g.p,1),keep,0x1800); warp(g,t,n,0,150); v=g.vram(1); st=C.setof(n+(0x30 if t else 0)); tab=C_=__import__("ctypes").string_at(L.gb_wram(g.p),0x8000)[0x2100:0x2200]
    fw=[redraw.enc(q) for q in redraw.window()]; exp=dict(redraw.want().get(st,{})); wn=sorted(x for x,e in exp.items() if e in fw); F=redraw.fire(); have=b''.join(v[x*16:x*16+16] for x in wn); bad+=[(k,st,'window')] if wn and not all(have[j*16:j*16+16] in [F[f*64+j*16:][:16] for f in range(4)] for j in range(4)) else []; exp={x:e for x,e in exp.items() if x not in wn}
    if st=="city": wall=[x for x,a in tileset(0,n).items() if a in(0x1ea80,0x1eb00)]; bad+=[(k,"wall",x) for x in wall if tab[x&255]!=5]
    bad+=[(k,st,prev,hex(x)) for x,e in exp.items() if v[x*16:x*16+16]!=e]; prev=st
    if k<6: ims.append(("%d:%02x %s"%(t,n,st),g.img()))
print("changes 48, wrong tiles",bad[:10],"bad writes",g.bad()); sheet(ims,sys.argv[2],6,2); print("FAIL" if bad or any(g.bad()[:2]) else "PASS")
