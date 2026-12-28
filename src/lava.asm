; Bank 8, behind ink.asm: the ground that costs two points of life is lava (wish of the user). On the roads it has background palette 3 of their own set; stages $0f and $10
; share a set with the forest, whose palette 3 is its bricks (they have none): there the palette is written here, every vertical blank, at the step of the fade.
Lava:
    ldh a,[hScene]
    sub 8
    cp 2
    jp c,Strip          ; the cave with the sinking sand
    sub 7               ; $0f, $10
    cp 2
    ret nc
    ldh a,[LY]
    sub 144
    cp 9
    ret nc
    ld a,[$c669]
    ld l,a
    ld h,hi(LevelBg)
    ld a,[hl]           ; step of the fade * 64; others (shades turned round) are not met in these stages
    ld b,a
    and $3f
    ret nz
    ld a,b
    rrca
    rrca
    rrca
    and $18
    add a,lo(LavaPal)
    ld l,a
    ld h,hi(LavaPal)
    ld a,$98
    ldh [BCPS],a
    ld b,8
.p: ld a,[hl+]
    ldh [BCPD],a
    dec b
    jr nz,.p
    ret
