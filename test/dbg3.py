import sys,random,collections; sys.path[:0]=['core','test','tools']; sys.argv=['x','build/gq-dx.gb','999','1000','0']
exec(open('test/t_color.py').read().split("J=ACTION")[0])
def bads(rom,model,j,sc,steps=40):
    g=boot(rom,model); g.log((5,)); 
    g.brk(-1); warp(g,sc[0],sc[1],sc[2],1); r=random.Random(j)
    for z in range(steps): g.run(r.choice([3,7,16,30]),r.choice(['right','right','right+a','left','a','b','right+b','up','down','start','select']))
    return collections.Counter(('%05x'%e[2],hex(e[3]&0xff00),'ly',e[6],'f',e[5]) for e in g.ev())
for rom,m in (('roms/gq1.gb',0),('build/gq-dx.gb',1)):
    c=bads(rom,m,25,(0,0x19,0)); print(rom,'19:',sum(c.values()),c.most_common(5)); c=bads(rom,m,0,(0,0,0)); print('   00:',sum(c.values()),c.most_common(6))
J=ACTION+TOWNS
for sc in ((0,0,0),(0,0xa,0),(0,0x1b,0)):
    j=J.index(sc); g.load(s); warp(g,sc[0],sc[1],sc[2],1); r=random.Random(j); out=[]
    for z in range(40):
        n,b=r.choice([3,7,16,30]),r.choice(['right','right','right+a','left','a','b','right+b','up','down','start','select']); g.run(n,b)
        v0,v1=g.vram(0),g.vram(1); io=g.io(); o,bt=tab()
        if not io[0x40]&0x80: continue
        main=[(y,x,v0[m],v1[m],bt[v0[m]]) for y in range(18) if y*8<io[0x4a] for x in range(20) for m in [0x1800+(((io[0x42]>>3)+y)&31)*32+(((io[0x43]>>3)+x)&31)] if v1[m]!=bt[v0[m]]]
        win=[(y,x,v0[m],v1[m],bt[v0[m]]) for y in range(max(0,(144-io[0x4a])//8)) for x in range(20) for m in [0x1c00+y*32+x] if v1[m]!=(bt[v0[m]] if v0[m]&128 else 0)]
        if main or win: out.append((z,b,'bgp %02x'%g.rd(0xc669),'sw',g.rd(0xff92),'main',len(main),main[:3],'win',len(win),win[:4]))
    print(sc,len(out)); print('\n'.join(map(str,out[:4])))
