"""metasprite frames: anim id -> frame list; frame -> [(y,x,tile,attr)]"""
import sys; sys.path[:0]=['tools']; from gqmap import *
def frame(f):
    p=bk(2,w16(bk(2,0x4ec0)+2*f)); n=R[p]; sh=R[p+1]; q=bk(2,w16(bk(2,0x50c0)+2*sh)); s8=lambda v:v-256 if v>127 else v
    return [(s8(R[q+2*i]),s8(R[q+2*i+1]),R[p+2+2*i],R[p+3+2*i]) for i in range(n+1)]   # counter is tested after the decrement
def anim(a):
    p=bk(2,w16(bk(2,0x4d80)+2*a)); return [R[p+2+i] for i in range(R[p+1])]
if __name__=='__main__':
    from PIL import ImageDraw
    SP=sys.argv[1]
    for a in list(range(0,0x14))+[0x1c,0x1d,0x80,0x90]:
        try: print('%02x'%a,[len(frame(f)) for f in anim(a)][:8],end=' | ')
        except Exception as e: print('%02x'%a,'?',end=' ')
    # raw sprite sheets: every 256-byte block loaded into 8000-8bff (shared 8c00-8fff too), 16 tiles per row, drawn as 2 rows of 8
    blocks={}
    for x in ACTION+TOWNS:
        T=tileset(*x)
        for i in range(0,0xf0,16):
            if i in T: blocks.setdefault(T[i],set()).add((i,)+x)
    K=sorted(blocks); print('\nblocks',len(K)); G=np.array([(130,130,200),(0,0,0),(170,170,170),(255,255,255)],np.uint8)
    S=Image.new('RGB',(4*404,((len(K)+3)//4)*42),(120,40,40)); d=ImageDraw.Draw(S)
    for i,a in enumerate(K):
        x,y=i%4*404,i//4*42; d.text((x+2,y),'%05x @%02x  %d scenes'%(a,sorted(blocks[a])[0][0],len(blocks[a])),fill=(255,255,0))
        im=np.hstack([gfx(a+16*j) for j in range(16)]); S.paste(Image.fromarray(G[im]).resize((384,24),0),(x+2,y+13))
    S.save(SP+'/sp.png')
