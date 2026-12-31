# Gargoyle's Quest DX
Colour version of Gargoyle's Quest (GB) with the palettes of Gargoyle's Quest II (NES). No ROMs in here.

## AI disclosure

What this project adds was written with Claude, an AI model from Anthropic, under the maintainer's supervision.

## How to play
You need your own copy of the original game. This repository only has the patch.

1. Get the patch, `gargoyles-quest-dx.ips`, from the [latest release](https://github.com/ucraneo83/Gargoyles-Quest-DX/releases/latest).
2. Check your ROM: "Gargoyle's Quest (USA, Europe)", 131,072 bytes, CRC32 `0030E61F`, MD5 `63e3f5f4b90f17bdf6d2f2aed515e248`. Other versions will not work.
3. Apply the patch with any IPS patcher and save the result as `Gargoyle's Quest DX.gbc`. It must be 262,144 bytes, CRC32 `F53FB075` (build 28).
4. Open it in a Game Boy Color emulator. On an original (grey) Game Boy it shows the original shades. It has not been tried on a real Game Boy Color yet.

The game saves by itself when you leave a stage, a town, a room or a battle on the map; CONTINUE then appears on the title screen. There is one save, and a new game replaces it the first time it saves. In RetroArch use "Close Content" before you quit, or the save may not be written.

What changed, and the list of builds: [release/README.txt](release/README.txt).

## For developers

`roms/gq1.gb` (MD5 63e3f5f4b90f17bdf6d2f2aed515e248) -> `python3 tools/build.py build/gargoyles-quest-dx.gbc` -> `python3 tools/kit.py`

- `src/bank0.asm`, `src/bank8.asm`: the engine. Every 16-byte tile of ROM banks 6-7 has a palette class; when a tile is
  loaded or streamed its class goes to WRAM bank 2 ($D000 sprites, $D100 background); map writes and sprites look it up.
- `tools/colors.py`: all art decisions (classes by ROM address, palettes as NES colour numbers, sprite palettes).
- `tools/gqmap.py`, `cmaps.py`: level decoder and whole levels in colour. `charsheet.py`: all characters.
- `core/`: fast GB/GBC core for tests (`g++ -O2 -shared -fPIC -w -o core/gbcore.so core/gb.cpp`); it records illegal video writes. Corrected on 2026-12-29: an interrupt comes one instruction after `EI`, not two (found by the Gargoyle's Quest ReComp project).
- `test/all.sh rom steps`: colour invariants and mono equivalence in every scene. `test/t_flow.py`: natural play. `test/mesen.lua`: cross-check.
- `test/t_foes.py`: flies past every enemy and through every arena; fails when a pose mixes palettes. `tools/bossparts.py`: every boss pose. `test/route.py`: route finder.
- `test/t_death.py`: kills every boss, beside the original. `test/t_pages.py`: story and ending. `test/t_swap.py`: tiles that differ by stage.
- `src/places.asm` + `PLACES` in `tools/colors.py`: spike blocks before an open sky borrow a palette while on the screen; on the maps the same lists give single blocks another palette of the set (stones on grass, the trees round the first town's well). `test/t_sky.py` checks them.
- `src/city.asm` (bank 11) + `slope_wall`, `ramp_wall` in `tools/redraw.py`: a slope that has a wall beside it shows that wall in its first tile. `test/t_behind.py` checks every dot.
- `src/fire.asm` + `FLAMES` in `tools/redraw.py`: the moving fire in the windows. `test/t_fire.py` checks it.
- `tools/hero_red.py`, `DRAW`, `HERO`, `ALT` in `tools/redraw.py`: Firebrand in his three reds without the light line round him (since build 28; until build 27 his wings were blue lines on black). The table says which dots of each tile change against the ROM; it was made by the native version of the game (Firebrand ReComp) from this project's outline. Tiles drawn again are written to video bank 1 at the start (bank 9). `test/t_red.py` checks every tile of every pose, from the rom and in play; `test/t_cling.py` the poses on a wall.
- `src/pose.asm` (bank 11): nine of his tiles have other dots in other poses. Before each picture the sprite gets the number of the right drawing (spare numbers of video bank 1), after it the game's own number again; `FrameWait` in `src/bank0.asm` calls bank 11 before and after the halt.
- `DrawOrder` in `src/bank0.asm`, `Count` in `src/bank8.asm`: one drawing order for the characters unless a line has more than ten sprites. `test/t_order.py` measures who trades places, `test/t_flick.py`, `test/t_rare.py` (stages) and `test/t_town.py` (towns, rooms, world map) look for flicker of any kind. `test/t_trans.py` films every change of screen, `test/t_fade.py` the fades with spikes before the sky, `test/t_title.py` the opening, title, password entry, defeat and the real ending (0:3466), `test/t_letters.py` READY and GAME OVER (`src/letters.asm`).
- `src/cast.asm`: the scenes of the ending are loaded by lists of graphics, not as stages; the list tells the tile set.
- `src/ink.asm`: white ink for black sprites on black boxes (maps, password screen). `test/t_ink.py` finds what cannot be seen in colour, `test/t_talk.py` talks to everybody, `test/t_pass.py` makes passwords and types them, `test/t_shots.py` tries the four shots on the scenery.
- `src/wing.asm`: the end of the lightning in the ending. (It also sets the lighter wing colour of the burning city in sprite palette 7, which nothing of his uses since build 28.)
- `src/save.asm` (bank 10): the autosave, hooked at the change of place `0:0570`, and the title menu. `test/t_save.py`, `test/t_save2.py` (random play, every save continued on a second machine), `test/t_save3.py` (after every boss), `test/t_save4.py` (from the last boss to THE END), `test/t_save5.py` (the end of every stage), `test/mesen_save.lua`.
- `src/mask.asm` (bank 11), `tools/fringe.py`, `tools/fringe.txt`: the light line round the characters is taken off their tiles as they are loaded, in colour only. `test/t_fringe.py` flies past everybody (and records the poses `fringe.py` works from); `test/t_people.py`: one person, one colour. `test/t_endboss.py`: the bosses of the third and fourth stage, who come by code of their own.
- `SMALL` in `tools/redraw.py`: the small Firebrand of the pause panel, a new picture written by `src/mask.asm` as his tiles are loaded. `test/t_small.py` checks it dot by dot in every stage.
- `src/strip.asm`: the cave with the sinking sand (stages 8 and 9 inside the game) shares its tile set with the tower; the empty tile that is the tower's sky is black there. `test/t_sand.py`. `test/t_credits.py`: the names in the ending are letters, and the original's.
- `test/t_wall.py`: nothing that can be passed through wears the colours of solid ground, but for windows, doors, gates and the like. `test/t_spots.py`: holes, gravestones, stones and craters have the ground colour of what is around them. `test/t_face.py`: the gargoyle of the title.
- `test/t_walk.py`: the same on the world map while walking; the game loads that map under 25 numbers.
- START and PASSWORD ask first when there is an autosave: `Ask` in `src/save.asm`, `test/t_warn.py`.
- The fourth table of a level holds what each quarter of a block does (0 open, 1 solid, 2 and 3 slopes, 7 and 11 spikes): `test/t_slopes.py` compares it with the colours.
- Ground that costs two points of life is lava: palette 3 on the roads, `src/lava.asm` for the two stages that share the forest's palettes; `test/t_lava.py`.
- `test/t_bridge.py`: the stone bridges have the sky of their stage round them.
- `src/extra.asm` + `extra()` in `tools/redraw.py`: palettes and redrawn tiles for one tile set only (the city's grey wall, window frames).
- Arenas ($19-$21): $DF2D = 1 gives the story fight ($21 = last boss), 0 a random encounter (3 line-ups each). Object type 6 = invisible marker that loads graphics.
- Stage numbers $1F and $22 up do not exist in the game; $20 and $21 need $DF2D = 1.

## About the code
The code this project adds was built with Claude, from Anthropic, under the maintainer's supervision. It is under the MIT License, see below; please quote the source. The original game is Capcom's work, not ours.

## License
The code of this project is under the [MIT License](LICENSE). That does not cover the original game: Gargoyle's Quest, its graphics, characters and name belong to Capcom, also where they appear in the pictures and the patch. This is a fan project, not connected with Capcom.
