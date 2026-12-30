; Bank 11, behind src/city.asm: Firebrand's tiles that have other dots in other poses (tools/redraw.py: DRAW, ALT; tools/hero_red.py).
; Nine of his tiles are part of several poses, and the light line that is taken off him lies elsewhere in each. Another tile of the pose, on the screen too,
; tells which drawing is the right one; these drawings wait in video bank 1 under spare numbers, or are the ROM's own tile in bank 0. Before every picture the
; sprite gets that number and bank in the game's list; after the picture the game's own number is put back, so that the game finds its list as it made it.
; PoseTab: one byte for each tile number: low half the bit of a tile that tells the pose, high half 1-9 for the nine tiles. PoseIdx: where the list of each of the
; nine begins in PoseList: bit of the second tile, number, palette with the bank's bit; 0 ends. The first that fits is taken.
; What was changed is noted in WRAM bank 2: $d2c0 + number of the sprite = the game's tile, $d2e8 = something is noted.
Pose:
    ld a,[$c006]        ; the moving end of the wing bar: a black and a filled tile of video bank 1 (until build 27 in FrameWait)
    sub $c9
    jr nz,.y
    ld a,9
    ld [$c003],a
    ld [$c007],a
.y: ld hl,$c000         ; which of his tiles are on the screen: all bits together in c
    ld d,hi(PoseTab)
    ld bc,$2800
.a: ld a,[hl+]
    inc l
    dec a
    cp 159              ; lines 1 to 159
    jr nc,.n
    ld a,[hl+]
    ld e,a
    ld a,[hl+]
    and $0f
    cp 9                ; red, video bank 1: his. In towns and on the maps these numbers are other things
    jr nz,.m
    ld a,[de]
    or c
    ld c,a
    jr .m
.n: inc l
    inc l
.m: dec b
    jr nz,.a
    ld a,c
    and $f0
    ret z               ; none of the nine
    ld a,2
    ldh [SVBK],a
    ld hl,$c002
    ld b,40
.b: ld e,[hl]
    ld d,hi(PoseTab)
    ld a,[de]
    swap a
    and $0f
    jr z,.k
    ld e,a
    inc l
    ld a,[hl-]
    and $0f
    cp 9
    jr nz,.k
    ld a,e
    add a,lo(PoseIdx)-1
    ld e,a
    ld d,hi(PoseIdx)
    ld a,[de]
    add a,lo(PoseList)
    ld e,a
.r: ld a,[de]
    and a
    jr z,.k
    inc e
    and c
    jr nz,.f
    inc e
    inc e
    jr .r
.f: push de
    ld a,l              ; note the game's tile
    rrca
    rrca
    and $3f
    add a,$c0
    ld e,a
    ld d,$d2
    ld a,[hl]
    ld [de],a
    ld a,1
    ld [$d2e8],a
    pop de
    ld a,[de]           ; the number for this picture
    ld [hl+],a
    inc e
    ld a,[de]           ; its palette, with the bank's bit
    ld e,a
    ld a,[hl]
    and $f0
    or e
    ld [hl-],a
.k: ld a,l
    add a,4
    ld l,a
    dec b
    jr nz,.b
    ld a,1
    ldh [SVBK],a
    ret

Back:                   ; after the picture: the game's own numbers again. Keeps all registers but a
    push hl
    push de
    push bc
    ld a,2
    ldh [SVBK],a
    ld hl,$d2e8
    ld a,[hl]
    and a
    jr z,.e
    xor a
    ld [hl],a
    ld l,$c0
    ld de,$c002
    ld b,40
.r: ld a,[hl]
    and a
    jr z,.n
    ld [de],a
    xor a
    ld [hl],a
    inc e
    ld a,[de]
    and $f0
    or 9
    ld [de],a
    dec e
.n: inc l
    ld a,e
    add a,4
    ld e,a
    dec b
    jr nz,.r
.e: ld a,1
    ldh [SVBK],a
    pop bc
    pop de
    pop hl
    ret
