; Bank 8, before cast.asm: READY and GAME OVER. They are sprites, black on white boxes, and READY blinks by plain white tiles: on the dark
; scenes that was a white bar going on and off. White on black instead, as the text boxes: tiles $40-$48 are made again in video bank 1 with
; black and white changed round, from what the game loaded in bank 0. Five of them are Firebrand's own redrawn ones ($42 $44 $45 $46 $48): put back
; when his graphics are. After Palettes, every vertical blank.
Letters:
    ldh a,[LY]
    sub 144
    cp 7
    ret nc
    ld a,2
    ldh [SVBK],a
    ld b,0
    ld a,[$d040]        ; class of sprite tile $40: 8 = a letter
    cp 8
    jr nz,.n
    inc b
.n: ld a,[$d2f1]
    cp b
    ld a,b
    jr z,.same
    ld [$d2f1],a
    and a               ; the blank between the words, and of the blinking: black; else it is the middle of explosions, white,
    ld a,8
    jr nz,.w
    ldh a,[hScene]      ; or on maps and in rooms the arrow of the talk box, in white ink (src/ink.asm)
    sub $24
    cp $3c
    ld a,7
    jr c,.w
    xor a
.w: ld [$d0c8],a
    ld a,1
    ldh [SVBK],a
    bit 0,b
    ret nz
    ldh [VBK],a
    ld de,EdgeTiles
    ld hl,$8420
    call .c
    ld l,$40
    ld b,48             ; $44, $45 and $46 (the wing's tip below his face, on a wall)
    call .d
    ld l,$80
    call .c
    xor a
    ldh [VBK],a
    ret
.c: ld b,16
.d: ld a,[de]
    ld [hl+],a
    inc de
    dec b
    jr nz,.d
    ret
.same:
    ld a,1
    ldh [SVBK],a
    bit 0,b
    ret z
    ld a,[$c26a]        ; three tiles in each picture, all in turn, as long as the letters are there; not $49-$4b, these are pickups
    and 3
    cp 3
    ret z
    ld b,a
    add a,a
    add a,b
    swap a
    ld l,a
    ld h,$84
    ld b,24
.p: xor a
    ldh [VBK],a
    ld d,[hl]
    inc l
    ld a,[hl]
    xor d
    ld e,a
    ld a,1
    ldh [VBK],a
    ld [hl],e
    dec l
    ld [hl],d
    inc l
    inc l
    dec b
    jr nz,.p
    xor a
    ldh [VBK],a
    ret
