# the autosave: the title with and without a save, leaving stages and towns, CONTINUE after switching off, defeat, a save cut off, a spoilt one, an empty battery; grey and colour.
# t_save.py rom out.png
import sys,ctypes; sys.path[:0]=["core","test","tools"]; from t_ink import *
from warp import boot as BT
def ram(g): return ctypes.string_at(L.gb_wram(g.p),0x2000)
def t_state(g): return ctypes.addressof(ctypes.c_char.from_address(L.gb_vram(g.p,0)))      # in the core vram (2x2000), wram (8x1000), hram (100), oam (a0), sram follow each other
SR=0x4000+0x8000+0x100+0xa0
def sram(g,new=None):
    if new is not None: ctypes.memmove(t_state(g)+SR,bytes(new),len(new))
    return ctypes.string_at(t_state(g)+SR,0x800)
def on(rom,md,bat=None):    # switched on, up to the title menu
    g=GB(rom,md); bat is not None and sram(g,bat); F.CUR=None; F.MODEL=md; go(g,"",700); go(g,"start",5); go(g,"",200); return g
def go(g,b,c):
    if c: g.run(c,b)
def place(g): r=ram(g); return tuple(r[0x1f00+i]&(127 if i==1 else 255) for i in(1,2,3,4,7,8,0xe,0x13,0x14,0x15,0x16,0x17,0x18,0x19,0x1a,0x1b,0x32,0x38))
def kept(g): r=ram(g); return r[0x1a00:0x1b00]+r[0x1d00:0x1d80]+r[0x1f00:0x1f80]
def tune(g):              # what the four voices play: frequency registers, 400 pictures
    o=set()
    for z in range(400): g.run(1); i=g.io(); o|={(k,i[k]|(i[k+1]&7)<<8) for k in(0x13,0x18,0x1d)}
    return o
def rows(g): v=g.vram(0); return [bytes(v[0x19c6:0x19ce]),bytes(v[0x1982:0x1987]),bytes(v[0x198b:0x1993])]
CONT=bytes.fromhex("8d8898919698af97")
def item(g): return {(0x80,0x30):"CONTINUE",(0x70,0x10):"START",(0x70,0x58):"PASSWORD"}.get((g.rd(0xc000),g.rd(0xc001)),"nowhere")
def job(a):
    rom,md=a; bad=[]; I=[]; n=0
    def ok(c,t):
        nonlocal n; n+=1
        if not c: bad.append(t)
    E=bytes(0x800); FF=b"\xff"*0x800
    for nm,b in(("empty",E),("ff",FF)):         # no save: the menu of the original
        g=on(rom,md,b); ok(rows(g)[0]!=CONT,nm+": CONTINUE without a save"); ok(item(g)=="START",nm+": cursor "+item(g)); ok(rows(g)[1:]==[bytes.fromhex("9091929391"),bytes.fromhex("9492909087889389")],nm+": START and PASSWORD in one row")
        for b in("right","left","down","up","select","left"): w=item(g); go(g,b,5); go(g,"",12); ok({w,item(g)}=={"START","PASSWORD"},nm+": "+b+" to "+item(g))
    I.append(("no save",g.img())); ok(sram(g)==FF,"battery touched on the title")
    go(g,"start",5); go(g,"",900); ok(sram(g)==FF,"battery touched at the start of a new game"); 
    # places: (from, to), the change of place made by the game's own routine with everything that is kept set to known values
    import random; r=random.Random(5); last=None
    for k,(t,m,df7) in enumerate(((1,1,0),(1,0,0),(1,0x15,0),(1,0x25,0),(1,3,0),(1,9,0),(1,0x11,0))):
        g=on(rom,md,last or E) if k==0 else g
        if k==0: go(g,"start",5) if item(g)=="START" else None; go(g,"",400)
        for q in range(0x40,0x80): g.wr(0xda00+q,r.randrange(256)&0x7e)
        g.wr(0xdf18,10+k); g.wr(0xdf17,3+k); g.wr(0xdf1a,0x29); g.wr(0xdf15,3); g.wr(0xdf01,1); g.wr(0xdf03,m); g.wr(0xdf07,df7); g.wr(0xdf32,0); before=sram(g)
        g.brk(0x01e1); L.gb_setpc(g.p,0x570)
        for z in range(200):
            if g.run(1): break
        want=bytearray(kept(g)); g.brk(-1); s=sram(g); c=[s[x*0x400:x*0x400+0x210] for x in(0,1)]; new=[x for x in(0,1) if s[x*0x400:x*0x400+0x400]!=before[x*0x400:x*0x400+0x400]]
        ok(len(new)==1,"place %02x: %d copies written"%(m,len(new)))
        if len(new)!=1: continue
        ok(c[new[0]][:3]==b"GQ\1","place %02x: head"%m); go(g,"",260); A=(place(g),g.img(),g.rd(0xc206),g.rd(0xc203),g.rd(0xc364),g.rd(0xc362)); last=s
        # off and on again
        h=on(rom,md,s); ok(rows(h)[0]==CONT,"no CONTINUE"); ok(item(h)=="CONTINUE","cursor on "+item(h))
        if k==0:
            I.append(("save",h.img())); order=[]
            for b in("up","right","left","down","left","right","down","right","up","up","select","select","select"): go(h,b,5); go(h,"",12); order.append(item(h)[0])
            ok("".join(order)=="SPSCSPCPCSPCS","order "+"".join(order)); go(h,"down",5); go(h,"",12); ok(item(h)=="CONTINUE","back down")
        h.brk(0x01e1); go(h,"start",5) ; hit=False
        for z in range(300):
            if h.run(1): hit=True; break
        ok(hit,"never came to 01e1"); got=bytearray(kept(h)); h.brk(-1)
        D=[i for i in range(512) if got[i]!=want[i] and i-0x180 not in(0,1,9,5,0xa,0xb,0xc,0xd,0x33,0x34)]      # tile set, fresh music, dice, sound
        ok(not D,"place %02x: other bytes %s"%(m,[hex(i) for i in D[:6]])); go(h,"",260); B=(place(h),h.img(),h.rd(0xc206),h.rd(0xc203),h.rd(0xc364),h.rd(0xc362))
        if k<4: x,y=tune(g),tune(h); ok(len(y)>5 and len(x&y)>=.5*len(x|y),"place %02x: other music, %d and %d notes, %d alike"%(m,len(x),len(y),len(x&y)))
        ok(A[0]==B[0],"place %02x: state %s %s"%(m,A[0],B[0])); ok(A[2:]==B[2:],"place %02x: he stands elsewhere"%m)
        if k<4: I+=[("left %02x"%m,A[1]),("continued",B[1])]
        ok(not any(h.bad()),"bad writes %s"%h.bad()); ok(h.rd(0xdf01)==1 or h.rd(0xdf01)==0x81,"place kind")
    # into a stage, and after a defeat: nothing is written
    s0=sram(g); g.wr(0xdf02,0); g.wr(0xdf01,2); L.gb_setpc(g.p,0x570); go(g,"",300); ok(sram(g)==s0,"written on entering a stage")
    g.wr(0xdf17,0); g.wr(0xdf04,0x81); L.gb_setpc(g.p,0x2558); go(g,"",1500); ok(sram(g)==s0,"written after a defeat"); ok(g.rd(0xdf17)==1,"no defeat happened")
    I.append(("defeat",g.img()))
    # a save cut off at any place: the one before is used
    a0=s0[3]; b0=s0[0x403]; nw=0 if (a0-b0)&255<128 else 1; cut=bytearray(s0); cut[nw*0x400]=0
    h=on(rom,md,cut); ok(item(h)=="CONTINUE","cut off: no CONTINUE"); go(h,"start",5); go(h,"",400); ok(h.rd(0xdf18)==15,"cut off: vials %d"%h.rd(0xdf18))
    cut[(1-nw)*0x400+0x100]^=4; h=on(rom,md,cut); ok(item(h)=="START" and rows(h)[0]!=CONT,"spoilt: CONTINUE offered")
    h=on(rom,md,s0); go(h,"",5400); go(h,"start",5); go(h,"",200); ok(rows(h)[0]==CONT,"CONTINUE gone after the story"); 
    # PASSWORD with a save asks first (test/t_warn.py): YES; the entry screen, and back by START leads to the title again
    h=on(rom,md,s0); go(h,"right",5); go(h,"",12); ok(item(h)=="PASSWORD","right from CONTINUE: "+item(h)); go(h,"start",5); ok(h.rd(0xdf00)==0x24 and h.rd(0xc7c0)==6,"PASSWORD does not ask"); go(h,"",20); go(h,"right",5); go(h,"",12); go(h,"start",5); go(h,"",200); ok(h.rd(0xdf00)==0x25,"no entry screen"); I.append(("password",h.img()))
    # a new game with a save, after YES
    h=on(rom,md,s0); go(h,"down",5); go(h,"",12); go(h,"start",5); ok(h.rd(0xdf00)==0x24 and h.rd(0xc7c0)==4,"START does not ask"); go(h,"",20); go(h,"right",5); go(h,"",12); go(h,"start",5); go(h,"",400); ok(h.rd(0xdf18)==0 and h.rd(0xdf03)==7,"new game")
    ok(sram(h)==s0,"a new game wrote at once")
    return "colour" if md else "grey",n,bad,I
if __name__=="__main__":
    with ProcessPoolExecutor(2) as e: Q=list(e.map(job,[(sys.argv[1],1),(sys.argv[1],0)]))
    for w,n,b,I in Q: print(w,n,"checks",b or "ok")
    sheet(Q[0][3]+Q[1][3],sys.argv[2],len(Q[0][3])//2+1); print("FAIL" if any(q[2] for q in Q) else "PASS")
