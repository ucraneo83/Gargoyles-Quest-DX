; Bank 11, $4e00: called by FrameWait (bank 0) before every picture, colour machine only.
; An eight by eight tile has three colours: where Firebrand's arm and his folded wing share one, the arm needs black and two reds, the wing blue. So the arm's tile has the reds and
; nothing where the wing is, and a second sprite in the same place, the last in the list, has the wing (tools/redraw.py, PARTNER). Some pages (the
; ending's story) make their list only once: so what was added is remembered in WRAM bank 2, $d2b4-$d2bf, and taken away first, if it is still there.
Frame11:
    call Count
    call Night          ; src/city.asm
    ld a,2
    ldh [SVBK],a
    ld hl,$c094         ; the last three places
    ld de,$d2b4
    ld b,3
.r: ld a,[de]
    cp [hl]
    jr nz,.k
    inc e
    inc l
    ld a,[de]
    cp [hl]
    jr nz,.k
    inc e
    inc l
    ld a,[de]
    cp [hl]
    jr nz,.k
    dec l
    dec l
    ld [hl],$f0
.k: ld a,e
    and $fc
    ld e,a
    ld a,$ff
    ld [de],a
    ld a,e
    add a,4
    ld e,a
    ld a,l
    or 3
    inc a
    ld l,a
    dec b
    jr nz,.r
    ld hl,$c002
    ld d,hi(Partner)
    ld bc,$289c         ; 40 sprites; the partners come from the list's end downwards, three at most
.l: ld a,[hl+]
    ld e,a
    ld a,[de]
    and a
    jr nz,.p
.n: inc l
    inc l
    inc l
    dec b
    jr nz,.l
.e: ld a,1
    ldh [SVBK],a
    ret
.p: ld e,a
    ld a,[hl]
    and $0f
    cp 9                ; his: red, video bank 1. On maps and in towns these numbers are other things
    jr nz,.n
    ld a,c
    cp $94
    jr c,.e
    push hl
    push bc
    dec l
    dec l
    dec l
    ld b,$c0
    ld a,[bc]           ; a free place?
    cp $a0
    jr c,.x
    ld a,[hl+]
    call .w
    ld a,[hl+]
    call .w
    ld a,e
    call .w
    inc l
    ld a,[hl]
    or $0f              ; the wings' palette, turned as the arm is
    ld [bc],a
.x: pop bc
    ld a,c
    sub 4
    ld c,a
    pop hl
    jr .n
.w: ld [bc],a           ; to the list, and remembered 20 further in $d2
    ld b,$d2
    set 5,c
    ld [bc],a
    res 5,c
    ld b,$c0
    inc c
    ret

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
