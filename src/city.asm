; Bank 11, $6000: slopes before a wall (build 27). A slope or ramp that has a wall beside it shows that wall in its first tile, not a black corner
; (tools/redraw.py: slope_wall, ramp_wall). The burning city (scenes 0 and $22): tile $124, in the wall's palette 5. The fifth stage (4 and $64): tile $150, palette 3.

; After a tile set, screen off; called at the end of the masks' routine (src/mask.asm). The new tile is written over the original one in video bank 0, which was
; never shown (bank 1 has the block with the black corner), and gets its palette here: in the lists of bank 8 that would also reach the pages of the ending,
; which are loaded another way and have other tiles under these numbers.
City:
    ldh a,[hScene]
    ld hl,SlopeTiles
    ld de,$9240
    ld bc,$2405
    and a
    jr z,.c
    cp $22
    jr z,.c
    ld l,lo(SlopeTiles)+16
    ld d,$95
    ld e,0
    ld bc,$5003
    cp 4
    jr z,.c
    cp $64
    ret nz
.c: ld a,[hl+]
    ld [de],a
    inc e
    ld a,e
    and 15
    jr nz,.c
    ld a,2              ; the palette of that tile number
    ldh [SVBK],a
    ld l,b
    ld h,TAB
    ld [hl],c
    dec a
    ldh [SVBK],a
    ret

; Before every picture, from FrameWait (src/partner.asm). One slope of the city, block 29, 30 of its map, has the night beside it and no wall: its first tile
; takes the rock's palette and video bank 1, where the corner is black. The map in the video memory repeats after 16 blocks, so that block is always the
; cell $9b5c, and no other block that can stand there begins with tile $24. Not in the interrupt: what is done there is time taken from the game, and the
; fire of the windows comes late. Only while the video memory can be read (not in mode 3): from there on it stays open for 80 dots at least, enough for the write.
Night:
    ldh a,[hScene]
    and a
    jr z,.c
    cp $22
    ret nz
.c: ldh a,[STAT]
    and 2
    ret nz
    ld hl,$9b5c
    ld a,[hl]
    cp $24
    ret nz
    di                  ; the interrupt leaves video bank 0 selected. (It is on here: the halt that follows waits for it)
    ld a,1
    ldh [VBK],a
    ld [hl],$0a
    xor a
    ldh [VBK],a
    ei
    ret
