# Smooth mode before and after: the count snippet (#4311 step 1, 2026-11-15)

For Review-QA. Read only: it changes nothing, scripts no camera or character, and runs in a few seconds.

## How to run
1. Studio, the dev copy, Play (one player). Device emulator on a phone profile if you can (the phone budget is what we care about).
2. Walk to a busy spot: the Town Square at night, or a new area with strays round you. Stand still.
3. Settings: Smooth mode OFF. Run the snippet in the **client** context (Studio MCP `execute_luau` while playing, or the command bar with the client selected). Copy the printed block.
4. Settings: Smooth mode ON, wait 5 s, stand in the same spot, run it again.
5. Paste both blocks into `docs/playtests/<date>.md` or send them to Motion-FX. Step 2 of #4311 cuts whatever the ON block still shows as heavy.

## The snippet
```lua
local RunService = game:GetService("RunService")
local Players = game:GetService("Players")
local c = { emitters = 0, emitting = 0, rate = 0, beams = 0, trails = 0, highlights = 0, lights = 0,
	lightsShadow = 0, billboards = 0, surfaceGuis = 0, parts = 0 }
local roots = { workspace, workspace.CurrentCamera }
local gui = Players.LocalPlayer and Players.LocalPlayer:FindFirstChild("PlayerGui")
if gui then table.insert(roots, gui) end
local seen = {}
for _, root in roots do
	for _, d in root:GetDescendants() do
		if seen[d] then continue end
		seen[d] = true
		if d:IsA("ParticleEmitter") then
			c.emitters += 1
			if d.Enabled and d.Rate > 0 then c.emitting += 1; c.rate += d.Rate end
		elseif d:IsA("Beam") then if d.Enabled then c.beams += 1 end
		elseif d:IsA("Trail") then if d.Enabled then c.trails += 1 end
		elseif d:IsA("Highlight") then if d.Enabled then c.highlights += 1 end
		elseif d:IsA("Light") then
			if d.Enabled then c.lights += 1; if d.Shadows then c.lightsShadow += 1 end end
		elseif d:IsA("BillboardGui") then if d.Enabled then c.billboards += 1 end
		elseif d:IsA("SurfaceGui") then if d.Enabled then c.surfaceGuis += 1 end
		elseif d:IsA("BasePart") then c.parts += 1
		end
	end
end
-- 5 s of frames, if this runs on the client
local frames, total, worst = 0, 0, 0
if RunService:IsClient() then
	local conn = RunService.RenderStepped:Connect(function(dt)
		frames += 1; total += dt; worst = math.max(worst, dt)
	end)
	task.wait(5)
	conn:Disconnect()
end
local out = {}
for k, v in c do table.insert(out, string.format("%s=%s", k, tostring(math.floor(v * 10 + 0.5) / 10))) end
table.sort(out)
print("SMOOTH COUNT", if RunService:IsClient() then "client" else "server (client effects missing!)")
print(table.concat(out, " "))
if frames > 0 then
	print(string.format("frames=%d avg_ms=%.2f fps=%.1f worst_ms=%.1f", frames, total / frames * 1000,
		frames / total, worst * 1000))
end
return table.concat(out, " ")
```

## Reading it
- `emitting` and `rate`: steady particles still on. Smooth mode should roughly halve `rate` (`rateScale` 0.5) and cap `emitting` near `steadyEmitters` 2 plus kept moments.
- `highlights` should be 0 to 1 in Smooth mode (outlines are off there), `lightsShadow` 0 always.
- `beams`, `trails`, `billboards`: anything high in the ON block is the next cut.
- Studio frame time on a PC is not a phone's; use it only to compare OFF against ON.
