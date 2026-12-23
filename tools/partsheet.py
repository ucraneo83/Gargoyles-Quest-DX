import sys; sys.path[:0]=['tools']; from sprites import *; from PIL import ImageDraw
SP=sys.argv[1]; T={0x40+i:0x1c000+16*i for i in range(0x90)}
G=[(130,130,200),(0,0,0),(170,170,170),(255,255,255)]; ims=[]; used={}
for a in range(0,0x0c):
    for f in dict.fromkeys(anim(a)):
        fr=frame(f); xs=[p[1] for p in fr]; ys=[p[0] for p in fr]; w,h=max(xs)-min(xs)+8,max(ys)-min(ys)+8
        if w>64 or h>64: continue
        im=Image.new('RGB',(w*5,h*5),G[0]); d=ImageDraw.Draw(im)
        for y,x,v,at in reversed(fr):
            g=gfx(T.get(v)); g=g[:,::-1] if at&0x20 else g; g=g[::-1] if at&0x40 else g
            X,Y=(x-min(xs))*5,(y-min(ys))*5
            for b in range(8):
                for c in range(8):
                    if g[b][c]: d.rectangle([X+c*5,Y+b*5,X+c*5+4,Y+b*5+4],fill=G[g[b][c]])
            used.setdefault(v,0); used[v]+=1
            d.rectangle([X,Y,X+39,Y+39],outline=(255,0,0)); d.text((X+2,Y+1),'%02x'%v,fill=(255,255,0),stroke_width=1,stroke_fill=(0,0,0))
        ims.append(('%02x f%d'%(a,f),im))
W=max(i.width for _,i in ims)+6; H=max(i.height for _,i in ims)+14; S=Image.new('RGB',(W*8,H*((len(ims)+7)//8)),(60,60,60)); d=ImageDraw.Draw(S)
for k,(n,i) in enumerate(ims): S.paste(i,(k%8*W+2,k//8*H+12)); d.text((k%8*W+2,k//8*H),n,fill=(255,255,255))
S.save(SP+'/fb.png'); print(S.size,len(ims))
# tiles 1c000-1c8ff with numbers
S=Image.new('RGB',(16*44,9*54),(60,60,60)); d=ImageDraw.Draw(S); g2=np.array([(255,255,255),(0,0,0),(85,85,85),(170,170,170)],np.uint8)
for i in range(0x90): S.paste(Image.fromarray(g2[gfx(0x1c000+16*i)]).resize((40,40),0),(i%16*44+2,i//16*54+12)); d.text((i%16*44+2,i//16*54),'%02x'%(0x40+i),fill=(255,255,0))
S.save(SP+'/hud.png')
