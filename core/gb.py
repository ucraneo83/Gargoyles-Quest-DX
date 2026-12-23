import ctypes as C, os, collections
from PIL import Image
L=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gbcore.so'))
for n,r in dict(gb_new=C.c_void_p,gb_fb=C.POINTER(C.c_uint32),gb_pix=C.POINTER(C.c_ubyte),gb_ev=C.c_void_p,gb_bad=C.POINTER(C.c_uint32),gb_cov=C.c_void_p,gb_rom=C.c_void_p,gb_vram=C.c_void_p,gb_oam=C.c_void_p,gb_pal=C.c_void_p,gb_io=C.c_void_p,gb_wram=C.c_void_p).items(): getattr(L,n).restype=r
B=dict(right=1,left=2,up=4,down=8,a=16,b=32,select=64,start=128)
class Ev(C.Structure): _fields_=[(n,C.c_uint32) for n in 'type pc rom addr val frame ly mode'.split()]
TILE,MAP,OAM,PPU,_,BADV,BADO,BADR,RD,WR,COV=range(11)
class GB:
    def __init__(s,rom,model=1):
        d=open(rom,'rb').read() if isinstance(rom,str) else rom
        s.p=C.c_void_p(L.gb_new(d,len(d))); s.n=len(d); L.gb_reset(s.p,model)
    def run(s,n=1,b=''): return L.gb_frame(s.p,sum(B[x] for x in b.split('+') if x),n)
    def press(s,b,h=4,a=8): s.run(h,b); s.run(a)
    def rd(s,a): return L.gb_rd(s.p,a)
    def wr(s,a,v): L.gb_wr(s.p,a,v)
    def reg(s,n): return L.gb_reg(s.p,'a f b c d e h l sp pc bank ly frame dbl cgb'.split().index(n))
    def img(s): return Image.frombytes('RGBX',(160,144),C.string_at(L.gb_fb(s.p),160*144*4),'raw','BGRX').convert('RGB')
    def pix(s): return C.string_at(L.gb_pix(s.p),160*144)
    def save(s): b=C.create_string_buffer(L.gb_size()); L.gb_get(s.p,b); return b.raw
    def load(s,b): L.gb_set(s.p,b)
    def log(s,kinds=(),lo=0,hi=0): L.gb_log(s.p,sum(1<<k for k in kinds),lo,hi); L.gb_clr(s.p)
    def ev(s): n=L.gb_nev(s.p); r=list((Ev*n).from_address(L.gb_ev(s.p))) if n else []; r=[tuple(getattr(e,f[0]) for f in Ev._fields_) for e in r]; L.gb_clr(s.p); return r
    def bad(s): return list(L.gb_bad(s.p)[0:4])
    def brk(s,a): L.gb_brk(s.p,a)
    def cov(s): return C.string_at(L.gb_cov(s.p),s.n)
    def vram(s,b=0): return C.string_at(L.gb_vram(s.p,b),0x2000)
    def oam(s): return C.string_at(L.gb_oam(s.p),160)
    def pal(s,o=0): return C.string_at(L.gb_pal(s.p,o),64)
    def io(s): return C.string_at(L.gb_io(s.p),128)
    def wram(s): return C.string_at(L.gb_wram(s.p),0x2000)
def sheet(ims,out,cols=8,scale=1):
    from PIL import ImageDraw
    w=max(i.width for _,i in ims)*scale;h=max(i.height for _,i in ims)*scale+11
    S=Image.new('RGB',(w*cols,h*((len(ims)+cols-1)//cols)),(40,40,40));d=ImageDraw.Draw(S)
    for k,(n,i) in enumerate(ims):
        x,y=k%cols*w,k//cols*h;S.paste(i.resize((i.width*scale,i.height*scale),0),(x,y+11));d.text((x+2,y),str(n),fill=(255,255,0))
    S.save(out)
