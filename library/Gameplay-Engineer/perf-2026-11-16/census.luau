-- #4783 part 2: what a phone client draws and updates near the first area. Run with Studio MCP execute_luau on the
-- CLIENT of a Play session (device emulator: a phone), standing at the place given in `where`. Read only.
local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")
local player = Players.LocalPlayer
local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
local at = if root then root.Position else Workspace.CurrentCamera.CFrame.Position
local NEAR = 150
local c = {
	parts = 0, nearParts = 0, nearShadow = 0, nearUnanchored = 0, nearTransparent = 0, meshParts = 0,
	nearTris = 0, emitters = 0, emittersOn = 0, emitterRate = 0, beams = 0, trails = 0, lights = 0,
	lightsShadow = 0, billboards = 0, billboardsOn = 0, surfaceGuis = 0, humanoids = 0, decals = 0,
	highlights = 0, sounds = 0, soundsPlaying = 0, models = 0,
}
local bigNear: { [string]: number } = {}
for _, d in Workspace:GetDescendants() do
	if d:IsA("BasePart") then
		c.parts += 1
		if d:IsA("MeshPart") then
			c.meshParts += 1
		end
		if (d.Position - at).Magnitude < NEAR then
			c.nearParts += 1
			if d.CastShadow and d.Transparency < 1 then
				c.nearShadow += 1
			end
			if not d.Anchored then
				c.nearUnanchored += 1
			end
			if d.Transparency > 0 and d.Transparency < 1 then
				c.nearTransparent += 1
			end
			local top = d:FindFirstAncestorWhichIsA("Model")
			while top and top.Parent and top.Parent:IsA("Model") do
				top = top.Parent
			end
			local key = if top then top:GetFullName() else "(loose)"
			bigNear[key] = (bigNear[key] or 0) + 1
		end
	elseif d:IsA("ParticleEmitter") then
		c.emitters += 1
		if d.Enabled then
			c.emittersOn += 1
			c.emitterRate += d.Rate
		end
	elseif d:IsA("Beam") then
		c.beams += 1
	elseif d:IsA("Trail") then
		c.trails += 1
	elseif d:IsA("Light") then
		c.lights += 1
		if d.Shadows then
			c.lightsShadow += 1
		end
	elseif d:IsA("BillboardGui") then
		c.billboards += 1
		if d.Enabled then
			c.billboardsOn += 1
		end
	elseif d:IsA("SurfaceGui") then
		c.surfaceGuis += 1
	elseif d:IsA("Humanoid") then
		c.humanoids += 1
	elseif d:IsA("Decal") or d:IsA("Texture") then
		c.decals += 1
	elseif d:IsA("Highlight") then
		c.highlights += 1
	elseif d:IsA("Sound") then
		c.sounds += 1
		if d.Playing then
			c.soundsPlaying += 1
		end
	end
end
-- BillboardGuis under PlayerGui too (WorldTags, mood icons, markers live there)
for _, d in player.PlayerGui:GetDescendants() do
	if d:IsA("BillboardGui") then
		c.billboards += 1
		if d.Enabled then
			c.billboardsOn += 1
		end
	elseif d:IsA("Highlight") then
		c.highlights += 1
	end
end
local top = {}
for k, n in bigNear do
	table.insert(top, { k, n })
end
table.sort(top, function(a, b)
	return a[2] > b[2]
end)
local lines = {}
for k, v in c do
	table.insert(lines, k .. "=" .. tostring(v))
end
table.sort(lines)
local out = { "census at " .. tostring(at) .. " (" .. NEAR .. " studs)", table.concat(lines, " ") }
for i = 1, math.min(15, #top) do
	table.insert(out, string.format("%5d %s", top[i][2], top[i][1]))
end
local Stats = game:GetService("Stats")
table.insert(out, "memMB=" .. math.floor(Stats:GetTotalMemoryUsageMb()) .. " instances=" .. Stats.InstanceCount
	.. " moving=" .. Stats.MovingPrimitivesCount .. " primitives=" .. Stats.PrimitivesCount)
return table.concat(out, "\n")
