-- #5074 camera trace. Run on the CLIENT during Play (fresh bowl-first save, real first bait, no Debug baitReady).
-- Prints one line every 0.5 s for 90 s: camera type, subject, and which camera owners say they are playing.
local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")
local client = Players.LocalPlayer:WaitForChild("PlayerScripts"):WaitForChild("Client")
local function try(path: { string }, fn: string): string
	local node: Instance? = client
	for _, name in path do
		node = node and node:FindFirstChild(name)
	end
	if node == nil then
		return "?"
	end
	local ok, mod = pcall(require, node)
	if not ok or type(mod) ~= "table" or type(mod[fn]) ~= "function" then
		return "?"
	end
	local ok2, v = pcall(mod[fn])
	return if ok2 then tostring(v) else "err"
end
local owners = {
	{ "intro", { "Controllers", "IntroController" }, "playing" },
	{ "tackle", { "Controllers", "IntroController" }, "stagingTackle" },
	{ "firstBait", { "Effects", "FirstBaitCut" }, "playing" },
	{ "context", { "Effects", "ContextCut" }, "playing" },
	{ "bigTrait", { "Effects", "BigTraitCut" }, "playing" },
	{ "mystic", { "Effects", "MysticIntroCut" }, "playing" },
	{ "dragon", { "Effects", "DragonRise" }, "playing" },
	{ "rift", { "Effects", "RiftRun" }, "playing" },
	{ "trade", { "Effects", "TradeUnlock" }, "playing" },
	{ "admin", { "Effects", "AdminFlash" }, "playing" },
}
-- Owner flags may read "false" if this runs in its own Lua VM (separate require cache); the hold test below works
-- either way: once the camera has been Scriptable for 5 s it is set to Custom once, and two frames later we print
-- whether something flipped it back (a render step still holds it) or not (nobody holds it, it was left behind).
local RunService = game:GetService("RunService")
local scriptableSince: number? = nil
local tested = false
local began = os.clock()
while os.clock() - began < 90 do
	local cam = Workspace.CurrentCamera
	local parts = {}
	for _, o in owners do
		local v = try(o[2], o[3])
		if v ~= "false" then
			table.insert(parts, o[1] .. "=" .. v)
		end
	end
	print(
		string.format(
			"[5074] t=%.1f type=%s subject=%s %s",
			os.clock() - began,
			if cam then cam.CameraType.Name else "nil",
			if cam and cam.CameraSubject then cam.CameraSubject:GetFullName() else "nil",
			table.concat(parts, " ")
		)
	)
	if cam and cam.CameraType == Enum.CameraType.Scriptable then
		scriptableSince = scriptableSince or os.clock()
		if not tested and os.clock() - scriptableSince > 5 then
			tested = true
			cam.CameraType = Enum.CameraType.Custom
			RunService.RenderStepped:Wait()
			RunService.RenderStepped:Wait()
			print("[5074] HOLD TEST after setting Custom: type=" .. cam.CameraType.Name
				.. (if cam.CameraType == Enum.CameraType.Scriptable then " (a render step holds it)" else " (nobody holds it)"))
		end
	else
		scriptableSince = nil
	end
	task.wait(0.5)
end
