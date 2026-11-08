-- Leaderboard restore check (issue #2400): are the live boards' OrderedDataStores holding what the saved profiles
-- say they should? Reads each list's top 50 and as many saved profiles as the DataStore budget allows in one task,
-- works out each profile's board values the way LeaderboardService does (Leaderboards.values, no session), and
-- compares. Prints counts and values only, never a key, user id or name (the CI logs are public).
-- Read only: no SetAsync, UpdateAsync, RemoveAsync or session. Run with the run-luau workflow (version empty).

local DataStoreService = game:GetService("DataStoreService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)
local Leaderboards = require(ReplicatedStorage.Shared.Leaderboards)
local ProfileSchema = require(ReplicatedStorage.Shared.ProfileSchema)

local YESTERDAY = 1794009600 -- 2026-11-07 00:00 UTC
local STOP_AFTER = 150 -- seconds; the task times out at 180
local started = os.clock()
local now = os.time()
local week = Leaderboards.week(now)

local function timeLeft(): boolean
	return os.clock() - started < STOP_AFTER
end

-- Waits for budget before a call of `kind` (Enum.DataStoreRequestType), up to the time limit.
local function waitBudget(kind: Enum.DataStoreRequestType): boolean
	while DataStoreService:GetRequestBudgetForRequestType(kind) < 1 do
		if not timeLeft() then
			return false
		end
		task.wait(0.5)
	end
	return true
end

print(string.format("week %d, now %s", week, os.date("!%Y-%m-%d %H:%M UTC", now)))

-- The boards as stored: user id -> value, per list.
local board: { [string]: { [number]: number } } = {}
for _, list in Leaderboards.LISTS do
	local name = Leaderboards.storeName(list, week)
	waitBudget(Enum.DataStoreRequestType.GetSortedAsync)
	local ok, entries = pcall(function()
		return DataStoreService:GetOrderedDataStore(name):GetSortedAsync(false, 50):GetCurrentPage()
	end)
	if not ok then
		print(string.format("board %-14s %s: read FAILED: %s", list, name, tostring(entries)))
		continue
	end
	local values: { [number]: number } = {}
	local count, top, tenth, low = 0, nil, nil, nil
	for i, entry in entries do
		count += 1
		local id = tonumber(entry.key)
		if id ~= nil then
			values[id] = entry.value
		end
		top = top or entry.value
		if i == 10 then
			tenth = entry.value
		end
		low = entry.value
	end
	board[list] = values
	print(
		string.format(
			"board %-14s %s: %d entries, top %s, 10th %s, lowest %s",
			list,
			name,
			count,
			tostring(top),
			tostring(tenth),
			tostring(low)
		)
	)
end

-- The saved profiles.
local store = DataStoreService:GetDataStore(Config.ProfileStoreName)
waitBudget(Enum.DataStoreRequestType.ListAsync)
local okList, pages = pcall(function()
	return store:ListKeysAsync(Config.ProfileKeyPrefix, 50)
end)
if not okList then
	print("profile list FAILED: " .. tostring(pages))
	return
end

type Seen = { id: number, values: { [string]: number } }
local seen: { Seen } = {}
local listed, unreadable, recent, newest, finished = 0, 0, 0, 0, false
while timeLeft() do
	for _, info in pages:GetCurrentPage() do
		listed += 1
		local id = tonumber(string.sub(info.KeyName, #Config.ProfileKeyPrefix + 1))
		if id == nil or not waitBudget(Enum.DataStoreRequestType.GetAsync) then
			continue
		end
		local okGet, raw = pcall(function()
			return store:GetAsync(info.KeyName)
		end)
		local data = nil
		if okGet and type(raw) == "table" then
			data = if type(raw.Data) == "table" then raw.Data else raw
		end
		local okValues, values = false, nil
		if data ~= nil then
			okValues, values = pcall(function()
				return Leaderboards.values(ProfileSchema.migrate(data, now), now, now)
			end)
		end
		if not okValues or type(values) ~= "table" then
			unreadable += 1
			continue
		end
		if type(data.lastSeen) == "number" then
			newest = math.max(newest, data.lastSeen)
			if data.lastSeen >= YESTERDAY then
				recent += 1
			end
		end
		table.insert(seen, { id = id, values = values })
	end
	if pages.IsFinished then
		finished = true
		break
	end
	if not waitBudget(Enum.DataStoreRequestType.ListAsync) then
		break
	end
	local okNext = pcall(function()
		pages:AdvanceToNextPageAsync()
	end)
	if not okNext then
		break
	end
end

print(
	string.format(
		"profiles: %d listed (%s), %d read, %d unreadable, %d seen since 2026-11-07 00:00 UTC, newest lastSeen %s",
		listed,
		if finished then "all of them" else "stopped at the time limit, more remain",
		#seen,
		unreadable,
		recent,
		if newest > 0 then os.date("!%Y-%m-%d %H:%M UTC", newest) else "none"
	)
)

-- Per list: what the profiles say against what the board holds.
for _, list in Leaderboards.LISTS do
	local stored = board[list]
	if stored == nil then
		continue
	end
	local positive: { number } = {}
	local onBoard, lower, missing = 0, 0, 0
	for _, s in seen do
		local value = s.values[list] or 0
		if value <= 0 then
			continue
		end
		table.insert(positive, value)
		local have = stored[s.id]
		if have == nil then
			missing += 1
		elseif have < value then
			lower += 1
		else
			onBoard += 1
		end
	end
	table.sort(positive, function(a, b)
		return a > b
	end)
	local top: { string } = {}
	for i = 1, math.min(10, #positive) do
		table.insert(top, tostring(positive[i]))
	end
	print(
		string.format(
			"profiles %-14s %d above 0: %d on the board at that value or more, %d on it lower, %d not on it (the"
				.. " board keeps 50); top 10 from saves: %s",
			list,
			#positive,
			onBoard,
			lower,
			missing,
			if #top > 0 then table.concat(top, ", ") else "none"
		)
	)
end
