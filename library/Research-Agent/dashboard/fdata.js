window.FDATA={
 "title": "Catch a Cat Cafe funnels in detail",
 "asOf": "2026-11-09 15:05 UTC",
 "window": "Morning = 11:20 read (data to 09:00 UTC, 12 players). Now = Creator Hub last 7 days, data to 13:00 UTC (35 players). Both on the new tutorial (onboarding_v6, first_hour_v2)",
 "sampleNote": "35 players. Under 100, one player moves a step by about 3 points. Read as direction, not proof",
 "headline": "The early tutorial holds up with 3x the players: half catch a cat and serve a customer. The weak spots are the first tip and first bait (minutes 2 to 5), and tablets.",
 "funnels": [
  {
   "name": "Onboarding: the tutorial step by step",
   "sub": "How many new players reach each tutorial step. \"Of start\" is the share of everyone who joined.",
   "before": "morning, 12 players",
   "after": "now, 35 players",
   "steps": [["Joined",12,35],["Loaded",11,34],["First move",10,31],["First cannon flight",8,27],["Near a stray",null,24],["Close enough to catch (prompt shown)",7,21],["First circle hit",null,19],["First catch",6,18],["Cats served the first customer (automatic)",6,18],["Second cat",5,16],["Tutorial 3: bought a table upgrade",null,15],["Cats earned the first tip (automatic)",null,12],["Tutorial 5: put Kibble in the bowl",5,12],["First rescue (not a tutorial step)",5,10],["Tamed or let go the bait cat",null,7],["Five cats",4,7],["Tier 2",3,6],["First park catch",2,4]],
   "extra": "By device: Phone 19 joined, 10 first catch, 7 first tip, 5 Tier 2, 4 park catch. Computer 5 joined, 4 first catch, 1 Tier 2. Tablet 10 joined, 3 first catch, 1 first rescue, 0 after that.",
   "good": [
    "Every player who catches a cat serves a customer (18 of 18)",
    "First catch at 51%, steady from the morning's 50% with 3x the players",
    "Phones: 5 of 19 reach Tier 2 (26%)"
   ],
   "bad": [
    "Cats earned the first tip: 15 bought the table upgrade, 12 stayed until a cat earned a tip there",
    "First bait resolved: 12 set bait, 7 see it finish (the wait loses 5)",
    "Tablet: 10 joined, only 3 catch, and nobody gets past the first rescue",
    "Catch card to first catch: 21 to 18, and first cannon to near a stray 27 to 24"
   ],
   "todo": [
    ["First bait wait", "5 of 12 leave before their first bait finishes. Make the first bait finish in about 2 minutes with a 'a cat is coming' cue (idea from 11-06)."],
    ["Tablet pass", "File a tablet check: layout, touch targets and the catch card on a 10-inch screen. 0 of 10 past the first rescue."],
    ["First tip", "Tips are earned by the cats on their own, so this drop is players leaving before the first tip lands. Check how long it takes after the table upgrade."]
   ]
  },
  {
   "name": "First hour: how long new players stay",
   "sub": "Share of new players still in the game at each time mark (first session).",
   "before": "morning, 11 players",
   "after": "now, 33 players",
   "steps": [["Joined",11,33],["30 s",10,29],["60 s",6,25],["2 min",6,21],["5 min",4,11],["10 min",4,6],["20 min",1,2],["30 min",null,1]],
   "extra": "By device: Phone 18 > 17 > 15 > 14 > 7 > 6 > 2 > 1. Computer 5 > 4 > 3 > 3 > 1 > 0. Tablet 9 > 7 > 6 > 3 > 3 > 0. The 60-second leave from the morning eased (76% now at 60 s, was 55%).",
   "good": [
    "76% still playing at 60 s, was 55% this morning",
    "Phone players hold best: 14 of 18 at 2 min",
    "Average session 16.6 min and Day 1 return about 31% (Creator Hub, 28 days)"
   ],
   "bad": [
    "2 to 5 minutes is the cliff: 21 to 11 (half leave)",
    "10 to 20 minutes: 6 to 2",
    "Tablets: 3 of 9 at 2 min"
   ],
   "todo": [
    ["2 to 5 minutes", "This is the first tip and first bait window. Fix those two steps first and read again at 60 players."],
    ["Restart warnings", "Read left_after_restart_warning after tonight's 23:00 wave to see if restarts cause leaves."]
   ]
  }
 ]
}
;