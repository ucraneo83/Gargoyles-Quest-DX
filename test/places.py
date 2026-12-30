"""spikes before an open sky (C.PLACES, src/places.asm): map cells that may have the borrowed palette"""
import colors as C
CELL={}
for lo,hi,mr,pal,cols,mask,recs in C.PLACES:
    S={0x1800+(y&15)*64+((x+i)&15)*2+k for y,x,w in recs for i in range(w) for k in(0,1,32,33)}
    for n in range(lo,hi+1): CELL[n]=(pal,S)
def ok(g,m,attr,cls):       # attr is right in this map cell, whose tile has class cls
    if attr==cls: return True
    if g.rd(0xff8b) in C.NIGHT[0] and (m,attr)==C.NIGHT[1:] and cls==5: return True      # the city's slope with the night beside it
    p=CELL.get(g.rd(0xff8b))
    if p and 0x31<=g.rd(0xff8b)<=0x44: return cls&7==3 and attr==5|cls&8 and m in p[1]      # trees on paving
    return bool(p) and cls&7==5 and (attr==p[0] or p[0]==2 and attr==2|cls&8) and m in p[1]
