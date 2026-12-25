; Bank 8, before letters.asm: the menu arrow, the numbers of the level screen, arrow and block of the password screen are black sprites, not to be
; seen on black boxes. On the maps, title and password screen sprite palette 7 (Firebrand's in the stages) is not used: it holds white ink, and
; the letters $c0-$ff have it as sprites (Font). After Letters, every vertical blank.
Ink:
    ldh a,[hScene]
    sub $24
    cp $3c
    ret nc
    dec a
    jr nz,.m
    ld a,2              ; password screen: the block at the next letter
    ldh [SVBK],a
    ld a,7
    ld [$d09f],a
    ld a,1
    ldh [SVBK],a
.m:
    ldh a,[LY]
    sub 144
    cp 9
    ret nc
    ld a,[$c66a]
    ld l,a
    ld h,hi(LevelOb0)
    ld a,[hl]           ; step of the fade * 64
    ld b,a
    and $3f
    ret nz
    ld a,b
    rrca
    rrca
    rrca
    and $18
    add a,lo(InkPal)
    ld l,a
    ld h,hi(InkPal)
    ld a,$b8
    ldh [OCPS],a
    ld b,8
.p: ld a,[hl+]
    ldh [OCPD],a
    dec b
    jr nz,.p
    ret
