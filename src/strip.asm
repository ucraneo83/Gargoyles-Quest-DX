; Bank 8, behind the list of places: stages 8 and 9, the cave with the sinking sand. Over the sand lies the empty tile that is the sky of the tower (they share its set): blue,
; it looked like water with a surface. Here background palette 1 has only this tile, and its first colour is that of the cave around it: the first colour of palette 0 as it
; stands now, black or its step of a fade (until build 24 only when no fade was going on: a pale blue strip for a moment while the picture came).
Strip:
    ldh a,[LY]
    sub 144
    cp 9
    ret nc
    xor a
    ldh [BCPS],a
    ldh a,[BCPD]
    ld b,a
    ld a,1
    ldh [BCPS],a
    ldh a,[BCPD]
    ld c,a
    ld a,$88
    ldh [BCPS],a
    ld a,b
    ldh [BCPD],a
    ld a,c
    ldh [BCPD],a
    ret
