# make sequel ROMs that force stage n in the action loader (d82e: and #$1f -> lda #n) and enter it from the boot
import sys
d=bytearray(open('roms/gq2.nes','rb').read())
print(d[16+0x1d82e:16+0x1d832].hex())
