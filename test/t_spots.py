# towns, rooms and world map: what lies in the ground or in a roof has the ground colour of what is around it (until build 22: holes and gravestones on white or light squares,
# stones and crater on olive squares in the sand, a chequered field round the last castle). The start of a place is moved in a copy of the rom, so that the game draws each spot itself.
# What depends on the place (C.PLACES) needs the true camera, which can only be moved by whole screens of 16 blocks: a sweep of the world map. The list is compared with the map as well.
# t_spots.py rom [out.png]
import sys; sys.dont_write_bytecode=True; sys.path[:0]=["core","test","tools"]; from warp import *; from gqmap import bk,w16,region,tileset,bgtile; from gb import sheet
AT={3:[(90,112),(93,107),(99,113)],4:[(26,99)],5:[(66,114),(74,105),(47,105)],6:[(2,100),(5,107),(9,93),(13,103)],9:[(121,21),(122,25)],0xa:[(101,42),(102,34)],0xb:[(120,68),(121,71)],0x10:[(102,88),(114,87),(117,86)],0x11:[(120,68),(121,71)],
    0:[(54,42),(66,57),(47,65),(74,73),(24,73),(47,49),(39,55)]}
BORDER={(26,46),(26,47),(27,46),(27,47)}      # the rock town between sand, mountains and grass: made as on grass, by choice
SPOT={0x198c0,0x19d40,0x1e300,0x1e200,0x1e680}; ALIKE={0x1e3c0,0x1e280}
def moved(rom,n,X=None,Y=None,k=(0,0)):
    q=bk(2,w16(0xabab+2*n)); r=bytearray(rom); h=r[q:q+16]
    if X is None: X=(h[1]&7)*256+(h[2]&7)*32+(h[2]>>6&1)*16+k[0]*256; Y=(h[1]>>3&7)*256+(h[2]>>3&7)*32+(h[2]>>7&1)*16+k[1]*256; r[q+12]+=k[0]; r[q+13]+=k[1]
    X&=2047; Y&=2047; r[q+1]=X>>8|(Y>>8)<<3|h[1]&0xc0; r[q+2]=X>>5&7|(Y>>5&7)<<3|(X>>4&1)<<6|(Y>>4&1)<<7; g=boot(bytes(r),1); warp(g,1,n,0,200); return g
def look(g,n):
    T=tileset(1,n); v=g.vram(0); at=g.vram(1); p=g.pal(0); io=g.io(); bad=[]; seen={}
    def cell(r,c):
        m=0x1800+(r*2&31)*32+(c*2&31); a=bgtile(T,v[m]); q=at[m]&7; return (a or 0)&~63,p[8*q]|p[8*q+1]<<8
    r0,c0=(io[0x42]+15)//16,(io[0x43]+15)//16; ins=lambda r,c:r0<=r<r0+8 and c0<=c<c0+9
    for r in range(r0,r0+8):
        for c in range(c0,c0+9):
            a,k=cell(r,c); nb=[(r+d,c+e) for d,e in((0,1),(0,-1),(1,0),(-1,0)) if ins(r+d,c+e)]; w=("%05x"%a,r-r0,c-c0); full=len(nb)==4
            if a in SPOT and full:      # a group of stones counts as one
                G={(r,c)}; F=set()
                for z in range(4): G|={(y+d,x+e) for y,x in G for d,e in((0,1),(0,-1),(1,0),(-1,0)) if ins(y+d,x+e) and cell(y+d,x+e)[0]==a}
                for y,x in G: F|={cell(y+d,x+e) for d,e in((0,1),(0,-1),(1,0),(-1,0)) if ins(y+d,x+e)}
                seen[a]=seen.get(a,0)+1; bad+=[] if any(j==k and b not in SPOT for b,j in F) else [w]
            if a in ALIKE: seen[a]=seen.get(a,0)+1; bad+=[w for y,x in nb if cell(y,x)[0] in ALIKE and cell(y,x)[1]!=k]
            if a==0x1e1c0 and full and sum(cell(*z)[0]==0x1e6c0 for z in nb)>=3: bad+=[w] if k not in[cell(*z)[1] for z in nb if cell(*z)[0]==0x1e6c0] else []
    return seen,bad
if __name__=="__main__":
    rom=open(sys.argv[1],"rb").read(); I=[]; B=0; S={}
    def tell(name,g,n):
        global B
        s,b=look(g,n); B+=bool(b); [S.__setitem__(a,S.get(a,0)+c) for a,c in s.items()]
        if s or b: I.append((name,g.img())); print(name,{"%05x"%a:c for a,c in s.items()},b[:3] or "ok")
    for n,L_ in AT.items():
        for y,x in L_: tell("place %x at %d,%d"%(n,y,x),moved(rom,n,x*16+80,y*16-112),n)
    for ky in range(-4,1):
        for kx in range(-1,4): tell("world %d,%d"%(kx,ky),moved(rom,0,k=(kx,ky)),0)
    # the list of the rom itself against the map: the spots that touch no sand, all of them and nothing else (the idols of 1e2c0 too)
    M=region(1,0); T=tileset(1,0); A={(y,x):(bgtile(T,int(M[2*y,2*x])) or 0)&~63 for y in range(128) for x in range(128)}; near=lambda y,x:[(y+d,x+e) for d,e in((0,1),(0,-1),(1,0),(-1,0))]; want=set()
    for z,a in A.items():
        if a in SPOT|{0x1e2c0}:
            G={z}
            for i in range(4): G|={q for p in G for q in near(*p) if A.get(q)==a}
            e=[A.get(q) for p in G for q in near(*p)]; sand=e.count(0x1e6c0)
            if not sand or z in BORDER: want.add(z)
    b8=rom[0x20000:]; head=next((i for i in range(0x3a50,0x3b20) if b8[i:i+2]==b"\x02\x02" and 0x40<=b8[i+3]<0x80 and b8[i+4:i+6]==b"\x05\x05"),None); ok=True
    for s_ in [0x30]+list(range(0x45,0x5c)):      # the map has 24 numbers: at the start, and after each road or stage (build 23 had the list for the first only)
        have=set(); i=head
        while i is not None and b8[i]!=255:       # as src/places.asm looks it up
            if s_<b8[i]: break
            if s_<=b8[i+1]:
                q=(b8[i+2]|b8[i+3]<<8)-0x4000+35
                while b8[q]!=255: have|={(b8[q],b8[q+1]+e) for e in range(b8[q+2])}; q+=4
                break
            i+=4
        if have!=want: ok=False; print("scene %02x: on grass by the map"%s_,len(want),"in the list",len(have),"missing",sorted(want-have)[:4],"too many",sorted(have-want)[:4])
    len(sys.argv)>2 and sheet(I,sys.argv[2],8); print("FAIL" if B or not ok or not SPOT<=set(S) else "PASS",B,"pictures wrong, seen",{"%05x"%a:c for a,c in S.items()})
