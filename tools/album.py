import sys; sys.path[:0]=['tools']; from gqmap import *; from PIL import ImageDraw
SP=sys.argv[1]; k=int(sys.argv[2]); n=int(sys.argv[3])
L=[x for i,x in enumerate(ACTION) if i%n==k]
for t,i,sub in L:
    M=region(t,i,sub); T=tileset(t,i,sub); im=draw(M,T); im.save('out/map_%d_%02x_%d.png'%(t,i,sub))
