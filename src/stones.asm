; Bank 8, in the gap behind the table of scenes: a stone that falls out of a bridge keeps the two greys it had in the bridge (it was light grey
; and white: wish of the user, 2026-12-30). The stones are sprites and follow OBP1; sprite palette 6 does so too and belongs to the bosses,
; of whom none is in the three scenes with bridges: there it gets the greys, colours 2 and 3. After Palettes, before Wing, in the four pictures of
; eight in which the fire of the windows is not written (src/fire.asm): done in all, it left the fire no time while READY stands, and a quarter
; of every window stayed empty. No look at the line: a write that comes too late is lost, and made again four pictures later.
Stones:
    ldh a,[hScene]
    and a               ; $00: the first stage
    jr z,.y
    sub $0d             ; $0d, $0e: the roads with bridges
    cp 2
    jr nc,.n
.y: ld a,[$c26a]
    bit 2,a
    jr z,.n
    ld a,[$c66b]
    ld l,a
    ld h,hi(LevelOb1)
    ld a,[hl]           ; step of the fade * 64
    ld b,a
    and $3f
    jr nz,.n
    ld a,b
    swap a              ; 4 * step
    add a,lo(StonePal)
    ld l,a
    ld h,hi(StonePal)
    ld a,$b4            ; colours 2 and 3 of palette 6
    ldh [OCPS],a
    ld b,4
.p: ld a,[hl+]
    ldh [OCPD],a
    dec b
    jr nz,.p
.n: jp Wing
