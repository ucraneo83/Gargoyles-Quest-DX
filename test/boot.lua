local T = dofile(os.getenv("GQ").."/test/lib.lua")
T.run(function()
  T.log("rom %s gb=%s", emu.getRomInfo().name, tostring(T.gb))
  for i = 1, 24 do T.wait(60); T.shot(string.format("s%02d", i)); if i > 6 then T.press(i % 2 == 0 and "a" or "start") end end
end)
