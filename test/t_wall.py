# worn spots in a far wall belong to the wall: no block that can be passed through everywhere and stands alone in the far wall wears the colours of solid rock
# (until build 22 those of stages 2 and 4 were orange blocks), and nothing else that can be passed through looks solid, but for the pieces that are meant to stand out. t_wall.py rom
import sys; sys.path[:0]=["core","test","tools"]; from t_slopes import *; import colors as K
OPEN={0x19540,0x1a000,0x1e800,0x1eb40,0x1eec0,0x1f000,0x1f3c0,0x1f800,0x1fe80,0x1fec0,0x1ff00,0x1ff40,0x1ff80,0x1ffc0}      # torches, snow, two empty tiles, windows, gates, cell windows, ground edge, the big gate and its wall, demon doors
rom=open(sys.argv[1],"rb").read(); kl=lambda a:rom[0x20000+0x1800+((a-0x18000)>>4)]&7; hard=Counter(); tot=Counter(); alone=Counter()
for t,n,sub in ACTION:
    if sub: continue
    M=region(0,n); T=tileset(0,n); P=props(n); H,W=P.shape
    B=[[bgtile(T,int(M[2*y,2*x])) for x in range(W)] for y in range(H)]; far=lambda y,x:0<=y<H and 0<=x<W and B[y][x] and kl(B[y][x])==K.FAR
    for y in range(H):
        for x in range(W):
            a=B[y][x]
            if a: a&=~63; tot[a]+=1; hard[a]+=P[y,x]!=0; alone[a]+=sum(bool(far(y+d,x+e)) for d,e in((0,1),(0,-1),(1,0),(-1,0)))>=3
spots=[a for a in tot if not hard[a] and alone[a]>=.7*tot[a] and tot[a]>=8]; bad=[a for a in spots if kl(a)==K.ROCK]; solid=[a for a in tot if not hard[a] and kl(a) in(K.ROCK,K.STONE) and a not in OPEN and a not in bad]
print("blocks",len(tot),"alone in a far wall:",{"%05x"%a:(kl(a),tot[a]) for a in spots}); print("in the colours of rock:",["%05x"%a for a in bad]); print("passable, but in the colours of rock or stone:",["%05x"%a for a in solid]); print("FAIL" if bad or solid or not spots else "PASS")
