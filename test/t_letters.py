# READY and GAME OVER: white letters on black, never a white bar; Firebrand keeps his colours, his redrawn tiles are back when he is, and the middle of explosions white.
# A start, a defeat by enemies and the return, in three stages, every picture. t_letters.py rom out.png
import sys; sys.path[:0]=["core","test","tools"]; from t_trans import *; import colors as C, redraw; from foes import put
mix=lambda c,l:(lambda t:t[0]|t[1]<<5|t[2]<<10)([min(31,round((v+(255-v)*(0,.4,.72,1)[l])*31/255)) for v in C.rgb(c)])
LV={0x6c:0,0x1c:0,0x18:1,0x08:1,0x04:2,0x00:3}
def want(T,l): k,a,b=T; return [mix(k,l),mix(a,l),mix(b,l)]
def one(a):
    rom,n=a; g=boot(rom,1); warp(g,0,n,0,0); T=dict(pictures=0,ready=0,over=0,colour=0,late=0,items=0,boom=0,boomcolour=0); I=[]; bad=0; foe=[0x20,0x14,0xe8,1,0xc0,0,9,0x26,0x25,1]; run=0
    for z in range(1750):
        if z>=300 and (z-300)%110==0 and z<1250: put(g,foe,0x26,0x25,G(g,0xc206)+10,G(g,0xc203))
        g.run(1,"a" if z>1500 and z%60<4 else ""); w=ctypes.string_at(L.gb_wram(g.p),0x8000); tao=w[0x2000:0x2100]; o=g.oam(); S=[(o[i*4+2],o[i*4+3]) for i in range(40) if 0<o[i*4]<160 and 0<o[i*4+1]<168]
        T["pictures"]+=1; let=tao[0x40]==8; v0,v1=g.vram(0),g.vram(1); l=1
        txt=[t for t,at in S if at&15==8 and (0x40<=t<0x49 or t==0xc8)]; hero=[t for t,at in S if at&15 in(9,15) and 0x40<=t<0xc0]
        inv=lambda t:bytes(v if i%2==0 else v^v0[t*16+i-1] for i,v in enumerate(v0[t*16:t*16+16])); RE={t:redraw.enc(redraw.hero(t)) for t in redraw.HERO.values()} if z==0 else RE; z==0 and RE.update({t:redraw.enc(redraw.edge(t)) for t in redraw.EDGE.values()})
        white=[at for t,at in S if (0x40<=t<0x49 or t==0xc8) and let and at&15==0]
        e=bool(any(v1[t*16:t*16+16]!=(inv(t) if t!=0xc8 else bytes([255,0]*8)) for t in txt) or white or any(t in RE and v1[t*16:t*16+16]!=RE[t] for t in hero)); T["late"]+=e; run=run+1 if e else 0; T["colour"]+=run>2
        if z in(299,1749): T["items"]+=sum(v1[t*16:t*16+16]!=RE[t] for t in(0x49,0x4a,0x4b))      # the pickups behind the letters: their redrawn tiles
        if txt: k="ready" if z<300 else "over"; T[k]+=1; (T[k] in(1,8,24,40) or w[0x66b] in(0x18,8,4) and T[k]%7==0) and I.append(("%02x %s %d"%(n,k,z),g.img()))
        c8=[at for t,at in S if t==0xc8 and not at&8 and not let]
        if c8: T["boom"]+=1; T["boomcolour"]+=any(at&7 for at in c8)
    return n,T,g.bad(),I
if __name__=="__main__":
    with ProcessPoolExecutor(6) as e: Q=list(e.map(one,[(sys.argv[1],n) for n in(0,1,3,2,5,0x11)]))
    f=0
    for n,T,b,I in Q: x=T["colour"] or T["items"] or T["boomcolour"] or not T["ready"] or not T["over"] or any(b[:2]); f+=bool(x); print("stage %02x"%n,T,"bad writes",b)
    sheet(sum([(q[3]+[("",Image.new("RGB",(160,144)))]*10)[:10] for q in Q],[]),sys.argv[2],10); print("FAIL" if f else "PASS")
