; Bank 8, behind the list of places: stages 8 and 9, the cave with the sinking sand. Over the sand lies the empty tile that is the sky of the tower (they share its set): blue,
; it looked like water with a surface. Here background palette 1 has only this tile, and its first colour is black, as the cave.
Strip:
    ldh a,[LY]
    sub 144
    cp 9
    ret nc
    ld a,[$c669]
    cp $6c              ; not while the picture fades
    ret nz
    ld a,$88
    ldh [BCPS],a
    xor a
    ldh [BCPD],a
    ldh [BCPD],a
    ret
