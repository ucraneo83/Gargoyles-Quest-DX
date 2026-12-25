-- the autosave in Mesen: a battery (file $BAT: written by our own core, or by an earlier run of this) is there at power-on: CONTINUE, same place and items; then he walks until the game saves again,
-- and that battery is written to $OUT/bat.lua for the next run. Without $BAT: a new cartridge, no CONTINUE
local T = dofile(os.getenv("GQ").."/test/lib.lua")
T.run(function()
  local M = emu.memType.gbCartRam; local f = os.getenv("BAT"); local s = f and f ~= "" and dofile(f)
  if s then for i = 0, 0x7ff do emu.write(i, s[i + 1], M) end end
  T.wait(700); T.press("start", 5, 200)
  local t = {}; for i = 0, 7 do t[#t+1] = string.format("%02x", emu.read(0x19c6 + i, emu.memType.gbVideoRam)) end; local row = table.concat(t) == "8d8898919698af97"
  T.check(row == (s and true or false), "CONTINUE %s", row and "there" or "not there"); T.shot("a"); if not s then return end
  T.check(T.r(0xc000) == 0x80 and T.r(0xc001) == 0x30, "the arrow is before it"); T.press("start", 5, 420)
  T.check(T.r(0xdf03) == s.place and T.r(0xdf18) == 33 and T.r(0xdf17) == 7, "place %02x (saved %02x), vials %d, lives %d", T.r(0xdf03), s.place, T.r(0xdf18), T.r(0xdf17)); T.shot("b")
  local function sum() local t = {}; for i = 0, 0x7ff do t[#t+1] = string.char(emu.read(i, M)) end return table.concat(t) end
  local b = sum(); math.randomseed(3); local D = {"left", "right", "up", "down"}
  for k = 1, 150 do T.hold(D[math.random(4)], 32); if sum() ~= b then break end end
  if s.place == 1 then T.check(sum() ~= b, "a new save after %d pictures", T.frame) end
  T.wait(330); b = sum(); local fh = io.open(os.getenv("OUT").."/bat.lua", "w"); fh:write("return {place="..T.r(0xdf03)); for i = 1, #b do fh:write(","..b:byte(i)) end; fh:write("}"); fh:close(); T.shot("c")
end)
