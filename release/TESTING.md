# Gargoyle's Quest DX - testing guide

Build 3, CRC32 2BB89A2B, 2026-12-23. File: `gargoyles-quest-dx.gbc`.

The 1990 Game Boy game in colour for the Game Boy Color, with the palettes of its NES sequel. Only the colours are new: levels, music, controls, difficulty and passwords are the original's.

## How to run it
Any Game Boy Color emulator (or a flash cartridge). If the picture is grey, the emulator is in Game Boy mode: set it to Game Boy Color or automatic.

The game has no battery save. Use its passwords or the emulator's save states. Save states of another build may show old colours until the next screen loads.

## New in build 3
Every boss was watched in its own room, and each now has one colour in every pose:
- Last boss (Breager): head and arms gold like his body (they were purple).
- Seated king: head and arms gold like his body (they were red).
- Elephant boss: its long arm stays purple when it strikes (it turned yellow).
- Winged gold boss: no more green feet.
- Flying boss: blue in every pose (it changed between blue, red and pink).
- Digging boss: its cap is green like the rest.
- The octopus and the pod that opens are one colour too.

## What to look for
1. A block, enemy or person whose colour does not fit the place.
2. One character in two colours that do not belong together. Firebrand is meant to be red with blue wings.
3. Bosses while they are hit, die or change attack.
4. Wrong colours for a moment when an area scrolls in, a door opens or a conversation box closes.
5. Text or status bar that is hard to read.
6. Anything that plays differently from the original.

Useful report: a screenshot, the place (or the password), and what you did just before.

## Decisions to give an opinion on
- Skies are dark and text is white on black, as in the sequel. The original has white skies.
- Changes of screen still fade to white, as in the original.

## Checked by machine
| Check | Result |
|---|---|
| 82 scenes entered directly, random play: palette of every visible background cell | no wrong cell |
| The same scenes: video writes at a time a real console forbids | none |
| Natural play from power-on: opening, first stage and back to the village, 4 random players each build | no wrong cell, no forbidden write |
| Firebrand and all four shot levels, 12,700 sprites in play | no blue outside the wings |
| Flight past every enemy of 13 stages and every arena: poses with mixed colours (145 poses) | none; build 2 has 10 |
| The same flight, last boss room included: 9,105 screens of background | no wrong cell |
| Mesen (build 2), opening and first stage | same colours |
| On a grey Game Boy, against the original | same, but for shifts of one or two frames now and then |

## Not checked
- A real Game Boy Color.
- A complete play from start to end.
- Fights to the end: the bosses were watched attacking, not all of them dying.
- Five object types (01, 02, 04, 14, 34) were not met on the flight. Placed by hand, 01 and 14 look right and the other three draw almost nothing.
