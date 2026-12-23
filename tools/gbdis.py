"""gbdis.py rom.gb outdir : linear listing of every bank (bank0.s .. bankN.s), with targets marked"""
import sys,os
R=['b','c','d','e','h','l','[hl]','a']; RR=['bc','de','hl','sp']; RP=['bc','de','hl','af']; CC=['nz','z','nc','c']
ALU=['add a,','adc a,','sub ','sbc a,','and ','xor ','or ','cp ']; ROT=['rlc','rrc','rl','rr','sla','sra','swap','srl']
IO={0xff00:'P1',0xff04:'DIV',0xff05:'TIMA',0xff06:'TMA',0xff07:'TAC',0xff0f:'IF',0xff40:'LCDC',0xff41:'STAT',0xff42:'SCY',0xff43:'SCX',0xff44:'LY',0xff45:'LYC',0xff46:'DMA',0xff47:'BGP',0xff48:'OBP0',0xff49:'OBP1',0xff4a:'WY',0xff4b:'WX',0xffff:'IE'}
def h8(v): return IO.get(0xff00+v,'$ff%02x'%v)
def h16(v): return IO.get(v,'$%04x'%v)
def dis(d,p,pc):
    o=d[p]; g=lambda k:d[p+k] if p+k<len(d) else 0
    n8=g(1); n16=g(1)|g(2)<<8; rel=(pc+2+(n8-256 if n8>127 else n8))&0xffff
    x,y,z=o>>6,(o>>3)&7,o&7
    if o==0xcb:
        x,y,z=n8>>6,(n8>>3)&7,n8&7
        return 2,(ROT[y]+' '+R[z] if x==0 else '%s %d,%s'%(['','bit','res','set'][x],y,R[z])),None
    if x==1: return 1,('halt' if o==0x76 else 'ld %s,%s'%(R[y],R[z])),None
    if x==2: return 1,ALU[y]+R[z],None
    if x==0:
        if z==0:
            if y==0:return 1,'nop',None
            if y==1:return 3,'ld [%s],sp'%h16(n16),None
            if y==2:return 2,'stop',None
            if y==3:return 2,'jr $%04x'%rel,rel
            return 2,'jr %s,$%04x'%(CC[y-4],rel),rel
        if z==1: return (1,'add hl,'+RR[y>>1],None) if y&1 else (3,'ld %s,%s'%(RR[y>>1],h16(n16)),None)
        if z==2: m=['[bc]','[de]','[hl+]','[hl-]'][y>>1]; return 1,('ld a,'+m if y&1 else 'ld %s,a'%m),None
        if z==3: return 1,('dec ' if y&1 else 'inc ')+RR[y>>1],None
        if z==4: return 1,'inc '+R[y],None
        if z==5: return 1,'dec '+R[y],None
        if z==6: return 2,'ld %s,$%02x'%(R[y],n8),None
        return 1,['rlca','rrca','rla','rra','daa','cpl','scf','ccf'][y],None
    if z==0:
        if y<4:return 1,'ret '+CC[y],None
        return 2,['ldh [%s],a'%h8(n8),'add sp,$%02x'%n8,'ldh a,[%s]'%h8(n8),'ld hl,sp+$%02x'%n8][y-4],None
    if z==1:
        if not y&1:return 1,'pop '+RP[y>>1],None
        return 1,['ret','reti','jp hl','ld sp,hl'][y>>1],None
    if z==2:
        if y<4:return 3,'jp %s,$%04x'%(CC[y],n16),n16
        return [(1,'ld [c],a',None),(3,'ld [%s],a'%h16(n16),None),(1,'ld a,[c]',None),(3,'ld a,[%s]'%h16(n16),None)][y-4]
    if z==3: return {0:(3,'jp $%04x'%n16,n16),6:(1,'di',None),7:(1,'ei',None)}.get(y,(1,'db $%02x'%o,None))
    if z==4: return (3,'call %s,$%04x'%(CC[y],n16),n16) if y<4 else (1,'db $%02x'%o,None)
    if z==5:
        if not y&1:return 1,'push '+RP[y>>1],None
        return (3,'call $%04x'%n16,n16) if y==1 else (1,'db $%02x'%o,None)
    if z==6:return 2,ALU[y]+'$%02x'%n8,None
    return 1,'rst $%02x'%(y*8),y*8
if __name__=='__main__':
    d=open(sys.argv[1],'rb').read(); os.makedirs(sys.argv[2],exist_ok=True)
    for b in range(len(d)//0x4000):
        base=b*0x4000; org=0 if b==0 else 0x4000; L=[];T=set();p=0
        while p<0x4000:
            n,t,tg=dis(d[base:base+0x4000],p,org+p); L.append((org+p,d[base+p:base+p+n],t)); p+=n
            if tg is not None:T.add(tg)
        with open('%s/bank%d.s'%(sys.argv[2],b),'w') as f:
            for a,by,t in L: f.write('%s%d:%04x  %-9s %s\n'%('>' if a in T else ' ',b,a,by.hex(),t))
