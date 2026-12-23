import sys
T={}
def a(op,m,*mm):
    for o,md in zip(op,mm): T[o]=(m,md)
for m,b in dict(ora=0,**{'and':0x20},eor=0x40,adc=0x60,sta=0x80,lda=0xa0,cmp=0xc0,sbc=0xe0).items():
    for o,md in((1,'ix'),(5,'z'),(9,'#'),(0xd,'a'),(0x11,'iy'),(0x15,'zx'),(0x19,'ay'),(0x1d,'ax')):T[b+o]=(m,md)
for m,b in dict(asl=0,rol=0x20,lsr=0x40,ror=0x60,dec=0xc0,inc=0xe0).items():
    for o,md in((6,'z'),(0xe,'a'),(0x16,'zx'),(0x1e,'ax')):T[b+o]=(m,md)
    if b<0x80:T[b+0xa]=(m,'')
for o,m in zip((0x10,0x30,0x50,0x70,0x90,0xb0,0xd0,0xf0),'bpl bmi bvc bvs bcc bcs bne beq'.split()):T[o]=(m,'r')
for o,m in{0:'brk',8:'php',0x18:'clc',0x28:'plp',0x38:'sec',0x40:'rti',0x48:'pha',0x58:'cli',0x60:'rts',0x68:'pla',0x78:'sei',0x88:'dey',0x8a:'txa',0x98:'tya',0x9a:'txs',0xa8:'tay',0xaa:'tax',0xb8:'clv',0xba:'tsx',0xc8:'iny',0xca:'dex',0xd8:'cld',0xe8:'inx',0xea:'nop',0xf8:'sed'}.items():T[o]=(m,'')
for o,m,md in((0x20,'jsr','a'),(0x4c,'jmp','a'),(0x6c,'jmp','i'),(0x24,'bit','z'),(0x2c,'bit','a'),(0x84,'sty','z'),(0x8c,'sty','a'),(0x94,'sty','zx'),(0x86,'stx','z'),(0x8e,'stx','a'),(0x96,'stx','zy'),(0xa0,'ldy','#'),(0xa4,'ldy','z'),(0xac,'ldy','a'),(0xb4,'ldy','zx'),(0xbc,'ldy','ax'),(0xa2,'ldx','#'),(0xa6,'ldx','z'),(0xae,'ldx','a'),(0xb6,'ldx','zy'),(0xbe,'ldx','ay'),(0xc0,'cpy','#'),(0xc4,'cpy','z'),(0xcc,'cpy','a'),(0xe0,'cpx','#'),(0xe4,'cpx','z'),(0xec,'cpx','a')):T[o]=(m,md)
F={'':'','#':'#$%02x','z':'$%02x','zx':'$%02x,x','zy':'$%02x,y','ix':'($%02x,x)','iy':'($%02x),y','a':'$%04x','ax':'$%04x,x','ay':'$%04x,y','i':'($%04x)','r':'$%04x'}
d=open('out/prg.bin','rb').read(); p,e,org=int(sys.argv[1],16),int(sys.argv[2],16),int(sys.argv[3],16)
off=org-p
while p<e:
    o=d[p]; m,md=T.get(o,('db $%02x'%o,'')); n={'':1,'a':3,'ax':3,'ay':3,'i':3}.get(md,2)
    v=d[p+1] if n==2 else d[p+1]|d[p+2]<<8 if n==3 else 0
    if md=='r': v=p+off+2+(v-256 if v>127 else v)
    print('%04x %s %s'%(p+off,m,F[md]%v if md else '')); p+=n
