# Gargoyle's Quest DX - testing guide

Build 2, CRC32 8F13EB0D, 2026-12-23. File: `gargoyles-quest-dx.gbc`.

The 1990 Game Boy game in colour for the Game Boy Color, with the palettes of its NES sequel. Only the colours are new: levels, music, controls, difficulty and passwords are the original's.

## How to run it
Any Game Boy Color emulator (or a flash cartridge). If the picture is grey, the emulator is in Game Boy mode: set it to Game Boy Color or automatic.

The game has no battery save. Use its passwords or the emulator's save states. Save states of another build may show old colours until the next screen loads.

## New in build 2
- Firebrand's arms, hands and face are red in every pose; only the wings are blue.
- His fireballs are red at every level.
- The burning windows (first and sixth stage) have fire colours.
- Castles and statues on the map are solid stone, with a dark door.
- The big doors of the third stage are darker.

## What to look for
1. A block, enemy or person whose colour does not fit the place.
2. One character in two colours that do not belong together. Firebrand is meant to be red with blue wings.
3. Bosses, above all the later ones and the last one (Breager).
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
| Mesen, opening and first stage | same colours |
| On a grey Game Boy, against the original | same, but for shifts of one or two frames now and then |

## Not checked
- A real Game Boy Color.
- A complete play from start to end.
- The last boss and several later bosses in action.
- Sprite colours were reviewed by eye on sheets, not by an automatic test.
