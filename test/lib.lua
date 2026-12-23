-- one test base for the GB game and for the NES sequel (headless Mesen)
local T = {}
local out = os.getenv("OUT") or "."
local st = emu.getState()
T.gb = (emu.getRomInfo().name:lower():match("%.nes") == nil)
local cpu = T.gb and emu.cpuType.gameboy or emu.cpuType.nes
local mem = T.gb and emu.memType.gameboyDebug or emu.memType.nesDebug
T.cpu, T.mem = cpu, mem
local logf = io.open(out .. "/log.txt", "w")
function T.log(...) logf:write(string.format(...) .. "\n"); logf:flush() end
T.fails = 0
function T.check(ok, ...) T.log((ok and "ok    " or "FAIL  ") .. string.format(...)); if not ok then T.fails = T.fails + 1 end return ok end
function T.r(a) return emu.read(a, mem) end
function T.w(a, v) emu.write(a, v, mem) end
T.frame, T.held = 0, {}
function T.wait(n) for _ = 1, n or 1 do coroutine.yield() end end
function T.hold(b, n) T.held = {}; for x in (b or ""):gmatch("[^+]+") do T.held[x] = true end; if n then T.wait(n); T.held = {} end end
function T.press(b, h, a) T.hold(b, h or 4); T.wait(a or 8) end
function T.shot(name) local fh = io.open(out .. "/" .. name .. ".png", "wb"); fh:write(emu.takeScreenshot()); fh:close() end
function T.dump(name, mt, n) local t = {}; for i = 0, n - 1 do t[#t+1] = string.char(emu.read(i, mt)) end
  local fh = io.open(out .. "/" .. name, "wb"); fh:write(table.concat(t)); fh:close() end
function T.till(c, n) for _ = 1, n or 600 do if c() then return true end coroutine.yield() end return false end
function T.onexec(a, fn) return emu.addMemoryCallback(fn, emu.callbackType.exec, a, a, cpu) end
local function once(fn)
  local ref, done
  ref = emu.addMemoryCallback(function() if not done then done = true; fn() end end, emu.callbackType.exec, 0, 0xFFFF, cpu)
  T.till(function() return done end, 10)
  emu.removeMemoryCallback(ref, emu.callbackType.exec, 0, 0xFFFF, cpu)
end
function T.save(f) once(function() local fh = io.open(f, "wb"); fh:write(emu.createSavestate()); fh:close() end) end
function T.load(f) once(function() local fh = io.open(f, "rb"); emu.loadSavestate(fh:read("a")); fh:close() end) end
emu.addEventCallback(function() emu.setInput(T.held, 0) end, emu.eventType.inputPolled)
function T.finish() T.log("%s: %d failed, frame %d", T.fails == 0 and "PASS" or "FAIL", T.fails, T.frame); emu.stop(T.fails == 0 and 0 or 1) end
function T.run(fn)
  local co = coroutine.create(fn)
  emu.addEventCallback(function()
    T.frame = T.frame + 1
    if coroutine.status(co) == "dead" then return end
    local ok, err = coroutine.resume(co)
    if not ok then T.fails = T.fails + 1; T.log("ERROR %s", tostring(err)); T.finish()
    elseif coroutine.status(co) == "dead" then T.finish() end
  end, emu.eventType.endFrame)
end
return T
