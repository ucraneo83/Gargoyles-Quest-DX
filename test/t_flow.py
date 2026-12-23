# natural play from power-on (no warps), different random players; invariants every 3rd frame. args: rom seed frames
import sys,random; sys.argv,A=['x',sys.argv[1],'999','1000','0'],sys.argv; exec(open('test/t_color.py').read().split("J=ACTION")[0].replace("g=boot(rom,1); s=g.save()","g=GB(rom,1)"))
seed,N=int(A[2]),int(A[3]); r=random.Random(seed); err=late=0; ex=[]; scenes={}; f=0
g=boot(rom,1); g.brk(-1); g.run(200)
def play(n,b):          # held button with the check at every 2nd frame
    global err,late
    while n>0:
        g.run(2,b); n-=2; e=check()
        if e and g.rd(0xff92): late+=1
        elif e: err+=1; len(ex)<4 and ex.append(('opening',hex(g.rd(0xff8b)),e))
for z in range(36): play(6,'a'); play(24,'')
for z in range(60):
    play(16,'down'); play(4,'b'); play(6,'')
    if g.rd(0xff8b)<0x23: break
started=g.rd(0xff8b)
life=seed%2
while f<N:
    b=r.choices(['right','left','up','down','a','b','right+a','right+b','start','select',''],[9,3,4,4,7,3,6,2,.3,.2,1])[0]; n=r.choice([4,10,20,40])
    while n>0:
        g.run(3,b); n-=3; f+=3; e=check(); sc=(g.rd(0xff8b),g.rd(0xdf01)&1,g.rd(0xdf02),g.rd(0xdf03))
        if life and g.rd(0xdf01)&1==0 and g.rd(0xdf15)==1: g.wr(0xdf15,2)
        if sc not in scenes: scenes[sc]=f
        if e:
            if g.rd(0xff92): late+=1
            else: err+=1; len(ex)<3 and ex.append((f,sc,e,hex(g.rd(0xc669))))
print('seed',seed,'first stage %02x'%started,'wrong frames',err,'refresh frames',late,'bad',g.bad(),ex,'scenes',len(scenes),sorted({hex(s[0]) for s in scenes}),'crash?',hex(g.reg('pc')),hex(g.reg('sp')))
