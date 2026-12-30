; Bank 8, behind src/corner.asm: the end of src/stones.asm, for which its gap has no room. hl: the two greys
StonesOut:
    ld a,$b4            ; colours 2 and 3 of palette 6
    ldh [OCPS],a
    ld b,4
.p: ld a,[hl+]
    ldh [OCPD],a
    dec b
    jr nz,.p
    jp Wing
