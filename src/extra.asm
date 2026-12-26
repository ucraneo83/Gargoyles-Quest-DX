; Bank 8, $7a00: what one tile set needs beyond the common tables. Runs after every loaded chunk, screen off, colour machine only.
Extra:
    ldh a,[hScene]
    ld l,a
    ld h,hi(SceneSet)
    ld a,[hl]
    add a,a
    add a,lo(ExtraTab)
    ld l,a
    ld h,hi(ExtraTab)
    ld a,[hl+]
    ld h,[hl]
    ld l,a
    or h
    ret z
    ld a,1              ; tiles for video bank 1: address (high, low), 16 bytes; 0 ends
    ldh [VBK],a
.a: ld a,[hl+]
    and a
    jr z,.b
    ld d,a
    ld a,[hl+]
    ld e,a
    ld b,16
.c: ld a,[hl+]
    ld [de],a
    inc de
    dec b
    jr nz,.c
    jr .a
.b: xor a
    ldh [VBK],a
    ld a,2              ; palettes of background tile numbers: class, count, numbers; count 0 ends
    ldh [SVBK],a
    ld d,TAB
.d: ld a,[hl+]
    ld c,a
    ld a,[hl+]
    bit 7,c             ; 128, scene: what follows is only for the scenes before this one
    jr z,.g
    ld b,a
    ldh a,[hScene]
    cp b
    jr nc,.e
    jr .d
.g: and a
    jr z,.e
    ld b,a
.f: ld a,[hl+]
    ld e,a
    ld a,c
    ld [de],a
    dec b
    jr nz,.f
    jr .d
.e: ld a,1
    ldh [SVBK],a
    ret
