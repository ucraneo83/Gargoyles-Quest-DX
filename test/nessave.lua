local T = dofile(os.getenv("GQ").."/test/lib.lua")
local hit, done
T.onexec(0xD7CC, function() if not done then done = true
  local fh = io.open(os.getenv("GQ").."/states/nes_load.st", "wb"); fh:write(emu.createSavestate()); fh:close()
  T.log("loader at frame %d ptr %02x%02x", T.frame, T.r(3), T.r(2)) end end)
T.run(function()
  T.wait(420); T.press("start"); T.wait(60); T.press("start"); T.wait(60)
  for i = 1, 400 do T.press("a", 3, 5); T.press("start", 3, 5); if done then break end end
end)
