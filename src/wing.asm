; Bank 8, before ink.asm: the burning city has a little lighter wings (its grey bricks are near their blue); everywhere else ObPal's. Last colour of
; sprite palette 7. After Palettes, every vertical blank.
Wing:
    ldh a,[hScene]
    and a               ; $00: the first stage, and the last scene of the ending; $22: the same tiles
    jr z,.y
    cp $22
    ret nz
.y: ld hl,$c669       ; the lightning before his name in the ending (0:$37e4) stops on the reversed shades: night, on grey. Here it is night already,
    ld a,[hl]           ; and the box would be white and the city in wrong colours: back to the usual ones once its counter is out
    cp $93
    jr nz,.l
    ld a,[$c57f]
    and a
    jr nz,.l
    ld [hl],$6c
.l: ldh a,[LY]
    sub 144
    cp 9
    ret nc
    ld a,[$c66b]
    ld l,a
    ld h,hi(LevelOb1)
    ld a,[hl]           ; step of the fade * 64
    ld b,a
    and $3f
    ret nz
    ld a,b
    rlca
    rlca
    add a,a
    add a,lo(WingPal)
    ld l,a
    ld h,hi(WingPal)
    ld a,$be            ; colour 3 of palette 7
    ldh [OCPS],a
    ld a,[hl+]
    ldh [OCPD],a
    ld a,[hl]
    ldh [OCPD],a
    ret
