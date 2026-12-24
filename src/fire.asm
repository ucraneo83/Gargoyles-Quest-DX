; Bank 8, behind the lists: the fire in the windows (city: tiles $168 on, sixth stage: $178 on; video bank 1). Every vertical blank.
; A picture of four tiles lasts 8 frames and is written in the first four of them, one tile each.
Fire:
    call Over
    ldh a,[hScene]
    ld d,$96
    and a
    jr z,.g
    cp $60
    jr z,.g
    cp 5
    ret nz
    inc d
.g: ld a,[$c26a]
    bit 2,a
    ret nz
    ld b,a
    and 3
    swap a
    ld c,a              ; 16 * tile
    ldh a,[LY]
    sub 144
    cp 6
    ret nc
    ld a,b
    and $18
    add a,a
    add a,a
    add a,a             ; 64 * picture: at $c0 at most
    add a,c
    ld l,a
    ld h,hi(Flames)
    ld a,c
    add a,$80
    ld e,a
    ld a,1
    ldh [VBK],a
rept 16
    ld a,[hl+]
    ld [de],a
    inc e
endr
    xor a
    ldh [VBK],a
    ret
