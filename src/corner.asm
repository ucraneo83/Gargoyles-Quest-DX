; Bank 8, in a gap of the tables: helpers of src/places.asm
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

Stone:                  ; the four cells of a block of the world map, each by itself (a menu may cover some): palette 5 becomes 2, the bit of the video bank stays.
    ld c,2              ; In a town ($31-$44) palette 3 becomes 5: trees on paving. c and d are free here (src/places.asm)
    ld d,7
    ldh a,[hScene]
    sub $31
    cp $14
    jr nc,.w
    ld c,5
    dec d
.w: call .c
    inc l
    call .c
    set 5,l
    call .c
    dec l
.c: ldh a,[STAT]        ; not while the line is drawn
    and 2
    jr nz,.c
    ld a,[hl]
    xor d
    ld e,a
    and 7
    cp c
    ret nz
    ld [hl],e
    ret
