window.DATA={
 "title": "Catch a Cat Cafe stats update",
 "asOf": "2026-11-09 15:05 UTC",
 "window": "Public since 11-08 16:41 UTC, ads since 11-08 19:10 UTC. Funnels to 13:00 UTC (Creator Hub, last 7 days). v467 (Backpack, new looks for 3 cats) live since 14:42 UTC",
 "sampleNote": "35 new players in the funnels. Under 100, read as direction, not proof",
 "headline": "Ads keep bringing cheap clicks (825 for $12), and the two Mythical ads lead. The tutorial now loses most players between 2 and 5 minutes, and tablets do worst.",
 "tiles": [
  {"label": "Visits (all time)", "value": "250", "sub": "+39 since 10:45; 0 to 3 playing"},
  {"label": "Still playing at 5 min", "value": "33%", "sub": "11 of 33 new players; 21 of 33 at 2 min"},
  {"label": "First customer served", "value": "51%", "sub": "18 of 35 new players (was 24% before the fix)"},
  {"label": "Likes", "value": "5 / 1", "sub": "83% liked, 7 favorites"}
 ],
 "benchmarks": [
  {"name": "Average session", "unit": "min", "ours": 16.6, "pct": null, "p50": 11.8, "p90": 24.9},
  {"name": "Day 1 retention", "unit": "%", "ours": 30.77, "pct": null, "p50": 8.09, "p90": 12.86},
  {"name": "Qualified play-through", "unit": "%", "ours": null, "pct": null, "p50": 1.19, "p90": 2.12}
 ],
 "benchmarkNote": "Creator Hub 28-day averages, mostly from launch day and testers: session 16.6 min (new players 22.6), D1 31%, D7 0%. Too few players for Roblox's benchmark card. Targets are the simulation-genre 50th and 90th percentiles.",
 "funnels": [
  {"name": "Onboarding (onboarding_v6, last 7 days)", "note": "Phone 19 players: 10 first catch, 5 Tier 2. Tablet 10: 3 first catch, none past the first rescue. Computer 5: 4 first catch, 1 Tier 2.",
   "steps": [["Joined",35],["First move",31],["First cannon",27],["Catch card",21],["First catch",18],["First customer served",18],["Second cat",16],["First tip",12],["First bait",12],["Bait resolved",7],["Tier 2",6],["First park catch",4]]},
  {"name": "First hour (first_hour_v2)", "note": "Phone 18: 14 at 2 min, 7 at 5 min, 1 at 30 min. Tablet 9: 3 at 2 min, 0 at 10 min. Computer 5: 1 at 5 min.",
   "steps": [["Joined",33],["30 s",29],["60 s",25],["2 min",21],["5 min",11],["10 min",6],["20 min",2],["30 min",1]]}
 ],
 "ads": {
  "campaign": "CCC Launch Test, $16/day, 8 of 10 ads on (Golden cats and Rainbow cats purple paused by Derek), Learning stage",
  "tiles": [
   {"label": "Spent", "value": "$12.00", "sub": "about 20 h"},
   {"label": "Impressions", "value": "50,400", "sub": "about $0.24 per 1,000"},
   {"label": "Clicks", "value": "825", "sub": "CTR 1.6%, $0.015 per click"},
   {"label": "Ad players in analytics", "value": "2", "sub": "acquisition lags; Sponsored ads 2, Other 12"},
   {"label": "Cost per play", "value": "pending", "sub": "Ads Manager plays still blank (up to 48 h late)"}
  ],
  "creatives": [
   ["Mythical!", 2.0, 3596, "on"],
   ["1 in 5,000+ Rainbow Mythical", 1.9, 8498, "on"],
   ["Logo orange cat", 1.7, 8236, "on"],
   ["+$6,075/s", 1.7, 6061, "on"],
   ["Barista and waiter", 1.7, 3475, "on"],
   ["50 cats grid", 1.6, 6701, "on"],
   ["Earn while offline", 1.4, 4156, "on"],
   ["Decorate your cafe", 1.4, 3273, "on"],
   ["Golden cats", 1.4, 3345, "off"],
   ["Rainbow cats purple", 1.2, 3059, "off"]
  ]
 },
 "acquisition": null,
 "acquisitionNote": "Creator Hub acquisition (56 days, new players who played): Other 12, Sponsored ads 2, Friends 1. Ad visits show in 24 to 48 h.",
 "good": [
  "Ads: 825 clicks for $12, and both Mythical ads lead at 2.0% and 1.9%",
  "Half of new players serve a first customer (18 of 35), was 24% before the fix",
  "Day 1 return about 31% (latest day about 50%), well above the genre's 8%",
  "Phones do best: 5 of 19 reach Tier 2"
 ],
 "bad": [
  "Biggest leave: 2 to 5 minutes (21 to 11 players)",
  "Tablets: 10 players, 3 catch a cat, nobody past the first rescue",
  "First tip collected loses 1 in 3 (18 to 12), first bait waits lose 5 of 12",
  "Desert and Ruins: no travel events yet, and catches have no area field",
  "HUD errors still 51 each from old V408 servers"
 ],
 "improve": [
  ["2 to 5 minutes", "This is where the first tip and the first bait sit. Look at the tip step (18 to 12) and a shorter first bait wait."],
  ["Tablets", "File a tablet pass: 0 of 10 get past the first rescue (layout or touch issue likely)."],
  ["New areas", "Add an area field to cat_caught and check travel logs Desert and Ruins, so we can read the new areas."],
  ["Ads", "Campaign 2 (6 new ads) ready for you to start at 23:00 UTC; read both by name after Learning."]
 ]
}
;