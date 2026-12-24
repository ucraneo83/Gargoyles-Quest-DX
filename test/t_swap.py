# tiles of video bank 1 that differ by stage are right after every change of scene, in any order. t_swap.py rom out.png
import sys,random,ctypes; sys.path[:0]=["core","test","tools"]; from gb import *; from warp import *; from gqmap import *; import redraw, colors as C
rom=sys.argv[1]; g=boot(rom,1); s0=g.save(); own={t:redraw.enc(p) for t,p in redraw.PLACES.values()}; W=[redraw.enc(q) for q in redraw.window()]
w0,w5=([v for v,a in sorted(tileset(0,s).items()) if a in redraw.WINDOW] for s in(0,5)); SP={v:redraw.enc(redraw.SPIKES[a]) for v,a in tileset(0,2).items() if a in redraw.SPIKES}; r=random.Random(3); bad=[]; ims=[]
S=[(0,0),(0,5),(0,2),(1,0),(1,0x16),(1,1),(0,1),(0,4)]; prev=None
for k in range(40):
    t,n=r.choice(S) if k>5 else [(0,0),(1,0x16),(0,5),(0,2),(0,0),(1,0)][k]; keep=g.vram(1); g.load(s0); ctypes.memmove(L.gb_vram(g.p,1),keep,0x1800); warp(g,t,n,0,150); v=g.vram(1); st=C.setof(n+(0x30 if t else 0)); tab=C_=__import__("ctypes").string_at(L.gb_wram(g.p),0x8000)[0x2100:0x2200]
    exp={}
    if st=="city": exp=dict(zip(w0,W)); wall=[x for x,a in tileset(0,n).items() if a in(0x1ea80,0x1eb00)]; bad+=[(k,"wall",x) for x in wall if tab[x&255]!=5]
    elif st=="hollow": exp=dict(zip(w5,W))
    elif st=="world": exp={x:own[x] for x in w0+list(SP)}
    elif st=="forest": exp={**{x:own[x] for x in w5},**SP}
    bad+=[(k,st,prev,hex(x)) for x,e in exp.items() if v[x*16:x*16+16]!=e]; prev=st
    if k<6: ims.append(("%d:%02x %s"%(t,n,st),g.img()))
print("changes 40, wrong tiles",bad[:10],"bad writes",g.bad()); sheet(ims,sys.argv[2],6,2); print("FAIL" if bad or any(g.bad()[:2]) else "PASS")
