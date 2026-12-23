import sys,random,collections; sys.path[:0]=['core','test','tools']; sys.argv=['x','build/gq-dx.gb','999','1000','0']
exec(open('test/t_color.py').read().split("J=ACTION")[0])
for j,sc in ((0,(0,0,0)),(8,(0,8,0)),(40,(1,2,0))):
    g.load(s); warp(g,sc[0],sc[1],sc[2],1); r=random.Random(j); out=[]
    for z in range(60):
        n,b=r.choice([3,7,16,30]),r.choice(['right','right','right+a','left','a','b','right+b','up','down','start','select']); g.run(n,b)
        v0,v1=g.vram(0),g.vram(1); io=g.io(); o,bt=tab()
        if not io[0x40]&0x80: continue
        main=[(y,x,v0[m],v1[m],bt[v0[m]]) for y in range(18) if y*8<io[0x4a] for x in range(20) for m in [0x1800+(((io[0x42]>>3)+y)&31)*32+(((io[0x43]>>3)+x)&31)] if v1[m]!=bt[v0[m]]]
        win=[(y,x,v0[m],v1[m],bt[v0[m]]) for y in range(max(0,(144-io[0x4a])//8)) for x in range(20) for m in [0x1c00+y*32+x] if v1[m]!=bt[v0[m]]]
        if main or win: out.append((z,b,g.reg('ly'),'bgp %02x'%g.rd(0xc669),'sw',g.rd(0xff92),'scene',hex(g.rd(0xff8b)),'main',len(main),main[:2],'win',len(win),win[:3],'WY',io[0x4a],'df01',g.rd(0xdf01)))
    print(sc,len(out)); print('\n'.join(map(str,out[:7])))
