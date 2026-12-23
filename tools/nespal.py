d=open('roms/gq2.nes','rb').read()[16:16+0x20000]
for pat in ('0f201000','0f382818','0f202515','0f251500','0f1626','0f1231','0f1727','0f1333','0f0f1626','201000','382818'):
    p=bytes.fromhex(pat); i=d.find(p); r=[]
    while i>=0 and len(r)<12: r.append('%05x'%i); i=d.find(p,i+1)
    print(pat,r)
# dense regions: windows of 64 bytes, all valid colours, >=1/4 of them 0f or triples ascending
best=[]
for i in range(0,len(d)-48,16):
    w=d[i:i+48]
    if all(x<0x3d for x in w) and w.count(0x0f)>=8 and len(set(w))>8: best.append(i)
print('dense',['%05x'%i for i in best][:80])
