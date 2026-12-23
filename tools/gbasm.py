"""Small SM83 assembler. The opcode table is made from the disassembler, so both always agree."""
import re,sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import gbdis
T={}
for o in range(256):
    if o==0xcb: continue
    n,t,tg=gbdis.dis(bytes([o,0x34,0x12]),0,0x4000)
    if t.startswith('db '): continue
    if o==0x10: T['stop']=(bytes([0x10,0]),None); continue
    z=o&7; k=None
    if n==3: k='w'
    elif n==2: k='r' if t.startswith('jr') else 'h' if t.startswith('ldh') else 'b'
    s=re.sub(r'\$[0-9a-f]+|\bSTAT\b|\bIF\b','@',t) if k else t
    if k=='h': s='ldh [@],a' if o==0xe0 else 'ldh a,[@]'
    T.setdefault(s,(bytes([o]),k))
for o in range(256): T.setdefault(gbdis.dis(bytes([0xcb,o,0]),0,0)[1],(bytes([0xcb,o]),None))
REG=dict(P1=0xff00,DIV=0xff04,LCDC=0xff40,STAT=0xff41,SCY=0xff42,SCX=0xff43,LY=0xff44,DMA=0xff46,BGP=0xff47,OBP0=0xff48,OBP1=0xff49,WY=0xff4a,WX=0xff4b,KEY1=0xff4d,VBK=0xff4f,BCPS=0xff68,BCPD=0xff69,OCPS=0xff6a,OCPD=0xff6b,SVBK=0xff70,IE=0xffff)
REG.update({v:k for k,v in gbdis.IO.items()})
def assemble(src,org,sym=None):
    """returns (bytes, symbols); src lines: 'label:' 'instr' 'name = expr' 'db a,b' 'dw' 'rept n' ... 'endr'"""
    S=dict(REG); S.update(sym or {}); L=[]; rep=None
    for l in src.split('\n'):
        l=l.split(';')[0].strip()
        if not l: continue
        if l.startswith('rept '): rep=(int(l[5:]),[]); continue
        if l=='endr': L+=rep[1]*rep[0]; rep=None; continue
        (rep[1] if rep else L).append(l)
    def ev(e,pc):
        e=re.sub(r'\$([0-9a-fA-F]+)',r'0x\1',e); e=re.sub(r'(?<![\w.])\.(\w+)',lambda m:scope+'__'+m[1],e)
        return eval(e,{'__builtins__':{}},{**S,'lo':lambda x:x&255,'hi':lambda x:x>>8})
    pats=sorted([(k,v) for k,v in T.items() if '@' in k],key=lambda z:-len(z[0]))
    for ps in(0,1):
        pc=org; out=bytearray(); scope=''
        for l in L:
            m=re.match(r'^(\.?\w+):\s*(.*)$',l)
            if m:
                n=m[1]
                if n[0]=='.': n=scope+'__'+n[1:]
                else: scope=n
                if ps and S[n]!=pc: raise SystemExit('phase '+n)
                S[n]=pc; l=m[2]
                if not l: continue
            m=re.match(r'^(\w+)\s*=\s*(.+)$',l)
            if m: S[m[1]]=ev(m[2],pc); continue
            q=l.split(None,1)
            if q[0] in('db','dw'):
                for x in q[1].split(','):
                    v=ev(x,pc) if ps else 0; out+=bytes([v&255]) if q[0]=='db' else bytes([v&255,v>>8&255]); pc+=1 if q[0]=='db' else 2
                continue
            t=re.sub(r'\s*,\s*',',',re.sub(r'\s+',' ',l)); 
            if t in T and T[t][1] is None: out+=T[t][0]; pc+=len(T[t][0]); continue
            for k,(b,kd) in pats:
                r='^'+re.escape(k).replace('@','(.+)').replace(re.escape('@'),'(.+)')+'$'; m=re.match(r,t)
                if not m: continue
                x=m[1]
                if x in('a','b','c','d','e','h','l','[hl]','bc','de','hl','sp','af') or (x.startswith('[') and '[' not in k): continue
                if t.startswith(('jr ','jp ','call ','ret ')) and ',' in x: continue
                if kd!='h' and '[' in x: continue
                if ps:
                    try: v=ev(x,pc)
                    except Exception as e: raise SystemExit('line %r: %s'%(l,e))
                else: v=org
                if kd=='w': out+=b+bytes([v&255,v>>8&255])
                elif kd=='r':
                    d=v-(pc+2)
                    if ps and not -128<=d<128: raise SystemExit('jr range '+l)
                    out+=b+bytes([d&255])
                elif kd=='h': 
                    if ps and v<0xff00: raise SystemExit('ldh '+l)
                    out+=b+bytes([v&255])
                else:
                    if ps and not -128<=v<256: raise SystemExit('byte range '+l)
                    out+=b+bytes([v&255])
                pc+=len(b)+{'w':2}.get(kd,1); break
            else: raise SystemExit('syntax: '+l)
    return bytes(out),{k:v for k,v in S.items() if k not in REG}
if __name__=='__main__':
    # self test: every opcode of the game's own code must come back byte for byte
    d=open('roms/gq1.gb','rb').read(); n=bad=0
    for b in range(5):
        p=b*0x4000
        while p<b*0x4000+0x3ff0:
            pc=p-b*0x4000+(0x4000 if b else 0); k,t,_=gbdis.dis(d,p,pc)
            if not t.startswith('db') and not t.startswith('stop'):
                if (t,pc if t.startswith('jr') else 0) not in (seen:=globals().setdefault('seen',set())):
                    seen.add((t,pc if t.startswith('jr') else 0)); n+=1
                    if n<6000:
                        o,_=assemble(t,pc)
                        if o!=d[p:p+k]: bad+=1; print('BAD',t,o.hex(),d[p:p+k].hex()) if bad<9 else 0
            p+=k
    print('instructions checked',min(n,6000),'bad',bad)
