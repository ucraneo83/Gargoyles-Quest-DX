; Bank 8, in a gap of the tables: a helper of src/places.asm
Corner:                 ; b, c: first block column and row on the screen; video of the tables on
    ld a,2
    ldh [SVBK],a
    ld a,[$c364]        ; b, c: first block column and row on the screen
    and $f0
    ld b,a
    ld a,[$c365]
    and $0f
    or b
    swap a
    ld b,a
    ld a,[$c362]
    and $f0
    ld c,a
    ld a,[$c363]
    and $0f
    or c
    swap a
    ld c,a
    ret
