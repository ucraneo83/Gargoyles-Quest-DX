import sys,collections; sys.path[:0]=['core']; from gb import *
for rom,m in (('roms/gq1.gb',0),('build/gq-dx.gb',1),('build/gq-dx.gb',0)):
    g=GB(rom,m); g.log((5,)); g.run(700); print(rom,m,g.bad(),collections.Counter(('%05x'%e[2],hex(e[3]),'f',e[5],'ly',e[6]) for e in g.ev()).most_common(6))
