local T = dofile(os.getenv("GQ").."/test/lib.lua")
T.run(function()
  for i = 1, 10 do T.wait(20); local s = emu.getState(); T.log("f%d pc %04x sp %04x ly %s lcdc %02x a8a %02x scene %02x", T.frame, s["cpu.pc"], s["cpu.sp"], tostring(s["ppu.scanline"]), T.r(0xff40), T.r(0xff8a), T.r(0xff8b)) end
  T.shot("b1")
end)
