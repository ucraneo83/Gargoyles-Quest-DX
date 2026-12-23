-- sequel: mash through the opening into play; log each distinct palette set
local T = dofile(os.getenv("GQ").."/test/lib.lua")
T.run(function()
  T.wait(420); T.press("start"); T.wait(60); T.press("start"); T.wait(60)
  local seen, n = {}, 0
  for i = 1, 330 do
    T.press("a", 4, 12)
    if i > 150 then T.hold(({"right","right","down","right","left","up"})[i % 6 + 1], 20) end
    local p = {}; for k = 0, 31 do p[#p+1] = string.format("%02x", emu.read(k, emu.memType.nesPaletteRam)) end
    local s = table.concat(p, " ")
    if i % 9 == 0 then n = n + 1; T.shot(string.format("n%02d", n)) end
    if not seen[s] then seen[s] = true; T.log("i%03d %s", i, s) end
  end
end)
