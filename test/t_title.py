# opening, title, password entry, defeat and game over, and the ending (tile sets in order: 21 24 00 02 03 04 21 00 24), every picture of the whole screen: dots that change and change back every 1, 2 or 4 pictures, single stray
# pictures (gone again within three), blank pictures between two alike, background cells in another palette than their tile's. t_title.py rom out.png [0|1 grey or colour]
import sys; sys.path[:0]=["core","test","tools"]; from t_trans import *; from foes import put,lst
KEYS=["a","right","a","down"]*8+["down"]*5+["right"]*6+["a","","","","","left","a","a","up","a"]
def one(a):
    rom,model,k,press=a; name={0:"power on",1:"ending",3:"start",4:"password",5:"defeat"}[k]+(", buttons" if press else "")
    if k in(0,3,4): g=GB(rom,model)
    elif k==5: g=boot(rom,model); warp(g,0,0,0,280); foe=[v for q,v in lst(g).items() if q[0] in(0x26,0x27)][0]
    else: g=start(rom,"21",model); g.brk(-1); g.run(30); [g.wr(0xc200+q*256,0) for q in range(5,24)]; L.gb_setpc(g.p,0x3466)      # the ending, from the last boss's room
    N={1:9800,4:2400,5:3200}.get(k,3600); SC=[]; F=[]; hit={}; film=[]; last=None; same=0; b0=g.bad()
    def note(w,n,f0,f1): e=hit.setdefault(w,[0,0,[]]); e[0]+=1; e[1]=max(e[1],n); len(e[2])<12 and e[2].append(z); len(e)<4 and e.append((f0,f1))
    names=set(); paper=set(); steady=0
    for z in range(N):
        b=""
        if k==3: q=z%64; b="" if z<700 else "start" if z<1400 and q<4 else ["right","down","a","down","a","left","a","select"][z//64%8] if z>=1400 and q<5 else ""
        elif k==4:       # the entry screen: letters, END (wrong), the arrows, a correction
            q=z-1000; b="start" if 700<=z<705 else "down" if 900<=z<905 else "start" if 950<=z<955 else (KEYS[q//18%len(KEYS)] if q>=150 and q%18<5 else "")
        elif k==5:       # enemies on top of him until GAME OVER, then the room with the old one
            if z%110==0 and z<1000: put(g,foe,foe[7],foe[8],G(g,0xc206)+10,G(g,0xc203))
            b="a" if z>1150 and z%80<4 else ""
        elif press: b="a" if z%90<4 else ""
        g.run(1,b); f=shot(g).copy(); F.append(f); w=wrong(g) if model else 0; flat=f.min()==f.max()
        if w and not flat: note("wrong cells",w,f,f)
        if model and k==1 and not flat and (not SC or SC[-1]!=g.rd(0xff8b)): SC.append(g.rd(0xff8b))
        if model and k==1 and g.rd(0xff4a)==96 and g.rd(0xff40)&0x20 and g.rd(0xff8b)!=0x24 and (g.rd(0xc669)==0x6c or g.rd(0xc669)==0x93 and g.rd(0xc57f)==0):      # the names: every letter readable, the paper as in the others
            steady=steady+1; m=g.vram(0); t=[m[(0x1c00 if g.rd(0xff40)&0x40 else 0x1800)+64+c] for c in range(20)]
            if steady>12:
                names.add(g.rd(0xff8b)); paper.add(int(f[96+12,12]))
                if any(t[c]!=0xc0 and f[112:120,c*8:c*8+8].min()==f[112:120,c*8:c*8+8].max() for c in range(1,19)): note("unreadable letter",1,f,f)
        else: steady=0
        if last is None or (f!=last).mean()>.04: 
            if same>=6 or last is None: film.append((z,f))
            last=f; same=0
        else: same+=1
        if len(F)<18: continue
        F=F[-18:]; p=F[-17:]
        if (p[16]!=p[15]).any() or (p[16]!=p[12]).any():
            a1=(p[16]==p[14])&(p[14]==p[12])&(p[15]==p[13])&(p[16]!=p[15]); a2=(p[16]==p[12])&(p[15]==p[11])&(p[14]==p[10])&(p[13]==p[9])&(p[16]!=p[14])&(p[15]!=p[13])&(p[12]==p[8])
            a4=(p[16]==p[8])&(p[8]==p[0])&(p[12]==p[4])&(p[16]!=p[12])&(p[15]==p[7])&(p[14]==p[6])&(p[13]==p[5])
            for t,m in(("every 1",a1),("every 2",a2),("every 4",a4)):
                if m.sum()>1: note(t,int(m.sum()),p[16],p[15] if t[-1]=="1" else p[14] if t[-1]=="2" else p[12])
        # stray: picture 12 jumps, one of the next three is as picture 11
        if (p[12]!=p[11]).mean()>.02:
            for c in(1,2,3):
                if (p[12+c]!=p[11]).mean()<.002: note("blank flash" if p[12].min()==p[12].max() else "stray",round((p[12]!=p[11]).mean()*100),p[11],p[12]); break
    if model and k==1 and (len(paper)!=1 or len(names)!=5): hit["names: %d places, %d colours of paper"%(len(names),len(paper))]=[1,0,[],(F[-1],F[-1])]; hit["unreadable letter"]=hit.get("unreadable letter",[1,0,[],(F[-1],F[-1])])
    return name+(" tile sets "+" ".join("%02x"%q for q in SC) if SC else ""),N,hit,film,[x-y for x,y in zip(g.bad(),b0)]
if __name__=="__main__":
    ONLY=[int(x) for x in sys.argv[5].split(",")] if len(sys.argv)>5 else []; rom=sys.argv[1]; model=int(sys.argv[3]) if len(sys.argv)>3 else 1; w=int(sys.argv[4]) if len(sys.argv)>4 else 6
    with ProcessPoolExecutor(w) as e: Q=list(e.map(one,[(rom,model,k,p) for k,p in((0,0),(3,1),(1,0),(1,1),(4,1),(5,1)) if not ONLY or k in ONLY]))
    I=[]; bad=0
    for n,N,h,film,bad_ in Q:
        print(n,N,"pictures,",len(film),"different scenes, bad",bad_); [print("    ",t,e[0],"times, up to",e[1],"at",e[2]) for t,e in h.items()]
        bad+="wrong cells" in h or "unreadable letter" in h or "blank flash" in h or any(x for x in bad_[:2]) or (model and n.startswith("ending") and not n.endswith("21 24 00 02 03 04 21 00 24"))
        I+=[("%s %d"%(n[:9]+n[-1],z),pic(f)) for z,f in film[:20]]+[("",Image.new("RGB",(160,144)))]*(20-len(film[:20]))
    X=[("%s %s %s"%(n[:9],t,x),pic(f)) for n,N,h,film,bad in Q for t,e in h.items() for x,f in zip("ab",e[3])]
    sheet(I,sys.argv[2],10); X and sheet(X,sys.argv[2].replace(".png","x.png"),8)
    print("FAIL" if bad else "PASS")
