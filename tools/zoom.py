import sys; sys.path[:0]=['tools']; from gqmap import *; from PIL import ImageDraw
# blocks at 7x with tile borders and shades
K=[int(x,16) for x in sys.argv[2:]]; z=7; S=Image.new('RGB',(12*(16*z+6),((len(K)+11)//12)*(16*z+14)),(120,40,40)); d=ImageDraw.Draw(S); G=np.array([(255,255,255),(0,0,0),(85,85,85),(170,170,170)],np.uint8)
for i,a in enumerate(K):
    g=np.vstack([np.hstack([gfx(a),gfx(a+16)]),np.hstack([gfx(a+32),gfx(a+48)])]); x,y=i%12*(16*z+6)+2,i//12*(16*z+14)+12
    S.paste(Image.fromarray(G[g]).resize((16*z,16*z),0),(x,y)); d.text((x,y-12),'%05x'%a,fill=(255,255,0)); d.line([x+8*z,y,x+8*z,y+16*z],fill=(255,0,0)); d.line([x,y+8*z,x+16*z,y+8*z],fill=(255,0,0))
S.save(sys.argv[1]); print(S.size)
