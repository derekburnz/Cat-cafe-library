-- Cat Cafe audio id check: paste into the Studio command bar (Window > Script > Command Bar, Ctrl+9) with any place open.
-- It only loads the 90 uploaded sounds and prints how many load; it changes nothing in the place.
local ids = {
	Music_DayA = 92150429408895,
	Music_DayB = 73896733157878,
	Music_JingleCatFound = 102912195564834,
	Music_JingleDailyCard = 99160708780154,
	Music_JingleRankUp = 77815750894397,
	Music_NightA = 131746689332910,
	Music_StingDawn = 78519815757270,
	Music_StingDusk = 72211264391144,
	Sfx_Announce = 140320161816899,
	Sfx_AnnounceMythical = 93649795285321,
	Sfx_BumpHeld = 83302918660784,
	Sfx_CampCheckIn = 123523380344527,
	Sfx_CannonClouds = 111789214666060,
	Sfx_CannonLand = 110709007201936,
	Sfx_CannonLaunch = 102475819257335,
	Sfx_CarryPurr = 104398552389386,
	Sfx_CatDrop = 104205348504396,
	Sfx_CatHiss = 133059376390215,
	Sfx_CatLevelUp = 122201546356974,
	Sfx_CatPickUp = 117560666331463,
	Sfx_CatPlaced = 101433267853089,
	Sfx_CatRest = 116178484251299,
	Sfx_CatchMiss = 72335633309097,
	Sfx_CatchSparkle = 96610512551224,
	Sfx_CatchStart = 92586398019542,
	Sfx_CheckInBell = 75991488445164,
	Sfx_CircleAppear = 135049952895026,
	Sfx_CircleGood = 104110576862212,
	Sfx_CircleMiss = 82265210012821,
	Sfx_CirclePerfect = 80668948664944,
	Sfx_CloudHop = 115354802839165,
	Sfx_CoinPop = 80305681313349,
	Sfx_DuskBell = 94140238394787,
	Sfx_GateOpen = 89970899972584,
	Sfx_Getaway = 128887999985652,
	Sfx_GiftClaim = 80009297129343,
	Sfx_GiftOpen = 116810371894969,
	Sfx_GoldReveal = 124772067869145,
	Sfx_HoldFill = 126544733880801,
	Sfx_IndexReward = 103563370361429,
	Sfx_NetSwing = 89396147858929,
	Sfx_PawLost = 120814540941175,
	Sfx_PotionDrink = 135212660589235,
	Sfx_Purchase = 135044364239461,
	Sfx_Purr = 110254245469370,
	Sfx_PurrfectChime = 115362387345274,
	Sfx_RareNear = 110130897728206,
	Sfx_RichArrive = 132811455211745,
	Sfx_RichTip = 89094982389204,
	Sfx_Shove = 135377461302918,
	Sfx_ShuttersUp = 137368825957454,
	Sfx_SignFlip = 108862500995197,
	Sfx_StrayFlee = 115429958262894,
	Sfx_StraySprint = 77220581372843,
	Sfx_TackleLunge = 119010397581874,
	Sfx_TackleMiss = 85126153307905,
	Sfx_TipPile = 131031584416450,
	Sfx_TravelPoof = 99298919905979,
	Sfx_VisitorCollector = 89641081512860,
	Sfx_VisitorMystery = 76865491597271,
	Sfx_WaterStep = 74478489900689,
	Sfx_ZoneArea = 103566569518372,
	Sfx_ZoneSafe = 106879168380819,
	Sheet_Catch = 104211245998996,
	Sheet_Decor = 120455178308557,
	Sheet_Moments = 137051883099106,
	Sheet_Rescue = 105628750022355,
	Sheet_World = 117195695201052,
	Ui_Badge = 132178490173046,
	Ui_Click = 100998799358810,
	Ui_Close = 129207225359334,
	Ui_CodeRedeem = 128875832136345,
	Ui_DailyStamp = 89023008668503,
	Ui_DealerOpen = 109906464637138,
	Ui_Error = 80135751380842,
	Ui_GiftReady = 109161742998311,
	Ui_Hint = 110637750950745,
	Ui_Open = 114730761775875,
	Ui_RankReady = 98501439978038,
	Ui_Rename = 109980626119711,
	Ui_Slider = 110732370632116,
	Ui_SpinBusy = 75782326640051,
	Ui_SpinStart = 89767919141598,
	Ui_SpinTick = 109150468833128,
	Ui_SpinWin = 137789027351769,
	Ui_Tab = 122895842124214,
	Ui_Toast = 97064648437698,
	Ui_Toggle = 75685910002998,
	Ui_Trade = 96571316013787,
	Sheet_Cafe = 100577291813581,
}
local sounds = {}
for name, id in ids do
	local sound = Instance.new("Sound")
	sound.Name = name
	sound.SoundId = "rbxassetid://" .. id
	table.insert(sounds, sound)
end
local failed = {}
game:GetService("ContentProvider"):PreloadAsync(sounds, function(contentId, status)
	if status ~= Enum.AssetFetchStatus.Success then
		table.insert(failed, contentId .. " " .. status.Name)
	end
end)
print(string.format("Cat Cafe audio check: %d of %d load", #sounds - #failed, #sounds))
for _, line in failed do
	warn("does not load: " .. line)
end
for _, sound in sounds do
	sound:Destroy()
end
