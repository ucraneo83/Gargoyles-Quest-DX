; Bank 11, $4e00: called by FrameWait (bank 0) before every picture and, with the carry set, after it; colour machine only.
; Until build 27 this file added a second sprite for the wing behind his arm (blue wings); since build 28 he is red all over, as in the original.
Frame11:
    jp c,Back           ; src/pose.asm
    call Count
    call Night          ; src/city.asm
    jp Pose             ; src/pose.asm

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
