# all streamed chunks that go to the hero's shot area (tiles 78-7f) and other sprite areas
import sys; sys.path[:0]=['tools']; from gqmap import *; import colors as C; from PIL import ImageDraw
ims=[]; 
for i in range(0x38):
    q=bk(2,w16(0xbb60+2*i))
    while R[q]:
        b,c,s,d=R[q],R[q+1],w16(q+2),w16(q+4); q+=6; a=bk(b,s); t=(d-0x8000)//16
        if 0x70<=t<0x80 and c<16: ims.append((i,t,c,a))
for i,t,c,a in ims: print('list %02x tile %02x n%d rom %05x classes %s'%(i,t,c,a,[C.klass(a+16*k) for k in range(c)]))
G=np.array([(130,130,200),(0,0,0),(170,170,170),(255,255,255)],np.uint8); S=Image.new('RGB',(7*150,((len(ims)+6)//7)*60),(40,40,40)); d=ImageDraw.Draw(S)
for k,(i,t,c,a) in enumerate(ims):
    im=np.hstack([gfx(a+16*j) for j in range(min(c,4))]); x,y=k%7*150,k//7*60; S.paste(Image.fromarray(G[im]).resize((im.shape[1]*4,32),0),(x+2,y+14)); d.text((x+2,y),'%02x %02x %05x'%(i,t,a),fill=(255,255,0))
S.save(sys.argv[1]+'/str.png')
