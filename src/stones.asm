; Bank 8, in the gap behind the table of scenes: a stone that falls out of a bridge keeps the two greys it had in the bridge (it was light grey
; and white: wish of the user, 2026-12-30). The stones are sprites and follow OBP1; sprite palette 6 does so too and belongs to the bosses,
; of whom none is in the scenes with bridges (the first stage and the roads): there it gets the greys, colours 2 and 3. After Palettes, before Wing,
; in the four pictures of eight in which the fire of the windows is not written (src/fire.asm): done in all, it left the fire no time while READY
; stands, and a quarter of every window stayed empty. No look at the line: a write that comes too late is lost, and made again four pictures later.
; Not during a fade: the 56 bytes of this gap have no room for its steps, and the stones are then as pale as the bosses' palette.
Stones:
    ldh a,[hScene]
    and a
    jr nz,.r
    ld a,[$df02]        ; scene $00 is the first stage, and the city of the ending, where a boss lies: there the stage is another
    and a
    jr z,.y
.n: jp Wing
.r: ld l,a              ; the roads ($06, $07, $0a, $0b, $0d, $0e): their set of palettes
    ld h,hi(SceneSet)
    ld a,[hl]
    cp ROADS
    jr nz,.n
.y: ld a,[$c26a]
    bit 2,a
    jr z,.n
    ld a,[$c66b]
    ld l,a
    ld h,hi(LevelOb1)
    ld a,[hl]
    and a
    jr nz,.n
    ld hl,StonePal
    ld a,$b4            ; colours 2 and 3 of palette 6
    ldh [OCPS],a
    ld b,4
.p: ld a,[hl+]
    ldh [OCPD],a
    dec b
    jr nz,.p
    jr .n
