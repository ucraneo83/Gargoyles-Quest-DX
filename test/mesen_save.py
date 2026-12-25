# a battery with a save for test/mesen_save.lua: written by the game in our own core. mesen_save.py rom out.lua
import sys; sys.path[:0]=["core","test","tools"]; from t_save import *
g=BT(sys.argv[1],1); sram(g,bytes(0x800)); warp(g,1,1,0,200); g.wr(0xdf18,33); g.wr(0xdf17,7); g.wr(0xdf01,1); L.gb_setpc(g.p,0x570); go(g,"",200); s=sram(g); assert item(on(sys.argv[1],1,s))=="CONTINUE"
open(sys.argv[2],"w").write("return {place=1,"+",".join(map(str,s))+"}")
