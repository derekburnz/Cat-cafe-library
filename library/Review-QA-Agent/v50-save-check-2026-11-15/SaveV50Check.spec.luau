--!nonstrict
-- Review-QA scratch check (not pushed): a full late-game version 49 save through migrate.
return function()
	local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
	local Catalog = require(Shared.Catalog)
	local CatStats = require(Shared.CatStats)
	local ProfileSchema = require(Shared.ProfileSchema)
	local T = 1763200000

	local function ser(v, skipTop)
		local t = type(v)
		if t ~= "table" then
			if t == "number" then
				return string.format("%.17g", v)
			end
			return t .. ":" .. tostring(v)
		end
		local keys = {}
		for k in pairs(v) do
			if not (skipTop and (k == "fusion" or k == "version")) then
				table.insert(keys, k)
			end
		end
		table.sort(keys, function(a, b)
			return tostring(a) < tostring(b)
		end)
		local parts = {}
		for _, k in keys do
			table.insert(parts, tostring(k) .. "=" .. ser(v[k]))
		end
		return "{" .. table.concat(parts, ",") .. "}"
	end

	local function v49Save()
		local raw = ProfileSchema.template(T - 86400 * 20)
		raw.version = 49
		raw.fusion = nil
		raw.coins = 987654321
		raw.lifetimeCoins = 12345678901
		raw.tier = 10
		raw.goldenFish = 900
		raw.lifetimeGoldenFish = 4000
		raw.fishBought = { uniforms = true }
		raw.tickets = { have = 40, spent = 520, limits = {}, rushAt = T - 3600 }
		raw.dragon = { warmth = 60, stage = 1 }
		raw.codesRedeemed = { UPDATE4 = true }
		local n = 0
		local variants = { "base", "gold", "rainbow" }
		for _, def in Catalog.cats do
			n += 1
			local uid = "c" .. n
			local cat = CatStats.newInstance(uid, def.id, T - n * 60)
			cat.variant = variants[(n % 3) + 1]
			cat.level = 1 + (n % 30)
			cat.xp = n * 7
			cat.charm = 20 + (n % 70)
			if n % 5 == 0 then
				cat.name = "Biscuit"
			end
			raw.cats[uid] = cat
			raw.collection[def.id] = T - n
			if cat.variant == "gold" then
				raw.goldCollection[def.id] = T - n
			elseif cat.variant == "rainbow" then
				raw.rainbowCollection[def.id] = T - n
			end
		end
		return raw, n
	end

	describe("version 50 on a full version 49 save", function()
		it("migrates", function()
			local raw, n = v49Save()
			local out = ProfileSchema.migrate(raw, T)
			local cats = 0
			for _ in pairs(out.cats) do
				cats += 1
			end
			print("V50CHECK cats in=" .. (n + 1) .. " out=" .. cats .. " version=" .. tostring(out.version))
			print("V50CHECK fusion=" .. ser(out.fusion))
			local again = ProfileSchema.migrate(out, T)
			print("V50CHECK idempotent=" .. tostring(ser(again) == ser(out)))
			print("V50CHECK BODY " .. ser(out, true))
		end)
	end)
end
