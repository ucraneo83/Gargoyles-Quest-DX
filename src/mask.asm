; Bank 11: the light fringe round the characters (tools/fringe.py) is taken off their tiles as these are loaded, in colour only.
; Shots, sparks and bursts keep it, one shade darker. Called through MaskCall in bank 0 with the bank of before pushed. Index: one byte for each tile of banks 6-7, laid out as the class table; 0 = nothing to do.
MaskEntry:
    push hl
    ld hl,sp+5          ; who called: bank 0 (tiles for the screen, waiting in $c770) or bank 8 (a tile set, screen off)
    ld a,[hl]
    pop hl
    cp $40
    jr nc,.set
    ldh a,[hCGB]
    and a
    jr z,.s
    ldh a,[hSrc]
    ld l,a
    ldh a,[hSrc+1]
    ld h,a
    ld de,$c770
    ld a,[$c7b3]
    swap a
    ld b,a
.t: call One
    dec b
    jr nz,.t
.s: ld a,1              ; now they may go
    ld [$c79d],a
    pop af
    ld [$c3c5],a
    ld a,[$c7b1]        ; this bank stays selected, as in the original
    jp $00f2
.set:                   ; hl = place in the index, de = tile number, b = how many (0: 256)
    ld a,h
    cp hi(Index)        ; the letters of the title are not in banks 6 and 7
    jr c,.x
    ld a,d
    and a
    jr nz,.x
    ld a,e
    swap a
    ld c,a
    and $0f
    or $80
    ld d,a
    ld a,c
    and $f0
    ld e,a
.u: ld a,d
    cp $90
    jr nc,.x
    call One
    dec b
    jr nz,.u
.x: call City           ; src/city.asm
    pop af
    ld [$c3c5],a
    ld a,8
    jp $00f2

One:                    ; the tile at de with the index at hl; both go on by one tile
    ld a,[hl+]
    and a
    jr z,.no
    push hl
    push bc
    cp $7c              ; $7c-$7f: the small Firebrand of the pause panel, a whole new picture (redraw.py)
    jr c,.mask
    cp $80
    jr nc,.mask
    sub $7c
    swap a
    add a,$c0           ; Small = $4dc0
    ld l,a
    ld h,hi(Small)
    ld b,16
.c: ld a,[hl+]
    ld [de],a
    inc de
    dec b
    jr nz,.c
    pop bc
    pop hl
    ret
.mask:
    ld c,a
    push bc
    res 7,c
    dec hl
    ld a,h
    and 7
    add a,a
    add a,$f0           ; Bases = $57f0, just before the index
    ld l,a
    ld h,hi(Bases)
    ld a,[hl+]
    ld h,[hl]
    ld l,a              ; masks of this page
    ld b,0
    dec c
    sla c
    rl b
    sla c
    rl b
    sla c
    rl b
    add hl,bc
    pop bc
    bit 7,c
    ld b,8
    jr nz,.low
.r: ld c,[hl]
    inc hl
    ld a,[de]
    and c
    ld [de],a
    inc de
    ld a,[de]
    and c
    ld [de],a
    inc de
    dec b
    jr nz,.r
    pop bc
    pop hl
    ret
.low:                   ; shots: only the first bit plane, their light edge becomes the middle colour
    ld a,[de]
    and [hl]
    ld [de],a
    inc hl
    inc de
    inc de
    dec b
    jr nz,.low
    pop bc
    pop hl
    ret
.no:
    ld a,e
    add a,16
    ld e,a
    ret nc
    inc d
    ret
