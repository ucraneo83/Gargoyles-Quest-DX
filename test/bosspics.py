# four boss fights (king, last boss, trunk boss, flying boss) for the gallery: bosspics.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; from foes import *; from route import openmap,path,G,setp
ROM=sys.argv[1]; ims=[]
g=boot(ROM,1); warp(g,0,4,1,0)
for i in range(280): g.run(1); g.rd(0xc20a) and alive(g)
x,y=G(g,0xc206),G(g,0xc203); O=openmap(4,1); cell=lambda x,y:((y-16)//8,(x-8)//8); r=[]; p0=cell(x,y)
for w in ((0x568,0x2c0),(0x5a4,0x2c4),(0x630,0x2a0)): q,_=path(O,p0,cell(*w)); r+=q; p0=cell(*w)
s=lambda d:max(-1,min(1,d)); k=0; n=0; done=0
while n<2400:
    if k<len(r):
        ty,tx=r[k][0]*8+20,r[k][1]*8+12
        if abs(tx-x)<2 and abs(ty-y)<2: k+=1; continue
    else: tx,ty=(0x668,0x298) if n<1500 else (0x638,0x290)
    if x==0x5c0 and not done: done=1; put(g,[0x10,0x18,0,0,0,0,0,6,0,0],6,0x0b,x,y)      # the marker he passes on foot
    cx,cy=G(g,0xc364),G(g,0xc362); wx=max(0,min(x-0x40,O.shape[1]*8-160)); wy=max(0,min(y-0x40,O.shape[0]*8-128)); setp(g,0xc364,cx+s(wx-cx)); setp(g,0xc362,cy+s(wy-cy))
    x+=s(tx-x); y+=s(ty-y); setp(g,0xc206,x); setp(g,0xc203,y); alive(g); g.run(1,"right+b" if n%24<3 and k>=len(r) else ""); n+=1
    if k>=len(r) and n%40==0: ims.append(("king %d"%n,g.img()))
    if g.rd(0xdf01)!=2: print("left",n); break
ims=ims[4:16:2]
g=start(ROM,"21")
for z in range(4): g.run(70,""); alive(g); ims.append(("last boss",g.img()))
g=start(ROM,"1d")
for z in range(40):
    g.run(4); alive(g)
    if any(g.rd(0xc200+h*256+9)==0x4a and g.rd(0xc200+h*256)&1 and g.rd(0xc20e+h*256)==0x4f and g.rd(0xc210+h*256)==1 for h in range(5,24)): ims.append(("1d",g.img())); break
g=start(ROM,"1c"); g.run(60); ims.append(("1c",g.img())); g.run(60); alive(g); ims.append(("1c",g.img())); g=start(ROM,"1c.0"); g.run(60); ims.append(("1c.0",g.img()))
P={}
for n,i in ims: P.setdefault(n.split()[0],i)
out=Image.new("RGB",(640,144))
for q,n in enumerate(("king","last","1d","1c")): out.paste(P[n],(q*160,0))
out.save(sys.argv[2])
