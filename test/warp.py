import sys; sys.path.insert(0,'core'); from gb import *
def boot(rom='roms/gq1.gb',model=0):
    g=GB(rom,model); g.brk(0x01e1)
    for i in range(400):
        if g.run(5,'start' if i%4==0 else ''): break
    else: raise SystemExit('no boot')
    return g
def warp(g,town,n,sub=0,f=150):
    """town: 0 = action stage (df02), 1 = map/town view (df03)"""
    g.brk(-1); g.wr(0xdf01,town); g.wr(0xdf02 if not town else 0xdf03,n); g.wr(0xdf06,sub)
    if not town and n>=0x1f: g.wr(0xdf2d,1)   # set by the story before the last fights
    if not town: L.gb_setpc(g.p,0x590)   # as from a map: Firebrand and the status bar are loaded first
    if f: g.run(f)
if __name__=='__main__':
    g=boot(); s=g.save(); ims=[]; kind=int(sys.argv[1])
    for sub in ((0,1) if not kind else (0,)):
        for n in range(0x2c if not sub else 6):
            g.load(s); warp(g,kind,n,sub); ims.append(('%d:%02x.%d'%(kind,n,sub),g.img()))
    sheet(ims,sys.argv[2],10)
