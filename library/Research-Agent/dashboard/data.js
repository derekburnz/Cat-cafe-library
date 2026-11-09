window.DATA={
 "title": "Catch a Cat Cafe stats update",
 "asOf": "2026-11-09 04:20 UTC",
 "window": "Public since 11-08 16:41 UTC, ads since 11-08 19:10 UTC",
 "sampleNote": "Under 100 new players: every rate here is noise until the 10:45 UTC read",
 "headline": "Ads are cheap and on budget. The game loses half its new players in the first 2 minutes.",
 "tiles": [
  {
   "label": "Visits (all time)",
   "value": "183",
   "sub": "+69 since 00:11 UTC"
  },
  {
   "label": "Playing now",
   "value": "3",
   "sub": "1 server, max 8 per server"
  },
  {
   "label": "New players in funnel",
   "value": "15",
   "sub": "Creator Hub, data to 00:00 UTC"
  },
  {
   "label": "Likes",
   "value": "4 / 0",
   "sub": "100% liked, 7 favorites"
  }
 ],
 "benchmarks": [
  {
   "name": "Average playtime",
   "unit": "min",
   "ours": null,
   "pct": null,
   "p50": 11.8,
   "p90": 24.9
  },
  {
   "name": "Day 1 retention",
   "unit": "%",
   "ours": null,
   "pct": null,
   "p50": 8.09,
   "p90": 12.86
  },
  {
   "name": "Qualified play-through",
   "unit": "%",
   "ours": null,
   "pct": null,
   "p50": 1.19,
   "p90": 2.12
  }
 ],
 "benchmarkNote": "Targets are the simulation-genre 50th and 90th percentiles from Derek's example screenshot. Our own values arrive with the first Creator Hub benchmark read.",
 "funnels": [
  {
   "name": "Onboarding (onboarding_v5, key steps)",
   "note": "Tackle lesson removed in v406 at 20:33 UTC; most of these players joined before the fix",
   "steps": [
    [
     "Joined",
     15
    ],
    [
     "First move",
     13
    ],
    [
     "First check-in",
     12
    ],
    [
     "Tackle lesson",
     5
    ],
    [
     "First customer served",
     5
    ],
    [
     "Second cat",
     3
    ],
    [
     "First rescue",
     2
    ],
    [
     "Tier 2",
     2
    ]
   ]
  },
  {
   "name": "First hour (first_hour)",
   "note": "Half leave before 2 minutes",
   "steps": [
    [
     "Joined",
     14
    ],
    [
     "2 min",
     7
    ],
    [
     "5 min",
     5
    ],
    [
     "10 min",
     3
    ],
    [
     "20 min",
     2
    ],
    [
     "30 min",
     2
    ]
   ]
  }
 ],
 "ads": {
  "campaign": "CCC Launch Test, 16 USD/day, all creatives in Learning",
  "tiles": [
   {
    "label": "Spent",
    "value": "$5.32",
    "sub": "on pace for $16/day"
   },
   {
    "label": "Impressions",
    "value": "20,166",
    "sub": "about $0.26 per 1,000"
   },
   {
    "label": "Clicks",
    "value": "301",
    "sub": "CTR 1.5%, $0.018 per click"
   },
   {
    "label": "Clicks that became visits",
    "value": "~23%",
    "sub": "about $0.08 per new visit"
   },
   {
    "label": "Cost per play",
    "value": "pending",
    "sub": "Roblox reports plays up to 48 h late"
   }
  ],
  "creatives": [
   [
    "Mythical!",
    2.0,
    1583,
    "on"
   ],
   [
    "1 in 5,000 Rainbow Mythical",
    1.7,
    3507,
    "on"
   ],
   [
    "50 cats grid",
    1.7,
    1746,
    "on"
   ],
   [
    "Logo with orange cat",
    1.6,
    3469,
    "on"
   ],
   [
    "Cafe interior with logo",
    1.6,
    1455,
    "on"
   ],
   [
    "Earn while offline!",
    1.3,
    1500,
    "on"
   ],
   [
    "Decorate your cafe!",
    1.3,
    1725,
    "on"
   ],
   [
    "+$6,075/s",
    1.2,
    2126,
    "on"
   ],
   [
    "Golden cats!",
    1.1,
    1542,
    "pause unconfirmed"
   ],
   [
    "Rainbow cats (purple)",
    1.0,
    1513,
    "pause unconfirmed"
   ]
  ]
 },
 "acquisition": null,
 "acquisitionNote": "Needs the Creator Hub Acquisition chart. Healthy sign: Friends share of non-ad joins rising toward 10%.",
 "good": [
  "Ad spend is on pace and reach is cheap (about 2 cents a click)",
  "Mythical and rarity ads pull the best click rate (1.7% to 2.0%)",
  "Errors down 99.8% after the fixes; no player bug reports",
  "Every rating so far is a like"
 ],
 "bad": [
  "Half of new players leave within 2 minutes",
  "Only 3 of 14 reach 10 minutes",
  "About 3 in 4 ad clicks leave from the game page without playing",
  "Two new HUD errors (17 each, #2552)"
 ],
 "improve": [
  [
   "First 2 minutes",
   "Players quit right after the first check-in. Recheck at 10:45 with post-fix players; if the drop holds, shorten what follows the check-in."
  ],
  [
   "Game page",
   "Rename is live; next test a rarity-led icon matching the best ads (Mythical, Rainbow) to lift clicks into plays."
  ],
  [
   "Ads",
   "Keep the 8 live creatives until each has plays data; then rank by cost per play, not CTR."
  ],
  [
   "Errors",
   "Fix the two HUD errors (#2552)."
  ]
 ]
};