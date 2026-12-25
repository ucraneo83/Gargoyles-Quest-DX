# the autosave after bosses: every boss is entered from a real place by the game's own way in (0:31a6, which notes where he stood), beaten by Firebrand's shots, and left as the game leaves it.
# There must be a save; a second machine switched on with it goes on by CONTINUE, and both have to come to the same: place, spot, deeds, items, and the reward once, not twice and not lost.
# t_save3.py rom out.png [spoil]: with spoil one vial is added in the battery (sum put right), and the test has to fail
import sys; sys.path[:0]=["core","test","tools"]; from t_death import *; import boss, t_save as T, t_death as D
from warp import boot as BT, warp as WP
def enter(p,flag,deed):       # instead of warp(): from place p, as the talk that leads to a fight does
    def f(g,town,n,sub=0,fr=150):
        WP(g,1,p,0,200); g.wr(0xdf18,20); g.wr(0xdf17,5); g.wr(0xdf02,n); g.wr(0xdf06,sub); g.wr(0xdf2d,flag); g.wr(0xda00+flag,deed) if flag else None
        T.sram(g,bytes(0x800)); g.wr(0xc3c5,1); g.wr(0x3000,1); L.gb_setpc(g.p,0x31a6)
        if fr: g.run(fr)
    return f
def settle(g):      # reads what there is to read (the reward), closes the menu, waits
    for z in range(150):
        if z>12 and not g.rd(0xdf32): break
        g.run(16,"a" if z%2==0 and g.rd(0xdf32) else "")
    for z in range(16): g.run(16,"b" if z%4==0 else "")
    g.run(90)
def one(a):
    rom,job,p,flag,deed,spoil=a; bad=[]; ids=BOSS[job]; boss.warp=D.warp=enter(p,flag,deed); F=D.foes; T.F.CUR=None; T.F.MODEL=1
    g=room(rom,job,1); g.wr(0xdf2d,flag); d=open(rom,"rb").read(); g.brk(d.index(bytes.fromhex("afea67c276c9"),0x9c2)+4); s=T.sram(g); any(s) and bad.append("written on entering the fight")
    mode=g.rd(0xdf02); n=gone=0; hold=None; seen=0; big=any(t in ids for t in(0x40,0x45,0x49))
    while n<2600 and T.sram(g)==s:
        O=[(q,t) for q,t in objs(g) if t in ids]; b=""; cam=(G(g,0xc364),G(g,0xc362)); left=g.rd(0xdf01)&3!=2; seen+=bool(O); dying=O and g.rd(O[0][0]+12)>=4 and big
        if O and not dying and not gone and not left:
            q,t=O[0]
            if n>60 and g.rd(q+10)>1: g.wr(q+10,1)
            bx,by=G(g,q+6),G(g,q+3); side=-1 if bx-cam[0]>80 else 1; dist=(0x38,0x20,0x50)[n//300%3]
            hold=(max(cam[0]+24,min(cam[0]+148,bx+side*dist)),max(cam[1]+0x28,min(cam[1]+0x78,by))); b=("right" if side<0 else "left")+("+b" if n%12<4 else "")
            if n>60:
                for h in range(4):
                    q=0xc300+h*256
                    if g.rd(q)&1: setp(g,q+6,bx+((n//12)%7-3)*8); setp(g,q+3,by+((n//84)%9-4)*8)
        elif n>60 and seen and not gone and not dying: gone=n
        if hold and not left and not gone: setp(g,0xc206,hold[0]); setp(g,0xc203,hold[1])
        if gone and mode<0x19 and job!="king" and n==gone+100: L.gb_setpc(g.p,0x2a50)          # a stage goes on: he comes to its end, left by the game's own way out
        if not left: alive(g)
        g.run(8,b); n+=1
    s2=T.sram(g); g.brk(-1)
    if not gone or s2==s: return job,p,["killed at %d, %s"%(gone,"no save" if s2==s else "saved")],[],""
    w=[k for k in(0,1) if s2[k*0x400:k*0x400+3]==b"GQ\1"]; b=max(w,key=lambda k:s2[k*0x400+3])*0x400
    if spoil: s2=bytearray(s2); s2[b+0x1a8]+=1; c=s2[b+4]+s2[b+5]*256+1; s2[b+4]=c&255; s2[b+5]=c>>8; s2=bytes(s2)
    rew=s2[b+0x10+0x180+0x32]; g.run(300); A0=g.img(); h=T.on(rom,1,s2); T.item(h)=="CONTINUE" or bad.append("no CONTINUE"); h.run(5,"start"); h.run(420); st0=T.place(g),T.place(h)
    settle(g); settle(h); k,l=T.kept(g),T.kept(h)
    if T.place(g)!=T.place(h): bad.append("state %s / %s"%(T.place(g),T.place(h)))
    X=[[G(x,q) for q in(0xc206,0xc203,0xc364,0xc362)] for x in(g,h)]
    if X[0]!=X[1]: bad.append("stands at %s / %s"%tuple(X))
    N=[i for i in range(512) if k[i]!=l[i] and i-0x180 not in(0,1,9,5,0xa,0xb,0xc,0xd,0x33,0x34)]
    if N: bad.append("other bytes %s"%[hex(i) for i in N[:6]])
    if flag and mode>=0x19 and (k[flag]&1)!=(deed>>7): bad.append("deed %02x"%k[flag])
    if any(g.bad()[:2]+h.bad()[:2]): bad.append("bad writes")
    return job,p,bad,[("%s %02x won"%(job[:5],p),A0),("played on",g.img()),("continued",h.img())],"beaten at step %d, back in %02x, message %02x, vials 20 -> %d played, %d continued, deed %02x, story %02x"%(gone,h.rd(0xdf03),rew,g.rd(0xdf18),h.rd(0xdf18),l[flag] if flag else 0,l[0x180+0x2e])
# (boss, place, number of the deed, deed before: bit 7 = the talk was held)
JOBS=[("1b",5,0x3a,0x80),("1c",5,0x3b,0),("1d",0xd,0x3f,0),("1e",0xd,0x40,0x80),("20",0x10,0x7c,0),("21",0x10,0x7c,0x80),("21",0x1b,1,0),("1a",0,0x14,0x80),("1c.0",0,0,0),("1a.1",0x15,0,0),("1e.2",0,0,0),("1c.2",0x25,0,0),("1:49:1c,33",0,0,0),("3:32+33+33+33:25",0x15,0,0),("king",0,0,0)]
if __name__=="__main__":
    sp=len(sys.argv)>3; J=JOBS[8:9]+JOBS[:1] if sp else JOBS
    with ProcessPoolExecutor(3) as e: Q=list(e.map(one,[(sys.argv[1],*j,sp) for j in J]))
    for q in Q: print("%-17s from %02x: %s %s"%(q[0],q[1],q[4],q[2] or "ok"))
    sheet(sum([q[3] for q in Q],[]),sys.argv[2],9); print("FAIL" if any(q[2] for q in Q) else "PASS")
