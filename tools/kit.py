# release/: rom, IPS patch (checked by applying it), stops if the README does not name this build
import zlib,shutil,os
a=open('roms/gq1.gb','rb').read(); b=open('build/gargoyles-quest-dx.gbc','rb').read(); crc='%08X'%zlib.crc32(b)
assert crc in open('release/README.txt').read(),'README names another build, this is '+crc
assert crc in open('release/TESTING.md').read(),'TESTING.md names another build'
o=bytearray(b'PATCH'); i=0; x=a+b'\0'*(len(b)-len(a)); n=len(b)
while i<n:
    if i<len(a) and x[i]==b[i]: i+=1; continue
    if i>=len(a) and b[i]==0 and i<n-1: i+=1; continue
    k=i+1
    while k<n and k-i<0xffff and b[k]==b[i] and x[k]!=b[k]: k+=1
    if k-i>8:
        o+=i.to_bytes(3,'big')+b'\0\0'+(k-i).to_bytes(2,'big')+b[i:i+1]; i=k; continue
    j=i+1
    while j<n and j-i<0xffff and (x[j]!=b[j] or x[j+1:j+6]!=b[j+1:j+6]) and len(set(b[j:j+9]))>1: j+=1
    if i==0x454f46: i-=1
    r=b[i:j]
    if len(set(r))==1 and len(r)>3: o+=i.to_bytes(3,'big')+b'\0\0'+len(r).to_bytes(2,'big')+r[:1]
    else: o+=i.to_bytes(3,'big')+len(r).to_bytes(2,'big')+r
    i=j
o+=b'EOF'
def apply(s,p):
    s=bytearray(s); q=5
    while p[q:q+3]!=b'EOF':
        at=int.from_bytes(p[q:q+3],'big'); l=int.from_bytes(p[q+3:q+5],'big'); q+=5
        if l: r=p[q:q+l]; q+=l
        else: c=int.from_bytes(p[q:q+2],'big'); r=p[q+2:q+3]*c; q+=3
        if len(s)<at+len(r): s+=b'\0'*(at+len(r)-len(s))
        s[at:at+len(r)]=r
    return bytes(s)
assert apply(a,o)==b; open('release/gargoyles-quest-dx.ips','wb').write(o); shutil.copy('build/gargoyles-quest-dx.gbc',"release/Gargoyle's Quest DX.gbc"); print('kit ok',crc,'patch',len(o),'bytes')
