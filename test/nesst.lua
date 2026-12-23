-- force the sequel's action-stage loader to stage N: hook the loader's "sta $40" and jump into it once in play
local T = dofile(os.getenv("GQ").."/test/lib.lua")
local first = tonumber(os.getenv("N0")); local cnt = tonumber(os.getenv("CNT") or "4")
local stage
T.onexec(0xD830, function() if stage then local s = emu.getState(); s["cpu.a"] = stage; emu.setState(s) end end)
T.run(function()
  T.wait(420); T.press("start"); T.wait(60); T.press("start"); T.wait(60)
  for i = 1, 40 do T.press("a", 3, 5); T.press("start", 3, 5) end
  T.shot("a0"); T.log("stage var %02x", T.r(0x40))
  for i = 1, 60 do T.press("a", 3, 6) end
  T.shot("a1"); T.log("stage var %02x", T.r(0x40))
end)
