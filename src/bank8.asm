; Bank 8: the interrupt's video work with colours, palettes, tile classes.
    jp VBlank
    jp Init
    jp Chunk
    jp Font
    jp Count

Init:                   ; b = boot value of a
    xor a
    ldh [hCGB],a
    ld a,b
    cp $11
    ret nz
    ld a,1
    ldh [hCGB],a
    xor a
    ldh [hScene],a
    ldh [hSweep],a
    ldh [hBusy],a
    ldh [VBK],a
    dec a
    ldh [hLast],a
    ldh a,[KEY1]        ; double speed: the colour work needs the time
    rlca
    jr c,.f
    xor a
    ldh [IE],a
    ld [$ff0f],a
    ld a,$30
    ldh [P1],a
    ld a,1
    ldh [KEY1],a
    stop
.f: ld a,2              ; class tables empty
    ldh [SVBK],a
    ld hl,$d000
    ld b,0
.c: xor a
    ld [hl+],a
    ld [hl+],a
    ld [hl+],a          ; $d200: lines, for Count
    dec b
    jr nz,.c
    ld a,1
    ldh [SVBK],a
    ldh a,[LCDC]        ; the boot picture may still be on: wait for the blanking
    rlca
    jr nc,.o
.v: ldh a,[LY]
    cp 145
    jr nz,.v
    ldh a,[LCDC]
    and $7f
    ldh [LCDC],a
.o: ld a,1              ; the redrawn tiles go to video bank 1, where nothing else writes
    ldh [VBK],a
    ld hl,Loader        ; they are in bank 9: read by a routine in work ram (the game has not started yet)
    ld de,$c000
    ld b,31
.m: ld a,[hl+]
    ld [de],a
    inc de
    dec b
    jr nz,.m
    call $c000
    xor a
    ldh [VBK],a
    ld a,$80            ; white until the first palette comes
    ldh [BCPS],a
    ldh [OCPS],a
    ld b,64
    ld a,$ff
.w: ldh [BCPD],a
    ldh [OCPD],a
    dec b
    jr nz,.w
    ld a,$91            ; on again: the game waits for a screen line next
    ldh [LCDC],a
    ret

Loader:                 ; 31 bytes
    ld a,9
    ld [$3000],a
    ld hl,Redrawn
.r: ld a,[hl+]
    and a
    jr z,.q
    ld d,a
    ld a,[hl+]
    ld e,a
    ld b,16
.s: ld a,[hl+]
    ld [de],a
    inc de
    dec b
    jr nz,.s
    jr .r
.q: ld a,8
    ld [$3000],a
    ret
LoaderEnd:

Count:                  ; before the drawing order would turn: more than ten sprites on a line, or the list full? -> hBusy
    ld a,[$c26a]
    and 3
    cp 3
    ret nz
    ld a,[$c7cb]
    cp $a0
    jr nc,.f
    ld a,2
    ldh [SVBK],a
    ld hl,$c000
    ld d,$d2            ; +1 where a sprite begins, -1 where it ends
.l: ld a,[hl]
    dec a
    cp $9f
    jr nc,.n
    ld e,a
    ld a,[de]
    inc a
    ld [de],a
    ld a,e
    add a,8
    ld e,a
    ld a,[de]
    dec a
    ld [de],a
.n: ld a,l
    add a,4
    ld l,a
    cp $a0
    jr nz,.l
    ld hl,$d200
    ld bc,0             ; b = sprites on this line, c = the most
    ld e,84
.s:
    ld a,b
    add a,[hl]
    ld b,a
    xor a
    ld [hl+],a
    ld a,c
    cp b
    jr nc,.k1
    ld c,b
.k1:
    ld a,b
    add a,[hl]
    ld b,a
    xor a
    ld [hl+],a
    ld a,c
    cp b
    jr nc,.k2
    ld c,b
.k2:
    dec e
    jr nz,.s
    ld a,1
    ldh [SVBK],a
    ld a,10
    cp c
    ld a,0
    jr nc,.g
.f: ld a,1
.g: ldh [hBusy],a
    ret

Font:                   ; tiles $c0-$ff are letters and frames
    ldh a,[hCGB]
    and a
    ret z
    ld a,2
    ldh [SVBK],a
    ld hl,$d0c0
    ld b,64
    ld a,7              ; as sprites: white ink (src/ink.asm)
.a: ld [hl+],a
    dec b
    jr nz,.a
    xor a
    ld hl,$d1c0
    ld b,64
.b: ld [hl+],a
    dec b
    jr nz,.b
    inc a
    ldh [SVBK],a
    ret

Chunk:                  ; hl = after a tile set entry: count|bank, vram page, source
    ldh a,[hCGB]
    and a
    ret z
    dec hl
    ld a,[hl-]
    ld d,a
    ld a,[hl-]
    ld e,a
    ld a,[hl-]
    ld b,a
    ld c,[hl]
    ld a,e              ; class address = CLH:00 + (bank&1)*$400 + (source&$3fff)/16
    swap a
    and $0f
    ld l,a
    ld a,d
    swap a
    ld h,a
    and $f0
    or l
    ld l,a
    ld a,h
    and 3
    bit 0,c
    jr z,.e
    add a,4
.e: add a,CLH
    ld h,a
    ld a,c              ; the letters of the title are in bank 5
    and $0f
    cp 5
    jr nz,.k
    ld h,hi(Class5)
.k: ld a,b              ; tile number = (page&$1f)*16
    swap a
    ld e,a
    and 1
    ld d,a
    ld a,e
    and $f0
    ld e,a
    ld a,c
    and $f0
    ld b,a
    push hl
    push de
    push bc
    ld a,2
    ldh [SVBK],a
    call Classes
    ld a,1
    ldh [SVBK],a
    pop bc
    pop de
    pop hl
    call MaskCall
    jp Extra

Classes:                ; b tiles from number de take the classes at hl: high half as a sprite, low half as background
    ld a,[hl+]
    ld c,a
    push hl
    ld l,e
    bit 0,d
    jr nz,.g
    swap a
    and $0f
    ld h,TAO
    ld [hl],a
    bit 7,e
    jr z,.n
.g: ld a,c
    and $0f
    ld c,a
    ld h,TAB
    ld a,[hl]
    cp c
    jr z,.n
    ld [hl],c
    ld a,21             ; cells drawn before with this tile need the new palette
    ldh [hSweep],a
.n: pop hl
    inc de
    dec b
    jr nz,Classes
    ret

VBlank:
    ldh a,[hCGB]
    and a
    jp z,VBlankMono
    call $ff80
    ld a,[$df01]
    ld b,a
    ld a,2
    ldh [SVBK],a
    push bc
    ld a,[$c688]        ; one 16x16 block
    and a
    jr z,.a
    ld h,a
    ld a,[$c687]
    ld l,a
    xor a
    ld [$c688],a
    ld a,[$c689]
    call Put
    inc hl
    inc a
    call Put
    ld de,$1f
    add hl,de
    inc a
    call Put
    inc hl
    inc a
    call Put
.a: pop bc
    bit 0,b
    jr z,.hud
    call TalkBox
    ld a,[$c561]        ; a line of text
    bit 0,a
    jr z,.t1
    xor a
    ld [$c561],a
    ld a,[$c560]
    ld h,a
    ld a,[$c562]
    ld l,a
    ld a,[$c563]
    ld b,a
    ld de,$c565
    call PutRow
.t1: jp .tiles
.hud: ld a,[$c79e]
    or a
    jr z,.h1
    ld hl,$9c2b
    ld de,$c790
    ld b,7
    call PutRow
    xor a
    ld [$c79e],a
.h1: ld a,[$c79f]
    or a
    jr z,.h2
    ld hl,$9c23
    ld de,$c797
    ld b,5
    call PutRow
    xor a
    ld [$c79f],a
.h2: ld a,[$c7be]
    or a
    jr z,.h3
    ld h,a
    ld a,[$c7bd]
    ld l,a
    ld a,[$c7a1]
    call Put
    inc hl
    ld a,[$c7a2]
    call Put
    xor a
    ld [$c7be],a
.h3: ld a,[$c690]
    rrca
    jr nc,.tiles
    ld de,$ca61         ; boss doors and the like: a list of map bytes up to $ff
    ld a,[de]
    and a
    jr z,.h5
    xor a
    ld [de],a
    ld e,$66
    ld a,[de]
    ld l,a
    inc e
    ld a,[de]
    ld h,a
    inc e
.h4: push hl
    push de
    ld bc,$ff00         ; b counts up from -1
.h8: ld a,[de]
    inc e
    inc b
    cp $ff
    jr z,.h9
    ld [hl+],a
    jr .h8
.h9: pop de
    pop hl
    ld a,b
    and a
    call nz,FastPal
.h6: ld e,$66
    ld a,l
    ld [de],a
    inc e
    ld a,h
    ld [de],a
    jp .regs
.h5: ld a,[$c7a0]
    or a
    jr z,.tiles
    ld a,[$c7bb]
    ld l,a
    ld a,[$c7bc]
    ld h,a
    xor a
    ld [$c7a0],a
    ld de,$20
    ld b,8
.h7: ld a,$c9
    call Put
    add hl,de
    dec b
    jr nz,.h7
.tiles: ld a,[$c3a7]
    or a
    jr nz,.map
    ld a,[$c79d]
    or a
    jr z,.t3
    ld a,[$c7b6]
    ld l,a
    ld a,[$c7b7]
    ld h,a
    ld a,[$c7b3]
    ld b,a
    ld de,$c770
    ld a,h
    cp $98
    jr c,.t2
    call PutRow
    jr .t4
.t2: push hl
    push bc
.t5: ld a,[de]
    ld [hl+],a
    inc e
    dec b
    jr nz,.t5
    pop bc
    pop hl
    call Streamed
.t4: xor a
    ld [$c79d],a
.t3: ld a,[$c79c]
    or a
    jr z,.sweep
    ld a,[$c7ab]
    ld l,a
    ld a,[$c7ac]
    ld h,a
    ld de,$c760
rept 16
    ld a,[de]
    ld [hl+],a
    inc e
endr
    xor a
    ld [$c79c],a
.sweep: ldh a,[hSweep]
    and a
    call nz,SweepRow
.map: call Map
.regs: ld a,1
    ldh [SVBK],a
    ld a,[$c362]
    ldh [SCY],a
    ld a,[$c364]
    ldh [SCX],a
    ld a,[$c360]
    ldh [WY],a
    ld a,[$c361]
    ldh [WX],a
    call Fire
    ld a,[$c26a]
    inc a
    ld [$c26a],a
    ld a,1
    ld [$c267],a
    xor a
    ld [$c3a6],a
    jp $0b31

Put:                    ; tile a at hl, with its palette; keeps a, hl, de, bc
    push de
    ld [hl],a
    ld e,a
    ld d,TAB
    ld a,1
    ldh [VBK],a
    bit 7,e             ; tiles $00-$7f in the window map are its blank spaces
    jr nz,.n
    ld a,h
    cp $9c
    jr c,.n
    xor a
    jr .p
.n: ld a,[de]
.p: ld [hl],a
    xor a
    ldh [VBK],a
    ld a,e
    pop de
    ret

PutRow:                 ; b tiles from de to hl
    push hl
    push de
    push bc
.a: ld a,[de]
    ld [hl+],a
    inc de
    dec b
    jr nz,.a
    pop bc
    pop de
    pop hl
PutPal:                 ; the palettes of the b tiles from de, for the map cells from hl
    ld a,1
    ldh [VBK],a
    push bc
    ld c,b
    ld b,TAB
.b: ld a,[de]
    inc de
    push bc
    ld c,a
    rlca
    jr c,.n
    ld a,h
    cp $9c
    jr c,.n
    xor a
    jr .p
.n: ld a,[bc]
.p: pop bc
    ld [hl+],a
    dec c
    jr nz,.b
    xor a
    ldh [VBK],a
    pop bc
    ret

FastPal:                ; as PutPal, for long lists in the background map: 8 tiles at a time; de stays in one page
    ld c,a
    ld a,1
    ldh [VBK],a
    ld a,c
    and 7
    jr z,.e
    push bc
    ld b,a
.s: ld a,[de]
    inc e
    push de
    ld e,a
    ld d,TAB
    ld a,[de]
    pop de
    ld [hl+],a
    dec b
    jr nz,.s
    pop bc
.e: ld a,c
    rrca
    rrca
    rrca
    and $1f
    jr z,.x
    ldh [hEnd],a
    ld b,TAB
.f:
rept 8
    ld a,[de]
    inc e
    ld c,a
    ld a,[bc]
    ld [hl+],a
endr
    ldh a,[hEnd]
    dec a
    ldh [hEnd],a
    jr nz,.f
.x: xor a
    ldh [VBK],a
    ret

Streamed:               ; b bytes of tiles went to hl: take their classes, refresh the map slowly
    ld a,h
    swap a
    ld d,a
    and $f0
    ld e,a
    ld a,l
    swap a
    and $0f
    or e
    ld e,a
    ld a,d
    and 1
    ld d,a
    swap b
    ldh a,[hSrc]
    ld l,a
    ldh a,[hSrc+1]
    ld h,a
    jp Classes

SweepRow:               ; two map rows take the palettes of their tiles again: first the window, then the map
    ld b,a
    ldh a,[LY]
    sub 144
    cp 5
    ret nc
    ld a,b
    dec a
    ldh [hSweep],a
    cp 16
    jr c,.map
    ld hl,$d2f3         ; 20...16: window rows 0...9, two at a time, going on where it was: while tiles come in the count starts anew each time
    ld a,[hl]
    inc a
    cp 5
    jr c,.k
    xor a
.k: ld [hl],a
    ld l,a
    ld h,0
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    ld a,h
    or $9c
    ld h,a
    ld d,TAB
    call .win
    ld bc,12
    add hl,bc
.win: ld b,20
.w: ld e,[hl]
    xor a
    bit 7,e
    jr z,.z
    ld a,[de]
.z: ld c,a
    ld a,1
    ldh [VBK],a
    ld a,c
    ld [hl+],a
    xor a
    ldh [VBK],a
    dec b
    jr nz,.w
    ret
.map:
    cpl                 ; a = 0,1,2...15 as the counter goes 15...0
    and 15
    add a,a             ; rows counted in the map, not on the screen: while it scrolls none may be left out
    push af
    call .row
    pop af
    inc a
.row: and $1f
    ld l,a
    ld h,0
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    ldh a,[LCDC]        ; the story page is written in the other map
    and 8
    rrca
    or $98
    or h
    ld h,a
    ld d,TAB
    ld b,16
.l: ld a,[hl+]
    ld e,a
    ld a,[hl-]
    ld c,a
    ld a,1
    ldh [VBK],a
    ld a,[de]
    ld [hl+],a
    ld e,c
    ld a,[de]
    ld [hl+],a
    xor a
    ldh [VBK],a
    dec b
    jr nz,.l
    ret

Map:                    ; the row or column that scrolling needs ($0d7d)
    ld a,[$c3a7]
    ld c,a
    bit 6,a
    jr nz,.up
    bit 4,a
    jr nz,.dn
    bit 2,a
    jr nz,.lf
    bit 0,a
    jr nz,.rt
    ld [$c3a6],a
    ret
.rt: bit 1,a
    jr nz,.v2
    or 2
    jr .v1
.lf: bit 3,a
    jr nz,.v2
    or 8
.v1: ld [$c3a7],a
    ld de,$c37a
    ld b,7
    jr Column
.v2: and $f0
    ld [$c3a7],a
    ld de,$c381
    ld b,6
    jr Column
.dn: bit 5,a
    jr nz,.r2
    or $20
    jr .r1
.r2: and $0f
    jr .r3
.up: bit 7,a
    jr nz,.r2
    or $80
.r1: ld [$c3a7],a
    ld de,$c38a
    jr Row
.r3: ld [$c3a7],a
    ld de,$c391
    jr Row

Column:                 ; b blocks from de, downwards
    ld a,[$c378]
    ld h,a
    ld a,[$c379]
    ld l,a
    ld a,e
    add a,b
    ldh [hEnd],a
    push hl
    push de
    ld bc,$1f
.a: ld a,[de]
    inc e
    ld [hl+],a
    inc a
    ld [hl],a
    inc a
    add hl,bc
    res 2,h
    ld [hl+],a
    inc a
    ld [hl],a
    add hl,bc
    res 2,h
    ldh a,[hEnd]
    cp e
    jr nz,.a
    pop de
    pop hl
    ld a,1
    ldh [VBK],a
    ld b,TAB
.b: ld a,[de]
    inc e
    ld c,a
    push de
    ld de,$1f
    ld a,[bc]
    ld [hl+],a
    inc c
    ld a,[bc]
    ld [hl],a
    inc c
    add hl,de
    res 2,h
    ld a,[bc]
    ld [hl+],a
    inc c
    ld a,[bc]
    ld [hl],a
    add hl,de
    res 2,h
    pop de
    ldh a,[hEnd]
    cp e
    jr nz,.b
    xor a
    ldh [VBK],a
    inc a
    ld [$c3a6],a
    ret

Row:                    ; 7 blocks from de, to the right
    ld a,[$c388]
    ld h,a
    ld a,[$c389]
    ld l,a
    ld a,e
    add a,7
    ldh [hEnd],a
    ld a,l
    and $e0
    ldh [hRow],a
    push hl
    push de
    ld bc,$1f
.a: ld a,[de]
    inc e
    push hl
    ld [hl+],a
    inc a
    ld [hl],a
    inc a
    add hl,bc
    res 2,h
    ld [hl+],a
    inc a
    ld [hl],a
    pop hl
    ld a,l
    add a,2
    and $1f
    ld l,a
    ldh a,[hRow]
    or l
    ld l,a
    ldh a,[hEnd]
    cp e
    jr nz,.a
    pop de
    pop hl
    ld a,1
    ldh [VBK],a
    ld b,TAB
.b: ld a,[de]
    inc e
    push de
    ld de,$1f
    push hl
    ld c,a
    ld a,[bc]
    ld [hl+],a
    inc c
    ld a,[bc]
    ld [hl],a
    inc c
    add hl,de
    res 2,h
    ld a,[bc]
    ld [hl+],a
    inc c
    ld a,[bc]
    ld [hl],a
    pop hl
    pop de
    ld a,l
    add a,2
    and $1f
    ld l,a
    ldh a,[hRow]
    or l
    ld l,a
    ldh a,[hEnd]
    cp e
    jr nz,.b
    xor a
    ldh [VBK],a
    inc a
    ld [$c3a6],a
    ret

TalkBox:                ; the box of a conversation opens or closes, one row per frame ($17cc)
    ld a,[$c462]
    cp 9
    ret z
    ld a,[$c460]
    bit 0,a
    jr nz,.open
    bit 1,a
    ret z
    call $1824
    ld d,7
.c: ld a,[bc]
    inc bc
    call Put
    call .right
    dec d
    jr nz,.c
    ld a,[$c462]
    inc a
    ld [$c462],a
    cp 9
    ret nz
    xor a
    ld [$c460],a
    ret
.open: call $1824
    ld a,7
.o: push af
    ld a,[hl]
    ld [bc],a
    inc bc
    ld a,[de]
    inc de
    call Put
    call .right
    pop af
    dec a
    jr nz,.o
    ld a,[$c462]
    inc a
    ld [$c462],a
    ret
.right: ld a,l
    swap a
    rrca
    add a,8
    rlca
    swap a
    ld l,a
    ret

Palettes:               ; when the scene or a palette register changed: upload all 64 colours
    ld hl,hLast
    ld b,0
    ldh a,[hScene]
    cp [hl]
    jr z,.1
    ld [hl],a
    inc b
.1: inc l
    ld a,[$c669]
    cp [hl]
    jr z,.2
    ld [hl],a
    inc b
.2: inc l
    ld a,[$c66a]
    cp [hl]
    jr z,.3
    ld [hl],a
    inc b
.3: inc l
    ld a,[$c66b]
    cp [hl]
    jr z,.4
    ld [hl],a
    inc b
    jr .5
.4: ld a,b
    and a
    ret z
.5: ldh a,[LY]          ; three lines are needed; if it is too late, next frame
    sub 144
    cp 6
    jr c,.6
    ld a,$ff
    ldh [hLast],a
    ret
.6: ldh a,[hScene]      ; background: BgPal + set*512 + level*64
    ld l,a
    ld h,hi(SceneSet)
    ld b,[hl]
    ld a,[$c669]
    ld l,a
    ld h,hi(LevelBg)
    ld a,[hl]           ; level*64 as h:l, h in bit 0, l in bits 6-7
    ld l,a
    and 1
    ld h,a
    ld a,l
    and $c0
    ld l,a
    ld a,b
    add a,a
    add a,hi(BgPal)
    add a,h
    ld h,a
    ld a,$80
    ldh [BCPS],a
    ld c,lo(BCPD)
rept 64
    ld a,[hl+]
    ld [c],a
endr
    ld a,$80            ; sprites: palette 6 follows OBP1, the others OBP0
    ldh [OCPS],a
    ld c,lo(OCPD)
    ld a,[$c66a]
    ld l,a
    ld h,hi(LevelOb0)
    ld b,48
    call .ob
    ld a,[$c66b]
    ld l,a
    ld h,hi(LevelOb1)
    ld b,8
    ld e,48
    call .ob1
    ld a,[$c66a]
    ld l,a
    ld h,hi(LevelOb0)
    ld b,8
    ld e,56
    jr .ob1
.ob: ld a,[hl]
    ld l,a
    and 1
    add a,hi(ObPal)
    ld h,a
    ld a,l
    and $c0
    ld l,a
    jr .cp
.ob1: ld a,[hl]
    ld l,a
    and 1
    add a,hi(ObPal)
    ld h,a
    ld a,l
    and $c0
    or e
    ld l,a
.cp: srl b
    srl b
.lp:
rept 4
    ld a,[hl+]
    ld [c],a
endr
    dec b
    jr nz,.lp
    ret

VBlankMono:             ; the original routine follows, moved here byte for byte
