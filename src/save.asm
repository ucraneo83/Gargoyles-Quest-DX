; Bank 10: the autosave (battery RAM; not in the original). Every change of place passes 0:0570; all that outlives it lies in $da00-$daff (deeds),
; $dd00-$dd7f (ways back) and $df00-$df7f (place, life, items). It is kept whenever the new place is a town, a room or a map, that is on leaving
; a stage or a town, not on entering a stage and not after a defeat. CONTINUE on the title puts the memory back and goes on at 0:01e1, as the game
; itself does after the change of place. Two copies in turn ($a000, $a400) with number and sum: a save cut off leaves the one before.
; Copy: "GQ", 1, number, sum (2), at $10 the 512 bytes. Called through 0:0076 with the job in c; interrupts stay on ($c3c5 is this bank).
; The game goes on with the bank noted in $c3c5, so the one of before is put back (0:00ef does both), never this one.
Entry:
    ld a,c
    and a
    jr nz,.o
    ld a,b              ; the bank of before
    push af
    call Save
    pop af
    jp $00ef
.o: dec a
    jp z,Load
    dec a
    jp z,Draw
    jp Menu

Save:                   ; from 0:0570
    ld a,[$df06]        ; what stood there
    and 1
    ld [$df06],a
    ld a,[$df01]
    rrca
    ret nc              ; to a stage
    ld a,[$df33]
    and a
    ret nz              ; after a defeat
    ld a,$0a
    ld [$0000],a
    call Newest
    ld b,1
    and a
    ld h,$a0
    jr z,.w
    ld h,a
    ld l,3
    ld b,[hl]
    inc b
    ld a,h
    xor 4
    ld h,a
.w: ld l,0              ; no longer valid while it is written
    ld [hl],l
    ld l,3
    ld [hl],b
    push hl
    ld a,b
    add a,$5a
    ld c,a              ; bc = sum
    ld b,0
    ld l,$10
    ld de,$da00
    call Keep
    ld de,$dd00
    call Keep
    ld de,$df00
    call Keep
    pop hl
    inc l
    ld [hl],c
    inc l
    ld [hl],b
    ld l,2
    ld a,1
    ld [hl-],a
    ld a,$51
    ld [hl-],a
    ld a,$47
    ld [hl],a
Off:
    xor a
    ld [$0000],a
    ret
Keep:                   ; $da00: 256 bytes, the others 128
.k:
    ld a,[de]
    inc e
    ld [hl+],a
    add a,c
    ld c,a
    jr nc,.n
    inc b
.n: ld a,e
    and a
    ret z
    cp $80
    jr nz,.k
    ld a,d
    cp $da
    jr z,.k
    ret

Valid:                  ; h = copy; z if it is whole
    ld l,0
    ld a,[hl+]
    cp $47
    ret nz
    ld a,[hl+]
    cp $51
    ret nz
    ld a,[hl+]
    cp 1
    ret nz
    ld a,[hl+]
    add a,$5a
    ld e,a
    ld d,0
    ld a,[hl+]
    ld c,a
    ld b,[hl]
    push bc
    ld l,$10
    ld bc,$0002
.l: ld a,[hl+]
    add a,e
    ld e,a
    jr nc,.n
    inc d
.n: dec b
    jr nz,.l
    dec c
    jr nz,.l
    pop bc
    ld a,e
    cp c
    ret nz
    ld a,d
    cp b
    ret

Newest:                 ; a = the copy to go on from ($a0, $a4), 0: none. Battery RAM is on
    ld h,$a0
    call Valid
    ld a,0
    jr nz,.a
    ld a,$a0
.a: push af
    ld h,$a4
    call Valid
    jr z,.b
    pop af
    ret
.b: pop af
    and a
    ld a,$a4
    ret z
    ld a,[$a003]
    ld b,a
    ld a,[$a403]
    sub b
    bit 7,a
    ld a,$a4
    ret z
    ld a,$a0
    ret

Any:                    ; a = 0: no save
    ld a,$0a
    ld [$0000],a
    call Newest
    push af
    call Off
    pop af
    ret

Load:                   ; from 0:01de: a password was right, or CONTINUE
    ld a,[$c7c0]
    bit 1,a
    jr nz,.go
    ld hl,$25ff         ; the password's own way, in the title's bank as in the original
    push hl
    ld a,2
    jp $00ef
.go:
    ld a,$0a
    ld [$0000],a
    call Newest
    ld h,a
    ld l,$10
    ld de,$da00
    call .copy
    ld de,$dd00
    call .copy
    ld de,$df00
    call .copy
    ld a,$81            ; a town, room or map, and its music from the start
    ld [$df01],a
    xor a
    ld [$df09],a
    call Off
    ld a,2
    jp $00ef
.copy:
    ld a,[hl+]
    ld [de],a
    inc e
    ld a,e
    and a
    ret z
    cp $80
    jr nz,.copy
    ld a,d
    cp $da
    jr z,.copy
    ret

Draw:                   ; from 2:4051, screen off: the fill that stood there; then, if there is a save, CONTINUE below START and PASSWORD
    push de
    ld bc,$02c0
    ld a,$c0
    call $0bae
    call Any
    and a
    jr z,.x
    ld a,3
    ld [$c7c0],a
    ld hl,Text
    ld de,$99c6
    ld c,8
    call .c
    ld hl,U             ; the letter the title's writing lacks but for the narrow one of U.S.A.
    ld de,$8af0
    ld c,16
    call .c
    ldh a,[hCGB]
    and a
    jr z,.x
    ld a,2
    ldh [SVBK],a
    ld a,[$d18d]
    ld [$d1af],a
    ld a,1
    ldh [SVBK],a
.x: pop de
    ret
.c: ld a,[hl+]
    ld [de],a
    inc de
    dec c
    jr nz,.c
    ret

Menu:                   ; from 2:40dc, every picture. START and PASSWORD in one row (wish of the user), CONTINUE below them. $c7c0: 0 START, 1 PASSWORD, 3 CONTINUE
    ld a,[$c262]
    and $f4
    jr z,.cur
    push af
    call Any
    pop bc
    and a
    ld a,[$c7c0]
    jr z,.flip          ; no save: any arrow or SELECT changes between the two
    bit 2,b
    jr nz,.sel
    ld c,a
    ld a,b
    and $30
    jr z,.vert
    ld a,c              ; left, right
    cp 3
    jr nz,.flip
    ld a,0
    bit 4,b
    jr z,.set
    inc a
    jr .set
.vert:                  ; up, down
    ld a,c
    cp 3
    ld a,0
    jr z,.set
    ld a,3
    jr .set
.sel:
    inc a
    cp 2
    jr nz,.and
    inc a
.and:
    and 3
    jr .set
.flip:
    xor 1
.set:
    ld [$c7c0],a
.cur:
    ld a,[$c7c0]
    ld de,$7010         ; the arrow: y, x
    and a
    jr z,.put
    ld e,$58
    dec a
    jr z,.put
    ld de,$8030
.put:
    ld hl,$c000
    ld [hl],d
    inc l
    ld [hl],e
    ret
