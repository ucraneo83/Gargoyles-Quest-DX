"""every pose of the bosses with the colours of colors.py; prints poses that use more than one palette. bossparts.py out.png"""
import sys; sys.path[:0]=["tools"]; from sprites import *; import colors as C, redraw; from PIL import ImageDraw
def tiles(base,*lists):
    T=dict(base)
    for l in lists:
        q=bk(2,w16(0xbb60+2*l))
        while R[q]:
            b,c,s,d=R[q],R[q+1],w16(q+2),w16(q+4); q+=6
            for k in range(c): T[(d-0x8000)//16+k]=bk(b,s)+16*k
    return T
FB={0x40+i:0x1c000+16*i for i in range(0x90)}
def rnd(b):
    T=dict(FB); T.update(tileset(0,0x19+b//3)); q=w16(0x1cd6+2*b)
    while R[q]:
        c=R[q]; dst=R[q+1]<<8; src=bk(c&15,R[q+2]|R[q+3]<<8); q+=4
        for i in range((c>>4 or 16)*16): T[(dst-0x8000)//16+i]=src+i*16
    return T
st=lambda n,*l:tiles({**FB,**tileset(0,n)},*l)
BOSS=[("tower fish",st(1,0x1c,0x33),(0x6f,0x70,0x71,0x72,0x73,0x74)),("bat",rnd(9),(0x50,0x51)),("bat stage 2",st(2,0x23),(0x50,0x51)),("bat road",st(15),(0x50,0x51)),("worm",st(3,0x25),(0x32,0x33)),("trunk",st(4,0x28),(0x4e,0x4f,0x4d)),("trunk 1d",st(0x1d),(0x4e,0x4f,0x4d)),
 ("king",st(4,0x0b),(0x64,0x65,0x66,0x67,0x59)),("chariot",st(0x20),(0x2b,0x2c,0x21)),("flyer 1c",st(0x1c),(0x71,0x72)),("ice 1e",st(0x1e),(0x60,0x61,0x22)),("digger",st(0x1b),(0x2f,0x30,0x42)),("breager",st(0x21),(0x68,0x69,0x6a,0x6b,0x57,0x58)),("26",st(0x19),(0x25,)),("27",st(0x1a),(0x27,)),("2f",rnd(5),(0x3f,0x40,0x31))]
if __name__=="__main__":
    P=[[(70,70,110)]+[C.rgb(v) for v in p] for p in C.OBJ]; ims=[]
    for n,T,A in BOSS:
        for a in A:
            for j,f in enumerate(anim(a)):
                fr=frame(f); 
                if any(p[2] not in T for p in fr): print(n,"%02x"%a,j,"tile missing"); continue
                K={}
                for y,x,v,at in fr: K.setdefault(C.oklass(T[v])&7,set()).add("%05x"%T[v])
                if len(K)>1: print(n,"anim %02x frame %d"%(a,j),{k:sorted(v) for k,v in K.items()})
                xs=[p[1] for p in fr]; ys=[p[0] for p in fr]; im=Image.new("RGB",(max(xs)-min(xs)+8,max(ys)-min(ys)+8),P[0][0]); px=im.load()
                for y,x,v,at in reversed(fr):
                    g=gfx(T[v]); g=g[:,::-1] if at&0x20 else g; g=g[::-1] if at&0x40 else g; p=P[C.oklass(T[v])&7]
                    for b in range(8):
                        for c in range(8):
                            if g[b][c]: px[x-min(xs)+c,y-min(ys)+b]=p[g[b][c]]
                ims.append(("%s %02x.%d %05x"%(n[:9],a,j,min(T[p[2]] for p in fr)),im))
                if "-t" in sys.argv: print(n,"%02x.%d"%(a,j)," ".join(sorted({"%05x"%T[p[2]] for p in fr})))
    W,H=170,128; S=Image.new("RGB",(W*10,((len(ims)+9)//10)*H),(40,40,40)); d=ImageDraw.Draw(S)
    for k,(n,im) in enumerate(ims):
        x,y=k%10*W,k//10*H; z=2 if max(im.size)<=56 else 1; d.text((x+1,y),n,fill=(255,255,0)); S.paste(im.resize((im.width*z,im.height*z),0),(x+2,y+12))
    S.save(sys.argv[1])
