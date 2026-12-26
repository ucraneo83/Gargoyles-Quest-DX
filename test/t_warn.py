# START and PASSWORD with an autosave there ask first whether it may go: NO at the beginning, B and NO lead back to the menu as it was, YES to the same new game as without a save; without a save,
# and for CONTINUE, nothing is asked. The save is whole until the new game's first change of place. Colour and grey. t_warn.py rom [out.png]
import sys; sys.path[:0]=["core","test","tools"]; from t_save import *; import t_save as T
ROW=[0x1980,0x19a0,0x19c0,0x19e0]
def job(a):
    rom,md=a; bad=[]; I=[]; T.F.MODEL=md
    def new(s): T.F.CUR=None; return on(rom,md,s)
    g=new(bytes(0x800)); go(g,"start",5); go(g,"",400); fresh=g.img().tobytes(); g.wr(0xdf18,17); g.wr(0xdf17,4); g.wr(0xdf01,1); g.wr(0xdf03,1); g.wr(0xdf07,0); L.gb_setpc(g.p,0x570); go(g,"",300); s=sram(g)
    g=new(s); cells=lambda:[g.vram(b)[r:r+20] for b in range(1+md) for r in ROW]; st=lambda:(g.rd(0xc7c0),g.rd(0xc001),g.rd(0xc000)); key=lambda k,n=20:(go(g,k,4),go(g,"",n))
    chk=lambda t,c:c or bad.append("%s: %s"%(t,st()))
    menu=cells(); chk("menu",st()[0]==3); key("up"); chk("to START",st()==(0,0x10,0x70)); key("start"); ask=cells(); chk("asks, NO chosen",st()==(4,0x28,0x88) and ask!=menu and g.rd(0xdf00)==0x24); I.append(("asks",g.img()))
    if md and not all(a_==5 for a_,t in zip(b"".join(ask[4:]),b"".join(ask[:4])) if t!=0x0f): bad.append("colours of the question")
    for k,w in(("right",5),("left",4),("select",5),("up",4),("down",5)): key(k); chk(k,st()[0]==w)
    key("b"); chk("B goes back",st()[0]==0 and cells()==menu)
    key("start"); key("start"); chk("NO goes back",st()[0]==0 and cells()==menu); key("start"); key("a"); chk("NO with A",st()[0]==0 and cells()==menu)
    key("start"); go(g,"",1500); chk("no demo while it asks",st()[0]==4 and g.rd(0xdf00)==0x24); I.append(("still asks",g.img()))
    if sram(g)!=s: bad.append("save touched")
    key("right"); go(g,"start",5); go(g,"",400); I.append(("yes",g.img()))
    if g.img().tobytes()!=fresh: bad.append("YES is not the new game")
    if sram(g)!=s: bad.append("save gone too early")
    if any(g.bad()[:2]): bad.append("bad writes %s"%g.bad())
    g=new(s); key("start",300); g.rd(0xdf00)==0x24 and g.rd(0xc7c0)>3 and bad.append("CONTINUE asks")
    g=new(bytes(0x800)); key("right"); go(g,"start",5); go(g,"",200); page=g.img().tobytes(); page==fresh and bad.append("no password page")
    g=new(s); key("up"); key("right"); chk("to PASSWORD",st()[0]==1); key("start"); chk("PASSWORD asks, NO chosen",st()==(6,0x28,0x88) and cells()==ask); key("right"); chk("its YES",st()==(7,0x60,0x88)); key("b"); chk("back to PASSWORD",st()[0]==1 and cells()==menu)
    key("start"); key("start"); chk("its NO",st()[0]==1 and cells()==menu); key("start"); key("left"); go(g,"start",5); go(g,"",200); g.rd(0xc7c0)==1 and g.img().tobytes()==page or bad.append("YES is not the password page"); I.append(("password",g.img()))
    if sram(g)!=s: bad.append("save touched by PASSWORD")
    return md,bad,I
if __name__=="__main__":
    with ProcessPoolExecutor(2) as e: Q=list(e.map(job,[(sys.argv[1],1),(sys.argv[1],0)]))
    for m,b,_ in Q: print("colour" if m else "grey",b or "ok")
    if len(sys.argv)>2: sheet(sum([q[2] for q in Q],[]),sys.argv[2],4,2)
    print("FAIL" if any(b for _,b,_ in Q) else "PASS")
