import sys,pickle,glob; sys.path[:0]=['tools']; from sprites import *; import colors as C, redraw; from PIL import ImageDraw
P=[[(70,70,110)]+[C.rgb(v) for v in p] for p in C.OBJ]; O={}
for f in glob.glob('out/ch?.pkl'): O.update(pickle.load(open(f,'rb')))
seen={}; FB={0x40+i:0x1c000+16*i for i in range(0x90)}
for (t,a,fi),(i,sub) in sorted(O.items()):
    try: f=anim(a)[fi]
    except Exception: continue
    T=dict(tileset(t,i,sub)); 
    if not t: T.update(FB)
    fr=frame(f); key=tuple(T.get(p[2]) for p in fr); base=tuple(sorted({(z or 0)>>5 for z in key}))
    if base in seen or None in key: continue
    xs=[p[1] for p in fr]; ys=[p[0] for p in fr]; w,h=max(xs)-min(xs)+8,max(ys)-min(ys)+8
    if w>72 or h>72: continue
    im=Image.new('RGB',(w,h),P[0][0]); px=im.load()
    for y,x,v,at in reversed(fr):
        g=gfx(T[v]); g=g[:,::-1] if at&0x20 else g; g=g[::-1] if at&0x40 else g; p=P[C.oklass(T[v])&7]
        for b in range(8):
            for c in range(8):
                if g[b][c]: px[x-min(xs)+c,y-min(ys)+b]=p[g[b][c]]
    seen[base]=('%d:%02x %05x'%(t,a,min(key)),im)
L=sorted(seen.values(),key=lambda z:z[0]); print(len(L)); W=104; H=112; S=Image.new('RGB',(W*14,((len(L)+13)//14)*H),(40,40,40)); d=ImageDraw.Draw(S)
for k,(n,im) in enumerate(L):
    x,y=k%14*W,k//14*H; z=3 if max(im.size)<=32 else 2 if max(im.size)<=48 else 1; d.text((x+1,y),n,fill=(255,255,0)); S.paste(im.resize((im.width*z,im.height*z),0),(x+2,y+12))
S.save(sys.argv[1]+'/cs.png')
