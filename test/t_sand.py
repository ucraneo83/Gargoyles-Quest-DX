# stages 8 and 9 (the cave with the sinking sand): the empty strip over the sand is black as the cave, in every picture, also while it fades in and after the pause panel, and the sand has the
# colours of earth (blue until build 21, so that it looked like water); the same empty tile is the sky of the tower, stage 1, and stays blue there. t_sand.py rom
import sys; sys.path[:0]=["core","test","tools"]; from warp import *; import colors as C
def look(rom,n,sub):
    g=boot(rom,1); warp(g,0,n,sub,0); bad=[]; full=0; want=(0,0,0) if n in(8,9) else C.rgb(C.SETS["tower"][1][0]); near=lambda a,b:all(abs(x-y)<=8 for x,y in zip(a,b))
    for f in range(420):
        g.run(1,"start" if f in(330,331,390,391) else "")
        if n in(8,9) and g.rd(0xff8b)==n and g.pal(0)[8:10]!=g.pal(0)[0:2]: bad.append((f,"strip not as the cave while the picture fades"))      # build 24 and before: pale blue for ten pictures
        if g.rd(0xc669)!=0x6c or g.rd(0xff8b)!=n+(0x60 if sub else 0): full=0; continue
        full+=1
        if full<4: continue
        p=g.pal(0); v=p[8]|p[9]<<8; c=tuple((v>>s&31)*255//31 for s in(0,5,10))
        if not near(c,want): bad.append((f,c)); 
        v=p[16]|p[17]<<8; e=tuple((v>>s&31)*255//31 for s in(0,5,10))
        if not near(e,C.rgb(C.SETS["tower"][2][0])): bad.append((f,"sand",e))
    return bad,full
if __name__=="__main__":
    B=0
    for n,s in((8,0),(9,0),(1,0),(1,1)):
        b,f=look(sys.argv[1],n,s); B+=bool(b) or f<50; print("stage %d.%d"%(n,s),"full pictures",f,b[:3] or "ok",len(b))
    print("FAIL" if B else "PASS")
