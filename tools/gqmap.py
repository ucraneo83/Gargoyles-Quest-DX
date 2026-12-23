"""Level maps and tile sets of Gargoyle's Quest (GB), read from the ROM."""
import numpy as np
from PIL import Image
R=open('roms/gq1.gb','rb').read()
w16=lambda p:R[p]|R[p+1]<<8
def bk(b,a): return a if a<0x4000 else b*0x4000+a-0x4000
def header(town,n,sub=0):
    p=0xab2b if not town else 0xabab; 
    if sub: p=0xab71
    q=bk(2,w16(p+2*n)); return R[q:q+16]
def tileset(town,n,sub=0):
    """vram tile index (0..383) -> rom address of its 16 bytes"""
    p=0x1ca5+2*n if sub else 0x19a6+2*(n+(0x30 if town else 0)); q=w16(p); T={}
    while R[q]:
        c=R[q]; cnt=c>>4 or 16; bank=c&15; dst=R[q+1]<<8; src=bk(bank,R[q+2]|R[q+3]<<8); q+=4
        for i in range(cnt*16): T[(dst-0x8000)//16+i]=src+i*16
        # the counter runs b=c&f0 blocks of 16 bytes: cnt*16 tiles
    return T
def region(town,n,sub=0):
    h=header(town,n,sub); s=h[0]; b=5 if s in(0,8) else 4 if s<8 else 3
    A,B,C,D=[bk(b,w16(t+2*s)) for t in(0x3c80,0x3c98,0x3cb0,0x3cc8)]
    if town: ox,oy,W,H=0,0,8,8
    else:
        cam=R[(0x431 if sub else 0x3eb)+2*n:][:2]
        wx=(h[1]&7)*256+(h[2]&7)*32+(h[2]>>6&1)*16-176-(h[12]*256+cam[0]); wy=(h[1]>>3&7)*256+(h[2]>>3&7)*32+(h[2]>>7&1)*16+32-(h[13]*256+cam[1])
        ox,oy=((wx+128)>>8)&7,((wy+128)>>8)&7; W,H=h[10]+1,h[11]+1
        W,H=min(W,8),min(H,8)
    M=np.zeros((H*32,W*32),int)
    for sy in range(H):
        for sx in range(W):
            a=R[A+(((oy+sy)&7)*8+((ox+sx)&7))]; q=bk(b,w16(B+a*2))
            for y in range(8):
                for x in range(8):
                    m=R[q+y*8+x]
                    for k in range(4):
                        v=R[C+m*4+k]; X=sx*32+x*4+(k&1)*2; Y=sy*32+y*4+(k>>1)*2
                        M[Y:Y+2,X:X+2]=[[v,v+1&255],[v+2&255,v+3&255]]
    return M
def bgtile(T,v): return T.get(v if v>=128 else 256+v)
def gfx(a):
    if a is None: return np.zeros((8,8),int)
    d=R[a:a+16]; return np.array([[(d[2*y]>>(7-x)&1)|(d[2*y+1]>>(7-x)&1)<<1 for x in range(8)] for y in range(8)])
BGP=0x6c
def draw(M,T,pal=None):
    """pal(tileaddr,v)->4 rgb by shade; default grey"""
    c={}; h,w=M.shape; o=np.zeros((h*8,w*8,3),np.uint8); G=[(255,255,255),(170,170,170),(85,85,85),(0,0,0)]
    for v in np.unique(M):
        a=bgtile(T,int(v)); p=pal(a,int(v)) if pal else G
        lut=np.array([p[BGP>>(2*i)&3] for i in range(4)],np.uint8); c[int(v)]=lut[gfx(a)]
    for y in range(h):
        for x in range(w): o[y*8:y*8+8,x*8:x*8+8]=c[int(M[y,x])]
    return Image.fromarray(o)
ACTION=[(0,i,0) for i in range(0x23) if i not in(0x1f,0x21)]+[(0,i,1) for i in range(5)]
TOWNS=[(1,i,0) for i in range(0x2c)]
