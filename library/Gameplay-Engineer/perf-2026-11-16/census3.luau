-- #4783 third read: which Light objects and BillboardGuis are actually ON, grouped by what made them. The first
-- census counted 389 lights, but that includes the night lights that sit disabled all day. Client of a Play session,
-- read only. Run it twice at the town spawn: once in the daytime and once at night (any way of forcing night is fine).
local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")
local player = Players.LocalPlayer
local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
local at = if root then root.Position else Workspace.CurrentCamera.CFrame.Position
local out = { string.format("census3 at %s, ClockTime %.2f", tostring(at), game:GetService("Lighting").ClockTime) }

local function topName(d: Instance): string
	local top = d:FindFirstAncestorWhichIsA("Model")
	while top and top.Parent and top.Parent:IsA("Model") do
		top = top.Parent
	end
	return if top then top.Name else (if d.Parent then d.Parent.Name else "?")
end

local lights = { total = 0, on = 0, onNear = 0, shadow = 0 }
local lightGroups: { [string]: number } = {}
local boards = { total = 0, on = 0, onNear = 0, alwaysOnTop = 0 }
local boardGroups: { [string]: number } = {}
local hl = { total = 0, on = 0 }
local hlGroups: { [string]: number } = {}

local function where(d: Instance): Vector3?
	local p = d.Parent
	if p and p:IsA("Attachment") then
		return p.WorldPosition
	elseif p and p:IsA("BasePart") then
		return p.Position
	end
	return nil
end

local all: { Instance } = Workspace:GetDescendants()
local playerGui = player:FindFirstChild("PlayerGui")
if playerGui then
	for _, d in playerGui:GetDescendants() do
		table.insert(all, d)
	end
end
for _, d in all do
	pcall(function()
		if d:IsA("Light") then
			lights.total += 1
			if d.Enabled then
				lights.on += 1
				if d.Shadows then
					lights.shadow += 1
				end
				local p = where(d)
				if p and (p - at).Magnitude < 150 then
					lights.onNear += 1
				end
				local key = d.ClassName .. " " .. d.Name .. " in " .. topName(d)
				lightGroups[key] = (lightGroups[key] or 0) + 1
			end
		elseif d:IsA("BillboardGui") then
			boards.total += 1
			local adornee = d.Adornee or d.Parent
			local enabled = d.Enabled
			if enabled then
				boards.on += 1
				if d.AlwaysOnTop then
					boards.alwaysOnTop += 1
				end
				local p = if adornee and adornee:IsA("BasePart") then adornee.Position
					elseif adornee and adornee:IsA("Attachment") then adornee.WorldPosition
					else nil
				if p and (p - at).Magnitude < 150 then
					boards.onNear += 1
				end
				local key = d.Name .. " maxDist=" .. tostring(d.MaxDistance)
				boardGroups[key] = (boardGroups[key] or 0) + 1
			end
		elseif d:IsA("Highlight") then
			hl.total += 1
			if d.Enabled then
				hl.on += 1
				local key = d.Name .. " on " .. (if d.Adornee then d.Adornee.Name else topName(d))
				hlGroups[key] = (hlGroups[key] or 0) + 1
			end
		end
	end)
end

local function dump(label: string, counts: { [string]: number }, groups: { [string]: number }, limit: number)
	local parts = {}
	for k, v in counts do
		table.insert(parts, k .. "=" .. v)
	end
	table.sort(parts)
	table.insert(out, label .. ": " .. table.concat(parts, " "))
	local list = {}
	for k, n in groups do
		table.insert(list, { k, n })
	end
	table.sort(list, function(a, b)
		return a[2] > b[2]
	end)
	for i = 1, math.min(limit, #list) do
		table.insert(out, string.format("  %4d %s", list[i][2], list[i][1]))
	end
end

dump("lights", lights, lightGroups, 15)
dump("billboards", boards, boardGroups, 20)
dump("highlights", hl, hlGroups, 10)
print(table.concat(out, "\n"))
