# the autosave from the last boss to THE END, played: he walks up to the last boss in his room (10), talks, fights, comes back, talks again, room 11, the ending. At every
# change of place the battery is taken out; a second machine is switched on with it, goes on by CONTINUE and has to come to the same ending. Also after a defeat by the
# last boss (the fight again, not the ending), and once more after THE END. The rooms are compared with the original's. t_save4.py rom out.png [spoil]
# "later" is the played game again with the last talk 37 pictures later: what differs there too is only the step of an animation
# with spoil the save after the fight forgets that he won ($df2e, $da7c; sum put right), and the test has to fail
import sys,ctypes; sys.path[:0]=["core","test","tools"]; from t_death import *; import t_save as T, numpy as np
from warp import boot as BT, warp as WP
END=0x3466; N=9800; SETS="41 24 00 02 03 04 21 00 24"
wr=lambda g,a:ctypes.c_ubyte.from_address(ctypes.addressof(ctypes.c_char.from_address(T.L.gb_wram(g.p)))+a-0xc000).value      # bank 1, whatever bank the colour engine has in
where=lambda g:"%s%02x"%(("stage ","room ")[wr(g,0xdf01)&1],wr(g,0xdf03 if wr(g,0xdf01)&1 else 0xdf02))
def talk(g,log,bats,stop,n=200,late=0):     # A again and again; notes the places he comes to and the battery at each; until the ending (True) or a place in stop
    g.brk(END); at=0
    for z in range(n):
        if z-at==8 or z==0: new=1          # he comes back from the fight looking away: turned to the boss before he talks
        else: new=0
        for b,c in(("b",4),("",20),("b",4),("",20),("up",260),("",12+late)) if new else (("a",4),("",20)) if z<at or z-at>8 or at==0 else (("",24),):
            for q in range(c):
                if g.run(1,b): g.brk(-1); return True
                w=where(g)
                if wr(g,0xdf00)==0x25: continue
                if w!=log[-1]: log.append(w); at=z
                s=T.sram(g)
                if s[3]!=bats[-1][1][3] or s[0x403]!=bats[-1][1][0x403]: bats.append((w,s))
                if w in stop: g.brk(-1); return False
    g.brk(-1); return None
def fight(g,rom,md,lose=0):
    d=open(rom,"rb").read(); g.run(260); g.brk(d.index(bytes.fromhex("afea67c276c9"),0x9c2)+4 if md else 0x94); hold=None; seen=gone=0
    for n in range(2600):
        if wr(g,0xdf01)&3!=2: g.brk(-1); return n
        O=[(q,t) for q,t in objs(g) if t==0x40]; b=""; cam=(G(g,0xc364),G(g,0xc362)); seen+=bool(O)
        if lose: g.wr(0xc20a,1); O and (setp(g,0xc206,G(g,O[0][0]+6)),setp(g,0xc203,G(g,O[0][0]+3))); g.run(8); continue
        if O and g.rd(O[0][0]+12)<4 and not gone:
            q=O[0][0]; n>60 and g.rd(q+10)>1 and g.wr(q+10,1); bx,by=G(g,q+6),G(g,q+3); side=-1 if bx-cam[0]>80 else 1; dist=(0x38,0x20,0x50)[n//300%3]
            hold=(max(cam[0]+24,min(cam[0]+148,bx+side*dist)),max(cam[1]+0x28,min(cam[1]+0x78,by))); b=("right" if side<0 else "left")+("+b" if n%12<4 else "")
            if n>60:
                for h in range(4):
                    q=0xc300+h*256
                    if g.rd(q)&1: setp(g,q+6,bx+((n//12)%7-3)*8); setp(g,q+3,by+((n//84)%9-4)*8)
        elif n>60 and seen and not O: gone=1
        if hold and not gone: setp(g,0xc206,hold[0]); setp(g,0xc203,hold[1])
        alive(g); g.run(8,b)
    g.brk(-1); return None
def ending(g):       # tile sets in their order, a picture of each scene's middle, the last page
    SC=[]; P=[]; b0=g.bad()
    for z in range(3,N,4):
        g.run(4); s="%02x"%g.rd(0xff8b)
        if z%200==199: P.append(g.img())
        if (not SC or SC[-1]!=s) and g.img().getextrema()!=((255,255),)*3: SC.append(s)
    return " ".join(SC),P,[a-b for a,b in zip(g.bad(),b0)][:2]
def go(a):          # one way: (rom, model, battery or None, what, spoil)
    rom,md,bat,what,spoil=a; T.F.CUR=None; T.F.MODEL=md; bad=[]; bats=[("",bytes(0x800))]; out={}
    if bat is None:
        g=BT(rom,md); WP(g,1,0x10,0,300); g.wr(0xdf18,20); g.wr(0xdf17,5); T.sram(g,bytes(0x800))
        for z in range(40):
            p=G(g,0xc203); g.run(16,"up")
            if G(g,0xc203)==p: break
        log=[where(g)]; talk(g,log,bats,("stage 21",)); 
        if log[-1]!="stage 21": return what,log,["no fight"],[],{}
        if what=="defeat": k=fight(g,rom,md,1)
        else: k=fight(g,rom,md)
        if k is None: return what,log,["fight does not end"],[],{}
        g.run(400); w=where(g); log.append(w); bats.append((w,T.sram(g))); out["step"]=k
    else:
        g=T.on(rom,md,bat); T.item(g)=="CONTINUE" or bad.append("no CONTINUE but "+T.item(g)); bats=[("",bat)]; g.run(5,"start"); g.run(300); log=[where(g)]
    I=[(what[:12],g.img())]
    r=talk(g,log,bats,("stage 21",) if "defeat" in what else (),late=37 if what=="later" else 0); out.update(log=log,bats=bats[1:],state=tuple(wr(g,q) for q in(0xdf2e,0xda7c,0xdf17,0xdf18)))
    if "defeat" in what: r is False or bad.append("the fight does not come again: %s %s"%(log,r)); return what,log,bad,I+[("again",g.img())],out
    if not r: return what,log,bad+["never came to the ending"],I+[("stuck",g.img())],out
    s0=T.sram(g); out["sets"],P,w=ending(g); out["pics"]=P; any(w) and md and bad.append("bad writes %s"%w)
    if md and out["sets"]!=SETS: bad.append("tile sets "+out["sets"])
    if T.sram(g)!=s0: bad.append("battery changed in the ending")
    out["last"]=T.sram(g); return what,log,bad,I+[("ending",P[8]),("",P[25]),("last page",P[-1])],out
def forget(s):
    s=bytearray(s); k=[x for x in(0,0x400) if s[x:x+3]==b"GQ\1"]; b=max(k,key=lambda x:s[x+3]); d=s[b+0x10+0x180+0x2e]+s[b+0x10+0x7c]; s[b+0x10+0x180+0x2e]=s[b+0x10+0x7c]=0; c=s[b+4]+s[b+5]*256-d; s[b+4]=c&255; s[b+5]=c>>8&255; return bytes(s)
if __name__=="__main__":
    rom=sys.argv[1]; sp=len(sys.argv)>3; o="roms/gq1.gb"
    with ProcessPoolExecutor(3) as e:
        A=list(e.map(go,[(rom,1,None,"played",0),(o,0,None,"original",0),(rom,1,None,"defeat",0),(rom,1,None,"later",0)])); p,q,d,l=A; J=[]
        for w,s in p[4].get("bats",[]): J.append((rom,1,forget(s) if sp else s,"continued in "+w,0))
        if "last" in p[4]: J.append((rom,1,p[4]["last"],"after THE END",0))
        if d[4].get("bats") or 1:
            for w,s in d[4].get("bats",[])[:1]: J.append((rom,1,s,"defeat, continued in "+w,0))
        B=list(e.map(go,J))
    f=0; PAIR=[]
    if p[1]!=q[1]: p[2].append("other places than the original")
    if len(p[4].get("bats",[]))<2: p[2].append("%d saves on the way"%len(p[4].get("bats",[])))
    if not d[4].get("bats"): d[2].append("no save after the defeat")
    for x in A+B:
        t=x[4]; 
        if x[0][:4] in("cont","afte","late") and t.get("pics") and p[4].get("pics"):
            D=[]
            for i,(a,b) in enumerate(zip(t["pics"],p[4]["pics"])):
                a_,b_=np.array(a),np.array(b); m=min(((a_[2+d:142+d]!=b_[2:142]).any(2) for d in(0,-1,1,-2,2)),key=lambda q:q.mean())      # the page may be scrolled a line or two further
                ca,cb=[{c for _,c in y.getcolors(9999)} for y in(a,b)]
                if m.any(): D.append((i,round(float(m.mean()*100),1),"" if ca==cb else "colours")); (m.mean()>.06 or ca!=cb) and x[2].append("picture %d differs by %d%%"%(i,m.mean()*100)); PAIR.append((x[0][:9]+" %d"%i,a)); PAIR.append(("played",b))
            t["differ"]=D
            if D and D[-1][0]==len(p[4]["pics"])-1: x[2].append("another last page")
        f+=bool(x[2]); print("%-32s %s | saves in %s | 2e,7c,lives,vials %s | sets %s | pictures not alike %s of %d: %s"%(x[0]," > ".join(x[1]),[w for w,_ in t.get("bats",[])],t.get("state"),t.get("sets"),t.get("differ",0),len(t.get("pics",[])),x[2] or "ok"))
    PAIR and sheet(PAIR,sys.argv[2].replace(".png","d.png"),10); sheet(sum([x[3]+[("",Image.new("RGB",(160,144)))]*(4-len(x[3])) for x in A+B],[]),sys.argv[2],4); print("FAIL" if f else "PASS")
