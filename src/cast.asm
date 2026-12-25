; Bank 8, before places.asm: the scenes of the ending. They are not loaded as stages are, but by a list of graphics each (number in $c7af while
; it is being written; 2:$7b60), so nothing told the colours where we are. Every vertical blank.
Cast:
    ld a,[$c7af]
    and $7f
    jr z,.idle
    ld hl,CastTab
    ld b,a
.s: ld a,[hl+]
    cp $ff
    ret z
    cp b
    ld a,[hl+]
    jr nz,.s
    ldh [hScene],a
    ld b,1
    jr .set
.idle:                  ; the list is done: this place's own redrawn tiles and palettes, while the screen is still white
    ld a,2
    ldh [SVBK],a
    ld a,[$d2f0]
    and a
    ld a,1
    ldh [SVBK],a
    ret z
    ldh a,[hLast+1]     ; the white palettes are in
    and a
    ret nz
    ldh a,[hLast]
    inc a
    ret z
    ldh a,[LY]
    sub 144
    cp 6
    jr c,.go
    xor a               ; late because of the refresh of the map: that is done at once below, in the next picture
    ldh [hSweep],a
    ret
.go:
    ldh a,[LCDC]
    push af
    and $7f
    ldh [LCDC],a
    call Extra
    pop af
    call $0038          ; LcdOn: the colours of both maps, and the screen on again
    ld b,0
.set:
    ld a,2
    ldh [SVBK],a
    ld a,b
    ld [$d2f0],a
    ld a,1
    ldh [SVBK],a
    ret
CastTab:                ; list, tile set: story page, five places of the bosses, the city, the last page
    db $14,$24,$2f,$00,$2d,$02,$2c,$03,$2b,$04,$2a,$21,$31,$00,$32,$00,$30,$24,$ff
