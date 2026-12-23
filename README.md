# Gargoyle's Quest DX
Colour version of Gargoyle's Quest (GB) with the palettes of Gargoyle's Quest II (NES). No ROMs in here.

`roms/gq1.gb` (MD5 63e3f5f4b90f17bdf6d2f2aed515e248) -> `python3 tools/build.py build/gargoyles-quest-dx.gbc` -> `python3 tools/kit.py`

- `src/bank0.asm`, `src/bank8.asm`: the engine. Every 16-byte tile of ROM banks 6-7 has a palette class; when a tile is
  loaded or streamed its class goes to WRAM bank 2 ($D000 sprites, $D100 background); map writes and sprites look it up.
- `tools/colors.py`: all art decisions (classes by ROM address, palettes as NES colour numbers, sprite palettes).
- `tools/gqmap.py`, `cmaps.py`: level decoder and whole levels in colour. `charsheet.py`: all characters.
- `core/`: fast GB/GBC core for tests (`g++ -O2 -shared -fPIC -w -o core/gbcore.so core/gb.cpp`); it records illegal video writes.
- `test/all.sh rom steps`: colour invariants and mono equivalence in every scene. `test/t_flow.py`: natural play. `test/mesen.lua`: cross-check.
- Stage numbers $1F and $21 up do not exist in the game (they crash in the original too); $20 needs $DF2D = 1.
