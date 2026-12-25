# every change of screen met in natural play (doors, town gates, battles on the map, defeat, the way back): each picture from 40 before to 160 after.
# blip = the picture jumps and is back within three; cells = background cells shown in a palette that is not their tile's (not while the screen is one plain colour). t_trans.py rom out.png [0|1 grey or colour] [steps]
import sys,random; sys.path[:0]=["core","test","tools"]; from t_foes import *; import numpy as np; from gqmap import TOWNS; import places
BOOT=boot
def shot(g): return np.frombuffer(ctypes.string_at(L.gb_fb(g.p),160*144*4),np.uint32).reshape(144,160)&0xffffff
def lum(f): return float(((f>>16&255)*.3+(f>>8&255)*.59+(f&255)*.11).mean())
def wrong(g):       # as t_foes.cells, but also while a refresh is under way: that is what is seen
    io=g.io()
    if not io[0x40]&0x80 or g.rd(0xc669)==0: return 0
    v0,v1=g.vram(0),g.vram(1); w=ctypes.string_at(L.gb_wram(g.p),0x8000); b=w[0x2100:0x2200]; e=0; x0,y0=io[0x43]>>3,io[0x42]>>3; M=0x1c00 if io[0x40]&8 else 0x1800
    for y in range(min(18,io[0x4a]//8 if io[0x40]&0x20 else 18)):
        for x in range(20): m=M+((y0+y)&31)*32+((x0+x)&31); e+=not places.ok(g,m,v1[m],b[v0[m]])
    return e
def page1(g):       # read from work ram page 1 itself: while the colours of a new place are made, page 2 is the one in view
    w=ctypes.string_at(L.gb_wram(g.p),0x8000)[0x1f00:0x1f10]; return w[1],w[3] if w[1]&1 else w[2],w[6]
def one(a):
    rom,(t,n,sub),seed,model,steps=a; g=BOOT(rom,model); warp(g,t,n,sub,150); r=random.Random(seed); H=[]; BL=[]; ev=[]; k=0; st=lambda:page1(g); m=st(); goal=0; b=""; since=0
    while k<steps:
        if goal<=0:
            if m[0]&1: b=r.choice(["right","left","up","down"]); goal=r.choice([16,32,64,96])
            else: b=r.choice(["right","right+a","b","left","a","","right+b"]); goal=r.choice([6,12,24])
        if not m[0]&1 and since>700: b="down"      # long enough in a battle: he lets himself be beaten
        g.run(1,b if not(m[0]&1 and k%97<6) else "a" if k%97<4 else ""); k+=1; goal-=1; since+=1; now=st()
        H.append((shot(g).copy(),wrong(g) if model else 0,m)); 
        if now!=m: ev.append((len(H)-1,m,now)); m=now; since=0
    out=[]
    for i,a_,b_ in ev:
        lo,hi=max(1,i-40),min(len(H)-4,i+160); bl=[]; cel=[]; seq=[]
        for q in range(lo,hi):
            d=(H[q][0]!=H[q-1][0]).mean()
            if d>.12:
                for c in(1,2,3):
                    if (H[q+c][0]!=H[q-1][0]).mean()<.03 and (H[q+c][0]!=H[q+c-1][0]).mean()>.1: bl.append((q-i,c,round(d,2))); break
            if H[q][1] and H[q][0].min()!=H[q][0].max(): cel.append((q-i,H[q][1]))
            if not seq or (H[q][0]!=seq[-1][1]).mean()>.25: seq.append((q-i,H[q][0]))
        for z,c,d in bl[:1]: BL.append(("%d:%02x %s>%s %d"%(t,n,a_[0],b_[0],z),[H[i+z+v][0] for v in range(-2,6)],[H[i+z+v][0] for v in(-2,)]))
        out.append(("%d:%02x"%(t,n),a_,b_,bl,cel,[(z,round(lum(f))) for z,f in seq],seq,[sum(1 for q in range(lo,hi) if H[q][0].min()==H[q][0].max())]))
    return out,BL
def pic(f): return Image.frombytes('RGBX',(160,144),f.astype('<u4').tobytes(),'raw','BGRX').convert('RGB')
if __name__=="__main__":
    rom=sys.argv[1]; model=int(sys.argv[3]) if len(sys.argv)>3 else 1; steps=int(sys.argv[4]) if len(sys.argv)>4 else 2600
    with ProcessPoolExecutor(8) as e: Q0=list(e.map(one,[(rom,x,5,model,steps) for x in TOWNS])); Q=sum([q[0] for q in Q0],[]); B=sum([q[1] for q in Q0],[])
    K={}; 
    for q in Q: K.setdefault((q[1][0],q[2][0],q[1][1] if 0 else 0),[]).append(q)
    print("changes of screen",len(Q),{{0:"stage",1:"map",2:"battle",129:"beaten"}.get(a,str(a))+" to "+{0:"stage",1:"map",2:"battle",129:"beaten"}.get(b,str(b)):len(v) for (a,b,_),v in K.items()})
    I=[]; nb=nc=0
    for q in Q:
        if q[3] or q[4]: print(q[0],q[1],"->",q[2],"BLIP" if q[3] else "",q[3][:6],"cells",q[4][:6],"..%d"%len(q[4]) if len(q[4])>6 else ""); nb+=bool(q[3]); nc+=bool(q[4])
    for k,v in K.items():
        for q in sorted(v,key=lambda q:-(len(q[3])*10+len(q[4])))[:4]: print("   ",q[0],q[1],"->",q[2],"brightness",q[5][:18]); S=q[6][:14]; I+=[("%s %d"%(q[0],z),pic(f)) for z,f in S]+[("",Image.new("RGB",(160,144)))]*(14-len(S))
    print("white pictures between two places: mostly",max(W_,key=W_.count) if (W_:=[w for q in Q for w in q[7]]) else 0); print("with a blip",nb,"with wrong cells",nc); sheet(I,sys.argv[2],14); B and sheet([(n if j==0 else "",pic(f)) for n,F_,_ in B[:12] for j,f in enumerate(F_)],sys.argv[2].replace(".png","b.png"),8)
