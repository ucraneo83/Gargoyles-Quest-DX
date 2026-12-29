# the title: the gargoyle is one colour from wing to foot (two blues until build 22), his eyes and teeth are white (were black), also in the fade and while the title flashes
# after START. What is body, eye and tooth is read from the original at the same picture. t_face.py rom
import sys; sys.path[:0]=["core","test","tools"]; from gb import *; import numpy as np
def run(f,m):
    g=GB(f,m); O={}
    for z in range(2620):
        g.run(1,"start" if 2600<=z<2605 else "")
        if z>=2440: O[z]=(g.rd(0xc669),np.asarray(g.img()).astype(int))
    return O
A,B=run("roms/gq1.gb",0),run(sys.argv[1],1); o=A[2500][1][:,:,0]; body=o==o.min(); body[92:]=False; eye=o==o.max(); eye[:25]=False; eye[40:]=False; eye[:,:72]=False; eye[:,88:]=False; bad={}; seen=set()
body[84:92]&=np.arange(160)//8*8//8>0
for z in range(2470,2620):
    k,p=B[z]
    if k not in(0x6c,0x93) or B[z-1][0]!=k or B[z-2][0]!=k: continue
    seen.add(k); c=np.unique(p[body],axis=0); e=np.unique(p[eye],axis=0)
    if len(c)!=1: bad.setdefault((hex(k),"body in %d colours"%len(c)),z)
    if len(e)!=1 or e.min()<240: bad.setdefault((hex(k),"eyes and teeth not white"),z)
print("eye and tooth dots",int(eye.sum()),"body dots",int(body.sum()),"shades seen",[hex(k) for k in seen],bad or "ok"); print("FAIL" if bad or len(seen)<2 or eye.sum()<15 else "PASS")
