local T = dofile(os.getenv("GQ").."/test/lib.lua")
T.run(function()
  T.wait(5)
  for e in os.getenv("E"):gmatch("%S+") do
    local done, ref; local ram = emu.memType.nesInternalRam
    ref = emu.addMemoryCallback(function() if done then return end done = true
      local fh = io.open(os.getenv("GQ").."/states/nes_load.st", "rb"); emu.loadSavestate(fh:read("a")); fh:close()
      for i = 0, 3 do emu.write(0x7f8 + i, tonumber(e:sub(i*2+1, i*2+2), 16), ram) end
      emu.write(2, 0xf8, ram); emu.write(3, 7, ram) end, emu.callbackType.exec, 0, 0xFFFF, T.cpu)
    T.wait(2); emu.removeMemoryCallback(ref, emu.callbackType.exec, 0, 0xFFFF, T.cpu); T.wait(130)
    local p = {}; for k = 0, 31 do p[#p+1] = string.format("%02x", emu.read(k, emu.memType.nesPaletteRam)) end
    T.log("s%02x %s  %s", T.r(0x40), e, table.concat(p, " ")); T.shot(string.format("s%02x_%s", T.r(0x40), e))
  end
end)
