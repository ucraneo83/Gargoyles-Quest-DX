"""dz.py bank from to: part of the listing, by address"""
import sys; sys.path[:0]=["tools"]; from gbdis import dis
b,lo,hi=int(sys.argv[1]),int(sys.argv[2],16),int(sys.argv[3],16); d=open("roms/gq1.gb","rb").read(); k=b*0x4000-(0x4000 if b else 0)
while lo<hi: n,t,_=dis(d,k+lo,lo); print("%d:%04x %-7s %s"%(b,lo,d[k+lo:k+lo+n].hex(),t)); lo+=n
