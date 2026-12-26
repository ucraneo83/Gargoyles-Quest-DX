; Bank 8, behind the lists: palettes that depend on the place. Some spikes hang before an open sky, others of the same tile are in the dark.
; The spike blocks listed in Places take a borrowed palette while they are on the screen (one whose own tiles cannot be there), which
; gets the colours of the list, at the level of the fade. Bit 1 of hCGB: a palette is borrowed.
Over:                   ; the spikes first, they need the most time
    call Spikes
    call Wing
    call Letters
    call Ink
    call Lava
    jp Cast

Spikes:
    call Palettes
    ldh a,[hScene]
    ld hl,Places
.s: cp [hl]             ; first scene, count of scenes, address of the list; $ff ends
    jp c,.none
    inc hl
    ld b,a
    ld a,[hl+]          ; last scene
    cp b
    ld a,b
    jr nc,.found
    inc hl
    inc hl
    jr .s
.found:
    ldh a,[LY]
    sub 144             ; up to eleven blocks take almost four lines: only with time to spare, else in the next frame
    cp 3
    jp nc,.late
    ld a,[hl+]
    ld h,[hl]
    ld l,a
    ld a,2
    ldh [SVBK],a
    ld a,[$c364]        ; b, c: first block column and row on the screen
    and $f0
    ld b,a
    ld a,[$c365]
    and $0f
    or b
    swap a
    ld b,a
    ld a,[$c362]
    and $f0
    ld c,a
    ld a,[$c363]
    and $0f
    or c
    swap a
    ld c,a
    ld a,[hl+]          ; below this row the owner of the palette may be seen
    cp c
    ld a,[hl+]
    ld e,a              ; the borrowed palette
    ld a,[hl+]
    ld d,a              ; the spikes' own
    jr c,.own
    push hl
    call Level
    pop hl
    jr nc,.go
.own:
    ld e,d
    xor a
.go:
    ld d,a
    ld a,e
    ldh [hEnd],a
    ld e,d
    ld d,0
    push hl             ; colours: eight bytes for each level of a fade
    add hl,de
    pop de
    push hl
    ld hl,32
    add hl,de
    xor a
    ldh [hRow],a
.r: ld a,[hl+]          ; row, column, width, mask of columns
    cp $ff
    jr z,.end
    sub c
    cp 9
    jr c,.y
    inc hl
    inc hl
    inc hl
    jr .r
.y: ld a,[hl+]
    ld d,a              ; column
    ld a,[hl+]
    ld e,a              ; width
    ld a,d
    sub b
    add a,e
    dec a
    and [hl]
    inc hl
    sub e               ; visible: -width...9 (widths up to 12)
    add a,12
    cp 22
    jr nc,.r
    or $80
    ldh [hRow],a
    push hl
    push bc
    dec hl
    dec hl
    dec hl
    dec hl
    ld a,[hl]           ; address of the first cell: $9800 + (row&15)*64 + (column&15)*2
    ld b,e
    and $0f
    rrca
    rrca
    ld h,a
    and $c0
    ld l,a
    ld a,h
    and 3
    or $98
    ld h,a
    ld a,d
    and $0f
    add a,a
    or l
    ld l,a
.b: ld e,[hl]           ; only where the spikes are
    ld d,TAB
    ld a,[de]
    and 7
    cp 5
    jr nz,.n
    ld a,1
    ldh [VBK],a
    ldh a,[hEnd]
    ld [hl+],a
    ld [hl],a
    set 5,l
    ld [hl-],a
    ld [hl],a
    res 5,l
    xor a
    ldh [VBK],a
.n: ld a,l
    and $c0
    ld e,a
    ld a,l
    add a,2
    and $1f
    or e
    ld l,a
    dec b
    jr nz,.b
    pop bc
    pop hl
    jr .r
.end:
    pop hl
    ld a,1
    ldh [SVBK],a
    ldh a,[hRow]
    and a
    jr z,.back
    ldh a,[hEnd]
    and 7
    cp 5
    jr z,.back
.put:
    add a,a
    add a,a
    add a,a
    or $80
    ldh [BCPS],a
    ld b,8
.p: ld a,[hl+]
    ldh [BCPD],a
    dec b
    jr nz,.p
    ld a,3
    ldh [hCGB],a
    ret
.back:
    ldh a,[hCGB]        ; give it back: all palettes again
    cp 3
    ret nz
    ld a,$ff
    ldh [hLast],a
.none:
    ld a,1
    ldh [hCGB],a
    ret
.late:                  ; no time for the blocks, but in a fade all palettes were just written, the borrowed one with its owner's colours
    cp 9
    ret nc
    ldh a,[hCGB]
    cp 3
    ret nz
    ld a,[hl+]
    ld h,[hl]
    ld l,a
    inc hl
    ld a,[hl+]
    and 7
    ldh [hEnd],a
    inc hl
    push hl
    call Level
    pop hl
    ret c
    ld e,a
    ld d,0
    add hl,de
    ldh a,[hEnd]
    jr .put

Level:                  ; a = 8 * step of the fade (0-3); carry: another change of colours
    ld a,[$c669]
    ld l,a
    ld h,hi(LevelBg)
    ld a,[hl]
    ld l,a
    and $3f
    scf
    ret nz
    ld a,l
    rrca
    rrca
    rrca
    and $18
    ret
