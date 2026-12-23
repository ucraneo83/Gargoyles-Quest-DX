-- which code writes VRAM / OAM / palettes / LCDC, while mashing through the opening
local T = dofile(os.getenv("GQ").."/test/lib.lua")
local hits = {}
local function watch(a, b, tag)
  emu.addMemoryCallback(function(ad, v)
    local s = emu.getState(); local pc = s["cpu.pc"] or -1
    local bank = emu.convertAddress(pc >= 0 and pc or 0, emu.memType.gameboyMemory, T.cpu)
    local k = string.format("%s pc=%04x rom=%05x", tag, pc, bank and bank.address or 0)
    hits[k] = (hits[k] or 0) + 1
  end, emu.callbackType.write, a, b, T.cpu)
end
watch(0x8000, 0x97FF, "tiles"); watch(0x9800, 0x9FFF, "map"); watch(0xFE00, 0xFE9F, "oam")
watch(0xFF46, 0xFF46, "dma"); watch(0xFF47, 0xFF49, "pal"); watch(0xFF40, 0xFF40, "lcdc")
T.run(function()
  T.wait(300); T.press("start"); T.wait(200)
  local n = 0
  for i = 1, 130 do
    T.press("a", 4, 12)
    if i > 60 then T.hold(({"down","left","right","up"})[i % 4 + 1], 24) end
    if i % 6 == 0 then n = n + 1; T.shot(string.format("t%02d", n)) end
  end
  local ks = {}; for k in pairs(hits) do ks[#ks+1] = k end; table.sort(ks)
  for _, k in ipairs(ks) do T.log("%s n=%d", k, hits[k]) end
end)
