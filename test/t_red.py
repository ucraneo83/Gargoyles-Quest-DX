# Firebrand, red all over (build 28; wish of the user, who chose it from a sheet of all his poses): the original's own drawing in his three reds, wings and all,
# without the light line round him, and no blue. tools/hero_red.py says for every tile of his which dots change against the ROM, and for nine tiles which other
# dots in which poses (a second tile of the pose on the screen tells). Checked here: (1) from the rom alone, every picture of every animation of his, put together
# as the colour machine does it (class table, tiles of video bank 1, the lists of src/pose.asm): every tile dot for dot as the table says, in palette 1;
# (2) in play, every sprite of his on every picture, from the sprite memory and the video memory; (3) his palette has black and the two reds.
# t_red.py rom [out.png]
import sys,random; sys.dont_write_bytecode=True; sys.path[:0]=["core","test","tools"]; from sprites import *; import redraw, colors as C
rom=open(sys.argv[1],"rb").read(); dec=lambda d:np.array([[(d[2*y]>>(7-x)&1)|(d[2*y+1]>>(7-x)&1)<<1 for x in range(8)] for y in range(8)])
B1={}; p=0x24000        # bank 9: tiles of video bank 1, written at the start: address (high, low), 16 bytes; 0 ends
while rom[p]: B1[(rom[p]&31)*16+(rom[p+1]>>4)]=rom[p+2:p+18]; p+=18
KL=lambda t:rom[0x21800+(0x1c000+16*(t-0x40)-0x18000)//16]>>4; PT=rom[0x2cf00:0x2d000]; PI=0x2d000; PL=0x2d000+9; ROMT=lambda t:rom[0x1c000+16*(t-0x40):][:16]
def want(t,others):     # the drawing of tile t while these tiles are on the screen
    return next((d for w,d in redraw.DRAW[t] if w in others or not w))
def machine(t,cond):    # what the colour machine shows for the game's tile t: number, palette and bank, after src/pose.asm
    k=KL(t); s=PT[t]>>4
    if s and k==9:
        q=PL+rom[PI+s-1]
        while rom[q]:
            if rom[q]&cond: return rom[q+1],rom[q+2]
            q+=3
    return t,k
def shown(n,k): return dec(B1[n]) if k&8 else dec(ROMT(n))
bad=[]; poses=0; seen=set(); ims=[]; RGB=np.array([(88,112,96),C.rgb(0x0f),C.rgb(0x16),C.rgb(0x26)],np.uint8)
for a in [*range(10),0x0c]:
    for i,f in enumerate(dict.fromkeys(anim(a))):
        fr=frame(f)
        if any(not 0x40<=q[2]<0xd0 for q in fr): continue
        poses+=1; tiles={q[2] for q in fr}; cond=0
        for t in tiles:
            if KL(t)==9: cond|=PT[t]&15
        y0=min(q[0] for q in fr); x0=min(q[1] for q in fr); im=np.zeros((max(q[0] for q in fr)-y0+8,max(q[1] for q in fr)-x0+8),int)
        for y,x,t,at in reversed(fr):
            if t not in redraw.DRAW: continue
            n,k=machine(t,cond); g=shown(n,k); w=want(t,tiles); seen.add((t,next(w_ for w_,d in redraw.DRAW[t] if w_ in tiles or not w_)))
            if k&7!=1: bad.append(("pose %02x.%d tile %02x: palette %d"%(a,i,t,k&7)))
            if (g!=w).any(): bad.append(("pose %02x.%d tile %02x: %d dots are not the table's"%(a,i,t,int((g!=w).sum()))))
            g=g[::-1] if at&0x40 else g; g=g[:,::-1] if at&0x20 else g; z=im[y-y0:y-y0+8,x-x0:x-x0+8]; z[g>0]=g[g>0]
        ims.append(("%02x.%d"%(a,i),Image.fromarray(RGB[np.pad(im,4)]).resize(((im.shape[1]+8)*4,(im.shape[0]+8)*4),Image.NEAREST)))
need={(t,w) for t,l in redraw.DRAW.items() for w,_ in l if w}; miss=sorted(need-seen)
print("pictures of his animations",poses,"; drawings by pose met",len(need&seen),"of",len(need),"; not met in any animation:",[("%02x"%t,"%02x"%w) for t,w in miss])
# (2) in play
from gb import *; from warp import *; from route import alive; import colors as C
alt={n:(t,w) for (t,w),(n,k) in redraw.ALT.items() if k==9}; own0={t for (t,w),(n,k) in redraw.ALT.items() if k==1}; n=0; met=set(); shots=[]
import t_cling
def look(g,lv,z):
    global n
    if True:
        o=g.oam(); v=(g.vram(0),g.vram(1))
        if v[0][0x41*16:0x42*16]!=ROMT(0x41) and v[0][0x80*16:0x81*16]!=ROMT(0x80): return      # his tiles are not loaded (READY's letters stand in some)
        S=[tuple(o[i*4:i*4+4]) for i in range(40) if 0<o[i*4]<160]; game=[(alt[t][0] if t in alt and at&15==9 else t,t,at) for y,x,t,at in S]; others={t for t,_,_ in game}
        for t,num,at in game:
            if t not in redraw.DRAW or v[0][t*16:t*16+16]!=ROMT(t): continue
            n+=1; w=want(t,others); met.add((t,next(w_ for w_,d in redraw.DRAW[t] if w_ in others or not w_))); d=dec(v[at>>3&1][num*16:num*16+16])
            if at&7!=1 and len(bad)<30: bad.append("level %s picture %d: tile %02x in palette %d"%(lv,z,t,at&7))
            if (d!=w).any() and len(bad)<30: bad.append("level %s picture %d: tile %02x shown as %02x bank %d: %d dots are not the table's, with %s"%(lv,z,t,num,at>>3&1,int((d!=w).sum()),sorted("%02x"%c for c in others&set(redraw.COND))))
for what,pos in(("left",(0x174,0x118)),("right",(0x1c4,0x138))):      # holding on to the tree of the first stage, still and spitting fire (as test/t_cling.py)
    g=t_cling.to(sys.argv[1],0,0,pos); side="right" if what=="left" else "left"
    for f in range(150): alive(g); g.run(1,"a+"+side if f<24 and what=="left" else "a" if f in(1,2,3) else side if f<60 else "b" if f%20<4 else ""); look(g,what,f)
for lv in range(4):
    g=boot(sys.argv[1],1); warp(g,0,2 if lv<2 else 0,0,0); g.wr(0xdf38,lv); g.wr(0xdf16,lv); g.run(1)
    for q in range(46): g.wr(0xdf38,lv); g.wr(0xdf16,lv); g.run(10)
    r=random.Random(lv)
    for z in range(700):
        g.wr(0xdf15,2); g.wr(0xdf38,lv); g.run(2,r.choice(['b','b','a','right','right+a','left','left+a','a','a',''])); look(g,lv,z)
    pal=g.pal(1)[8:16]; cols=[pal[2*i]|pal[2*i+1]<<8 for i in range(1,4)]; r5=lambda c:sum(min(31,round(x*31/255))<<5*i for i,x in enumerate(C.rgb(c)))
    if cols!=[r5(0x0f),r5(0x16),r5(0x26)]: bad.append("level %d: his palette is %s"%(lv,[hex(c) for c in cols]))
    if any(g.bad()[:2]): bad.append("level %d: writes outside the blank %s"%(lv,g.bad()))
print("sprites of his checked in play",n,"; drawings by pose met in play",len({m for m in met if m[1]}),"of",len(need))
for b in bad[:30]: print("  ",b)
if len(sys.argv)>2: sheet(ims,sys.argv[2],9,1)
print("FAIL %d"%len(bad) if bad or miss or n<2000 else "PASS")
