"""Tiles drawn a second time for the colour machine (video bank 1); the grey game keeps the originals.
HERO: arm and wing edge share a tile: arm greys and whites become red (colour 2), wing ones pale blue (colour 3).
PLACES: castles, caves and statues of the world map (their white is separated from the ground's), the doors of stage 2 (one shade darker)."""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import numpy as np
from gqmap import gfx
# wing pixels: function of row y, column x
W={0x92:lambda y,x:x>=4, 0x95:lambda y,x:x>=5, 0x98:lambda y,x:x>=5,
   0x9b:lambda y,x:x>=6 or y==7, 0x8b:lambda y,x:y<=5 or x>=5, 0xbe:lambda y,x:y<=6 or x>=6,
   0x4e:lambda y,x:x>=6 or (y>=6 and x>=4), 0xa2:lambda y,x:y<=3 and x>=4, 0xa5:lambda y,x:y<=2 and x>=5,
   0xa8:lambda y,x:y==0 and x>=4, 0x5e:lambda y,x:y<=2 and x>=4, 0xab:lambda y,x:y==0 and x>=3,
   0xb8:lambda y,x:x>=3, 0x48:lambda y,x:x>=5, 0x58:lambda y,x:x>=5, 0xbb:lambda y,x:y>=4 and x>=3}
HERO={0x1c000+16*(t-0x40):t for t in W}
def enc(g):
    o=bytearray()
    for r in g: o+=bytes([sum((int(v)&1)<<(7-i) for i,v in enumerate(r)),sum((int(v)>>1)<<(7-i) for i,v in enumerate(r))])
    return bytes(o)
def hero(t):
    g=gfx(0x1c000+16*(t-0x40)).copy()
    for y in range(8):
        for x in range(8):
            if g[y,x]>=2: g[y,x]=3 if W[t](y,x) else 2
    return g
def picture(rows): return np.vstack([np.hstack([np.vstack([np.hstack([gfx(a),gfx(a+16)]),np.hstack([gfx(a+32),gfx(a+48)])]) for a in r]) for r in rows])
BUILD=[[[0x1e400,0x1e440],[0x1e480,0x1e4c0]],[[0x1e500,0x1e540],[0x1e580,0x1e5c0]],[[0x1e200]],[[0x1e2c0]],[[0x1e680]]]
IDX=lambda a:0x100+(a-0x1e000)//16      # the world tiles are loaded to 9000 from 1e000 on
def building(rows):     # colours: 0 ground, 3 pale, 2 grey, 1 black. White that is not ground becomes pale, pale becomes grey
    p=picture(rows); h,w=p.shape; out=np.zeros_like(p,bool); todo=[(y,x) for y in range(h) for x in range(w) if y in(0,h-1) or x in(0,w-1)]
    while todo:
        y,x=todo.pop()
        if 0<=y<h and 0<=x<w and not out[y,x] and p[y,x]==0: out[y,x]=True; todo+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    q=p.copy(); q[(p==0)&~out]=3; q[p==3]=2; return q
PLACES={}
def _split(q,rows):
    for i,r in enumerate(rows):
        for j,a in enumerate(r):
            for k in range(4): yy,xx=i*16+(k>>1)*8,j*16+(k&1)*8; PLACES[a+16*k]=(IDX(a)+k if a<0x1f000 else 0x170+(a-0x1ff00)//16+k,q[yy:yy+8,xx:xx+8])
for r in BUILD: _split(building(r),r)
_d=[[0x1ff00,0x1ff40],[0x1ff80,0x1ffc0]]; _p=picture(_d); _split(np.array([3,1,1,2])[_p],_d)     # white->pale, pale->grey, grey->black
def table():
    L=[(t,hero(t)) for t in W]+list(PLACES.values())+[(0xc8,np.full((8,8),1)),(0xc9,np.full((8,8),2))]
    assert len({t for t,_ in L})==len(L)
    return b''.join(bytes([0x80+(t>>4),(t&15)<<4])+enc(g) for t,g in L)+b'\0'
