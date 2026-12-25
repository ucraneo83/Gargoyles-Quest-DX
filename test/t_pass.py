# correct passwords: made as the game's own routine does (2:46e3) for every part of the story, typed on the entry screen like a player, and what comes after them:
# accepted, the same place, items and numbers as in the original, no wrong cell, nothing hidden. t_pass.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; from t_ink import *
R0=open("roms/gq1.gb","rb").read(); T=0x8000+0x4932-0x4000; LET="ABCDEFGHIJKLMNOPQRSTUVWXYZ456789"
def make(a):        # state (df14 part, df17, df18 vials, df19, df1a deeds, df1b level), salt 0-7 -> eight letters, as 2:46e3 does
    (d14,d17,d18,d19,d1a,d1b),salt=a; v=0; n=0
    for x,b in((d1a,8),(d18,7),(d1b,3),(0,3),(d17,4),(d19,1),(d14,3),(0,3)): v|=(x&(1<<b)-1)<<n; n+=b
    q=[v>>8*k&255 for k in range(4)]; t=sum(q); q=[t&255]+q; q[4]|=t>>8<<5; X=0x8000+0x494a-0x4000+salt
    q=[c^R0[X+k] for k,c in enumerate(q)]; q[3]=q[3]&0xe3|salt<<2; w=sum(c<<8*k for k,c in enumerate(q)); return "".join(LET[(w>>5*k&31)-1] for k in range(7,-1,-1))      # A is 1
def enter(a):
    rom,md,pw=a; F.CUR=None; F.MODEL=md; g=GB(rom,md); I=[]
    def go(b,c): F.raw(g,c,b)
    go("",700); go("start",5); go("",200); go("down",5); go("",20); go("start",5); go("",170); x=y=0
    for ch in pw:
        v=LET.index(ch); c,r=v%7,v//7
        while y!=r: go("down" if y<r else "up",5); go("",10); y+=1 if y<r else -1
        while x!=c: go("right" if x<c else "left",5); go("",10); x+=1 if x<c else -1
        go("a",5); go("",12)
    I.append(("typed",g.img())); go("",60); I.append(("+60",g.img()))
    st0=g.rd(0xff8b) if md else 0
    if not page(g)[1]&1 or g.rd(0xdf03)==0 and 0: pass
    go("",60); go("",120); I.append(("revived",g.img()))
    if md and st0==0x25 or not md: 
        pass
    go("start",5); go("",140); I.append(("start",g.img())); go("",150); I.append(("in",g.img())); w=page(g)
    state=[w[i] for i in(1,3,0xe,0x13,0x14,0x15,0x16,0x17,0x18,0x19,0x1a,0x1b)]; hid=cell=0
    def look(t):
        nonlocal hid,cell
        I.append((t,g.img()))
        if md:
            hid+=len(check(g)); v0,v1=g.vram(0),g.vram(1); io=g.io(); tb=ctypes.string_at(L.gb_wram(g.p),0x8000)[0x2100:0x2200]
            for yy in range(18):
                for xx in range(20):
                    if io[0x40]&0x20 and yy*8>=io[0x4a] and xx*8>=io[0x4b]-7: m=(0x1c00 if io[0x40]&0x40 else 0x1800)+((yy*8-io[0x4a])>>3)*32+((xx*8-io[0x4b]+7)>>3); ex=tb[v0[m]] if v0[m]>=128 else 0
                    else: m=(0x1c00 if io[0x40]&8 else 0x1800)+(((yy*8+io[0x42])&255)>>3)*32+(((xx*8+io[0x43])&255)>>3); ex=tb[v0[m]]
                    cell+=v1[m]!=ex
    for z in range(7): go("a",4); go("",70)
    for z in range(2): go("b",4); go("",40)
    look("place"); go("a",4); go("",50); look("menu"); go("down",4); go("",12); go("down",4); go("",12); go("a",4); go("",110); look("items"); go("a",4); go("",80); look("items 2")
    return pw,state,hid,cell,g.bad(),I
def page(g): return ctypes.string_at(L.gb_wram(g.p),0x8000)[0x1f00:0x1f40]
if __name__=="__main__":
    print("table",[R0[T+4*k:T+4*k+4].hex() for k in range(1,5)]); S=[]
    for k in range(1,5):
        m=R0[T+4*k+3]      # deeds that must be done by then
        for d17,v,d19,d1b in((k,8*k,1,1),(3,50+k,0,3)): S.append((k,d17,v,d19,m|(1 if k==1 else 0),d1b))
    with ProcessPoolExecutor(8) as e:
        P=[make((s,k)) for k,s in enumerate(S)]; print("passwords",[(s,p) for s,p in zip(S,P)]); P=[p for p in P if p]
        Q=list(e.map(enter,[(r,m,p) for p in P for r,m in((sys.argv[1],1),("roms/gq1.gb",0))]))
    bad=0; I=[]
    for i in range(0,len(Q),2):
        a,b=Q[i],Q[i+1]; ok=a[1]==b[1] and a[1][0]&1 and a[1][1] and a[1][4]==S[i//2][0] and a[1][8]==S[i//2][2] and not a[2] and not a[3] and not any(a[4][:2]); bad+=not ok
        print(a[0],"state",["%02x"%x for x in a[1]],"accepted, place %02x"%a[1][1] if a[1][0]&1 else "REFUSED","as the original" if a[1]==b[1] else "ORIGINAL %s"%["%02x"%x for x in b[1]],"hidden",a[2],"cells",a[3],"bad writes",a[4]); I+=a[5]+b[5]
    n=len(Q[0][5]); sheet(I[:n*12],sys.argv[2],n); print("FAIL" if bad or len(P)<8 else "PASS")
