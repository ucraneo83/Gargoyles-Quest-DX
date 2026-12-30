; Code in bank 0, in the room of the old interrupt body ($09c2-$0b0f), which moved to bank 8.
hCGB   = $ff8a          ; 1 on a Game Boy Color
hScene = $ff8b          ; tile set in use (index of the table at $19a6; +$60 for the one at $1ca5)
hLast  = $ff8c          ; last uploaded palette state: scene, BGP, OBP0, OBP1
hSrc   = $ff90          ; class table address of the tile chunk waiting in $c770
hSweep = $ff92          ; map rows still to refresh after streamed tiles
hEnd   = $ff93
hRow   = $ff94
hBusy  = $ff95          ; not 0: a screen line has more than ten sprites
TAO    = $d0            ; WRAM bank 2: palette of each sprite tile
TAB    = $d1            ; WRAM bank 2: palette of each background tile number
CLH    = $58            ; bank 8: class of every tile of banks 6 and 7

VBlankIn:               ; from $09bb, registers are pushed
    ldh a,[hCGB]
    and a
    jr z,.d
    ldh a,[SVBK]
    push af
    ld a,1
    ldh [SVBK],a
.d: ld a,[$c267]
    and a
    jr nz,.t
    ld a,8
    ld [$3000],a
    call $4000
.t: jp $0b10

VBlankOut:              ; from $0b26
    ldh a,[hCGB]
    and a
    jr z,.d
    pop af
    ldh [SVBK],a
.d: ld a,[$c3c5]
    ld [$3000],a
    pop hl
    pop de
    pop bc
    pop af
    reti

Boot:                   ; a = $11 on a Game Boy Color
    ld b,a
    ld a,8
    ld [$3000],a
    call $4003
    jp $0150

FrameWait:              ; before the halt of $0090: give the sprites their palettes
    ldh a,[hCGB]
    and a
    jr z,.x
    push hl
    push de
    push bc
    ld a,2
    ldh [SVBK],a
    ld hl,$c002
    ld d,TAO
    ld b,40
.l: ld a,[hl+]
    ld e,a
    ld a,[de]
    ld c,a
    ld a,[hl]
    and $f0
    or c
    ld [hl+],a
    inc l
    inc l
    dec b
    jr nz,.l
    ld a,1
    ldh [SVBK],a
    call .far           ; bank 11 before the picture, carry clear: src/partner.asm, and the wing bar's end (src/pose.asm)
    pop bc
    pop de
    pop hl
.x: xor a
    ld [$c267],a
    halt
    ldh a,[hCGB]
    and a
    ret z
    scf                 ; and after it, carry set: the list of sprites as the game made it
    call .far
    xor a
    ret
.far:
    ld a,[$c3c5]        ; (the interrupt restores the bank of $c3c5)
    push af
    ld a,11
    ld [$c3c5],a
    ld [$3000],a
    call $4e00
    pop af
    ld [$c3c5],a
    ld [$3000],a
    ret

DrawOrder:              ; from 2:$69c4. The game draws its characters from first to last and from last to first in turns of four pictures, so that
    ldh a,[hCGB]        ; those the console drops on a full line take turns. In colour that order also says who is in front, and every
    and a               ; pair that overlaps would blink: one order, but for full lines. Returns a and z
    jr z,.o
    ldh a,[hBusy]
    and a
    ret z
.o: ld a,[$c26a]
    and $04
    ret

SetScene:               ; from $195b: hl = table of tile sets
    ld a,l
    cp $a5
    ld a,[$df00]
    ld b,a
    jr nz,.x
    add a,$60
.x: ldh [hScene],a
    ld a,b
    jp $195e

ChunkDone:              ; from $1988: a chunk of tiles was loaded; its entry ends at the pushed hl
    pop hl
    push hl
    ld bc,$fffc
    add hl,bc
    ld a,[hl]           ; its bank stays selected afterwards, as in the original
    and $0f
    push af
    pop bc
    pop hl
    push hl
    push bc
    ld a,8
    ld [$3000],a
    call $4006
    pop af
    ld [$3000],a
    pop hl
    jp $1965

FontIn:                 ; from $198b
    ld a,8
    ld [$3000],a
    call $4009
    ld hl,$8c00
    jp $198e

StreamSrc:              ; from $1ff0: hl = rom address of the next streamed tiles, bank in $c7b1
    ld a,l
    swap a
    and $0f
    ld c,a
    ld a,h
    swap a
    ld b,a
    and $f0
    or c
    ldh [hSrc],a
    ld a,b
    and 3
    ld c,a
    ld a,[$c7b1]
    and 1
    add a,a
    add a,a
    add a,c
    add a,CLH
    ldh [hSrc+1],a
    ld a,[$c7b1]
    ld [$3000],a
    ret

LcdOn:                  ; instead of ldh [LCDC],a: colour both maps while the screen is still off
    push af
    ldh a,[hCGB]
    and a
    jr z,.x
    ldh a,[LCDC]
    rlca
    jr c,.x
    xor a
    ldh [hSweep],a
    push hl
    push de
    push bc
    ld a,2
    ldh [SVBK],a
    ld hl,$9800
    ld d,TAB
.l: ld e,[hl]
    bit 7,e
    jr nz,.n
    ld a,h              ; blank spaces of the window
    cp $9c
    ld a,0
    jr nc,.p
.n: ld a,[de]
.p: ld c,a
    ld a,1
    ldh [VBK],a
    ld [hl],c
    xor a
    ldh [VBK],a
    inc hl
    ld a,h
    cp $a0
    jr nz,.l
    ld a,1
    ldh [SVBK],a
    pop bc
    pop de
    pop hl
.x: pop af
    ldh [LCDC],a
    ret

MaskCall:               ; the routine of bank 11 (src/mask.asm); it puts the bank back itself
    ld a,[$c3c5]
    push af
    ld a,11
    call $00ef
    jp $4000
