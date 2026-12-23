import sys,time,collections; sys.path.insert(0,'core'); from gb import *
g=GB('roms/gq1.gb',0); g.log((TILE,MAP,OAM,PPU)); H=collections.Counter(); ims=[]
def fl():
    for t,pc,rom,ad,v,fr,ly,m in g.ev():
        H[(['tile','map','oam','ppu'][t], '%05x'%rom, hex(ad) if t==3 else '')]+=1
t0=time.time(); g.run(300); g.press('start'); g.run(200)
for i in range(1,241):
    g.press('a',4,12)
    if i>60: g.run(24,['down','left','right','up'][i%4])
    if i%6==0: ims.append((i,g.img()))
    fl()
dt=time.time()-t0; print('fps',g.reg('frame')/dt, 'bad',g.bad())
for k,v in sorted(H.items()): print(*k,v)
sheet(ims,'/mnt/c/Users/ucran/AppData/Local/Temp/claude/s/290853397803/scratchpad/t1.png',8)
