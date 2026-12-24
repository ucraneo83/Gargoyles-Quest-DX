# colour invariants while playing at random. args: rom shard nshards steps [album]
import sys,random,os; sys.path[:0]=['core','test','tools']; from gb import *; from warp import *; from gqmap import *
rom,k,n,steps=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); alb=len(sys.argv)>5
g=boot(rom,1); s=g.save(); ims=[]; fails=[]
def tab():  # palette tables in work ram bank 2
    r=g.rd; import ctypes; w=C.string_at(L.gb_wram(g.p),0x8000); return w[0x2000:0x2100],w[0x2100:0x2200]
import places
def check():
    v0,v1=g.vram(0),g.vram(1); io=g.io(); o,b=tab(); e=0
    if not io[0x40]&0x80 or g.rd(0xc669)==0: return 0
    def cell(m): return not places.ok(g,m,v1[m],b[v0[m]])
    x0,y0=io[0x43]>>3,io[0x42]>>3
    for y in range(18):
        for x in range(20):
            if y*8<io[0x4a]: e+=cell(0x1800+((y0+y)&31)*32+((x0+x)&31))
    for y in range(max(0,(144-io[0x4a])//8)): e+=sum(v1[m]!=(b[v0[m]] if v0[m]&128 else 0) for m in range(0x1c00+y*32,0x1c14+y*32))
    if not g.rd(0xc267)==0: 
        a=g.oam(); 
    return e
J=ACTION+TOWNS
for j,(t,i,sub) in enumerate(J):
    if j%n!=k: continue
    g.load(s); warp(g,t,i,sub,1); r=random.Random(j); err=late=0; bad0=g.bad()
    for z in range(steps):
        g.run(r.choice([3,7,16,30]),r.choice(['right','right','right+a','left','a','b','right+b','up','down','start','select'])); e=check(); err+=e if not g.rd(0xff92) else 0; late+=1 if e and g.rd(0xff92) and g.rd(0xc669)==0x6c else 0
        if alb and z==min(12,steps-1): ims.append((j,'%d:%02x.%d'%(t,i,sub),g.img()))
    b=[x-y for x,y in zip(g.bad(),bad0)]
    if err or late>2 or any(b[:2]) or b[3]: fails.append(('%d:%02x.%d'%(t,i,sub),'cells',err,'late',late,'bad vram/oam/lcd/rd',b))
if alb: import pickle; pickle.dump([(a,b,i.tobytes()) for a,b,i in ims],open('out/alb%d.pkl'%k,'wb'))
print('\n'.join(map(str,fails)) if fails else 'ok')
