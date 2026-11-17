-- #4783 part 2, second read: the place's streaming and lighting settings, and which shadow casters near the player
-- are tiny or flat (cheap to stop casting). Client of a Play session, read only. Same three spots if you can; the
-- town spawn alone is enough.
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")
local player = Players.LocalPlayer
local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
local at = if root then root.Position else Workspace.CurrentCamera.CFrame.Position
local NEAR = 150
local out = {}
local function prop(obj, name)
	local ok, v = pcall(function()
		return obj[name]
	end)
	return name .. "=" .. (if ok then tostring(v) else "?")
end
table.insert(out, table.concat({
	prop(Workspace, "StreamingEnabled"), prop(Workspace, "StreamingTargetRadius"), prop(Workspace, "StreamingMinRadius"),
	prop(Workspace, "StreamingIntegrityMode"), prop(Workspace, "StreamOutBehavior"), prop(Workspace, "ModelStreamingBehavior"),
}, " "))
table.insert(out, table.concat({
	prop(Lighting, "Technology"), prop(Lighting, "GlobalShadows"), prop(Lighting, "ShadowSoftness"),
	prop(Lighting, "EnvironmentDiffuseScale"), prop(Lighting, "EnvironmentSpecularScale"),
}, " "))
local post = {}
for _, c in Lighting:GetChildren() do
	if c:IsA("PostEffect") or c:IsA("Atmosphere") or c:IsA("Sky") then
		table.insert(post, c.ClassName .. (if c:IsA("PostEffect") then "(" .. tostring(c.Enabled) .. ")" else ""))
	end
end
table.insert(out, "lighting children: " .. table.concat(post, ", "))
local c = { casters = 0, tiny = 0, flatSmall = 0, transparentish = 0, other = 0, big = 0 }
local byModel: { [string]: number } = {}
for _, d in Workspace:GetDescendants() do
	if d:IsA("BasePart") and d.CastShadow and (d.Position - at).Magnitude < NEAR then
		c.casters += 1
		local s, cf = d.Size, d.CFrame
		local height = math.abs(cf.RightVector.Y) * s.X + math.abs(cf.UpVector.Y) * s.Y + math.abs(cf.LookVector.Y) * s.Z
		local largest = math.max(s.X, s.Y, s.Z)
		local area = s.X * s.Y * s.Z / math.max(height, 0.05)
		local kind
		if d.Transparency >= 0.5 then
			kind = "transparentish"
		elseif largest < 2 then
			kind = "tiny"
		elseif height <= 0.4 and area < 25 then
			kind = "flatSmall"
		elseif largest > 30 then
			kind = "big"
		else
			kind = "other"
		end
		c[kind] += 1
		if kind ~= "other" and kind ~= "big" then
			local top = d:FindFirstAncestorWhichIsA("Model")
			while top and top.Parent and top.Parent:IsA("Model") do
				top = top.Parent
			end
			local key = if top then top.Name else "(loose)"
			byModel[key] = (byModel[key] or 0) + 1
		end
	end
end
local lines = {}
for k, v in c do
	table.insert(lines, k .. "=" .. v)
end
table.sort(lines)
table.insert(out, "near shadow casters: " .. table.concat(lines, " "))
local top = {}
for k, n in byModel do
	table.insert(top, { k, n })
end
table.sort(top, function(a, b)
	return a[2] > b[2]
end)
for i = 1, math.min(10, #top) do
	table.insert(out, string.format("  %5d cheap casters in %s", top[i][2], top[i][1]))
end
return table.concat(out, "\n")
