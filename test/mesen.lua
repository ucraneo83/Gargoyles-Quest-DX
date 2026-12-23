-- the natural opening up to the first stage in Mesen: an independent emulator must show the same colours
local T = dofile(os.getenv("GQ").."/test/lib.lua")
local hr = emu.memType.gbHighRam
T.run(function()
  T.wait(120)
  for i = 1, 400 do if T.r(0xff8b) >= 0x30 then break end; T.hold(i % 4 == 1 and "start" or "", 5) end
  T.wait(200); T.shot("m1")
  for z = 1, 36 do T.press("a", 6, 24) end; T.shot("m2")
  for z = 1, 60 do T.press("down", 16, 0); T.press("b", 4, 6); if T.r(0xff8b) < 0x23 then break end end
  T.log("stage scene %02x", T.r(0xff8b)); T.check(T.r(0xff8b) == 0, "first stage reached")
  T.wait(500); T.shot("m3"); T.hold("right", 60); T.press("a", 30, 0); T.shot("m4"); T.press("start", 6, 60); T.shot("m5"); T.press("start", 6, 60)
  -- palettes of the visible map cells against the class table in work ram bank 2
  local vr, wr, bad = emu.memType.gbVideoRam, emu.memType.gbWorkRam, 0
  for m = 0x1800, 0x1bff do local t = emu.read(m, vr); if emu.read(m + 0x2000, vr) ~= emu.read(0x2100 + t, wr) then bad = bad + 1 end end
  T.check(bad == 0, "map cells with a wrong palette: %d", bad)
end)
