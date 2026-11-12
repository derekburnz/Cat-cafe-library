window.FDATA={
 "title": "Catch a Cat Cafe funnels in detail",
 "asOf": "2026-11-12 09:50 UTC",
 "window": "Before = Nov 10 UTC (186 and 190 players). After = Nov 11 UTC (949 and 861 players), the biggest day so far, about five times Nov 10. Nov 11 ran v497 to v511: loading screen off, second cat trail, cheaper early upgrades, shorter nights.",
 "sampleNote": "949 players. One player moves a step by about 0.1 points, so these are solid numbers",
 "headline": "Five times the players, and more of them get further. Second cat after the first customer rose from 76% to 89%. First table 64% (was 50%), bait 61% (was 47%), 10 minutes played 38% (was 32%). The biggest loss left comes right after the bait cat: 24% never start their first rescue.",
 "funnels": [
  {
   "name": "Onboarding: the tutorial step by step",
   "sub": "How many new players reach each tutorial step. \"Of start\" is the share of everyone who joined.",
   "before": "Nov 10, 186 players",
   "after": "Nov 11, 949 players",
   "steps": [
    [
     "Joined",
     186,
     949
    ],
    [
     "Loaded",
     180,
     923
    ],
    [
     "First move",
     165,
     839
    ],
    [
     "First cannon flight",
     159,
     814
    ],
    [
     "Near a stray",
     158,
     798
    ],
    [
     "Close enough to catch (prompt shown)",
     151,
     769
    ],
    [
     "First circle hit",
     149,
     757
    ],
    [
     "First catch",
     149,
     757
    ],
    [
     "Brought first cat home",
     150,
     748
    ],
    [
     "Cats served the first customer (automatic)",
     139,
     713
    ],
    [
     "Second cat",
     105,
     633
    ],
    [
     "Tutorial 3: bought a table upgrade",
     93,
     607
    ],
    [
     "Cats earned the first tip (automatic)",
     93,
     606
    ],
    [
     "Tutorial 5: put Kibble in the bowl",
     88,
     582
    ],
    [
     "First rescue started",
     75,
     442
    ],
    [
     "First rescue (not a tutorial step)",
     72,
     408
    ],
    [
     "Tamed or let go the bait cat",
     68,
     404
    ],
    [
     "Five cats",
     61,
     353
    ],
    [
     "Tier 2",
     59,
     320
    ],
    [
     "First park catch",
     47,
     259
    ]
   ],
   "extra": "Leavers before Tier 2 (quit_state, 534): after the bait cat 127 (220 s played), intro tut_0 84 (45 s), after first customer 70 (115 s), first goal 45, near stray 30, first move 25, joined 30. By device: phone 257, PC 123, tablet 85, console 60. Second cat trail: served at 75 s, trail shown 87 s, second cat 106 s on average. Rescues by device (Nov 9 to 11): cancelled with Give up on phone 24% and tablet 22%, PC 4%, console 1% (fix is PR #3504). Night: 192 of 881 leavers left at night (22%; night is 18% of the clock).",
   "good": [
    "First customer to second cat: 713 to 633 (89%, was 76%; target 90%)",
    "First table 64% (▲ 14), bait 61% (▲ 14), Tier 2 34% (▲ 2)",
    "Tablets now match phones at every step"
   ],
   "bad": [
    "Bait cat to first rescue: 582 to 442, 24% never start a rescue",
    "83 players (9%) leave between loading and the first move (the intro)",
    "Touch players hit Give up on 1 rescue in 4"
   ],
   "todo": [
    [
     "First rescue",
     "Bait itself is quick (cat arrives in 5 s). Players then do not find or start a rescue. Sent to Design-Agent."
    ],
    [
     "#3162 intro",
     "27 s from loaded to first move, 9% lost: the case for dropping the opening cutscene."
    ],
    [
     "#3504 Give up",
     "Read the cancelled share on the first full day after it ships; target under 10%."
    ]
   ]
  },
  {
   "name": "First hour: how long new players stay",
   "sub": "Share of new players still in the game at each time mark (first session).",
   "before": "Nov 10, 190 players",
   "after": "Nov 11, 861 players",
   "steps": [
    [
     "Joined",
     190,
     861
    ],
    [
     "30 s",
     173,
     757
    ],
    [
     "60 s",
     155,
     671
    ],
    [
     "2 min",
     125,
     549
    ],
    [
     "3 min (first_hour_v3 logged nothing on Nov 11)",
     null,
     null
    ],
    [
     "4 min (first_hour_v3 logged nothing on Nov 11)",
     null,
     null
    ],
    [
     "5 min",
     90,
     427
    ],
    [
     "10 min",
     61,
     326
    ],
    [
     "20 min",
     35,
     233
    ],
    [
     "30 min",
     22,
     159
    ]
   ],
   "extra": "45 min: 97 players (11%). 60 min: 63 players (7%). The 3 and 4 minute marks (first_hour_v3) logged no steps on Nov 11; asked Gameplay-Engineer to check why.",
   "good": [
    "10 min 38% (▲ 6), 20 min 27% (▲ 9), 30 min 18% (▲ 7)",
    "2 to 5 min loses 22% (was 28%)",
    "63 players stayed a full hour"
   ],
   "bad": [
    "First 60 s loses 22% (was 18%): 30 s 88%, 60 s 78%",
    "2 to 5 min is still the steepest stretch after the first minute"
   ],
   "todo": [
    [
     "3 and 4 min marks",
     "No first_hour_v3 steps arrived; needs a look before the launch day read."
    ],
    [
     "First minute",
     "More players leave in the first 60 s than on Nov 10. Check by join source once Nov 11 sessions fill."
    ]
   ]
  },
  {
   "name": "Cat Arcade: from seeing the cabinet to playing again (new, arcade_v1)",
   "sub": "arcade_v1 went live 22:43 UTC Nov 11 and logged no steps in the last 77 minutes of that day. Game ends were counted all day: 51 games by 27 players, 1 win. The arcade was switched off at 02:07 UTC Nov 12 and comes back as Mouse Dash at the launch, so the first real read is the Nov 13 day.",
   "before": "no funnel steps yet",
   "after": null,
   "steps": [
    [
     "Came near the cabinet in Town Square",
     null,
     null
    ],
    [
     "Opened the Arcade window",
     null,
     null
    ],
    [
     "Started a game (free daily game or golden fish)",
     null,
     null
    ],
    [
     "Hit the first circle",
     null,
     null
    ],
    [
     "Finished the game",
     null,
     null
    ],
    [
     "Played again the same day",
     null,
     null
    ]
   ],
   "extra": "Also counted from today: games left early, Start refused by reason (no fish, closed, busy), new bests on the leaderboard, and games by result, device, circles and prizes. Split by device on every step; free against paid from the quit and leaderboard counts.",
   "good": [
    "Tracking is in before the first full day, so nothing is lost",
    "First game each day is free, so step 3 should not be blocked by fish"
   ],
   "bad": [
    "51 games, 1 win: Circle Streak was too hard",
    "No funnel steps yet"
   ],
   "todo": [
    [
     "First read",
     "Mouse Dash day one (Nov 12 from 22:00 UTC), read on Nov 13 and Nov 14."
    ]
   ]
  },
  {
   "name": "First five minutes: is the player ready for each step (new)",
   "sub": "For accounts below Tier 2 on Nov 11: when a player can afford or reach the next step.",
   "before": "Nov 11, first read",
   "after": "Nov 11, players",
   "steps": [
    [
     "Joined (below Tier 2)",
     null,
     829
    ],
    [
     "Could afford the table upgrade",
     null,
     460
    ],
    [
     "Could afford the bait bowl",
     null,
     514
    ],
    [
     "Second stray was waiting",
     null,
     576
    ],
    [
     "Stalled 30 s waiting to start the first rescue",
     null,
     310
    ],
    [
     "Stalled 60 s waiting to start the first rescue",
     null,
     240
    ],
    [
     "Stalled 120 s waiting to start the first rescue",
     null,
     160
    ]
   ],
   "extra": "Average account seconds when ready: second stray waiting 73 s, table affordable 90 s, bowl affordable 105 s. Players reach each buy on time, so money is not what stops them. Session feedback thumbs: 8 answers (2 ok, 1 no, 5 skipped), too few to read. In-game feedback ask: shown 268 times, a face picked 102 times (38%). Other 30 s stalls: first move 159, five cats 147, second cat 145, rank up card 143, first window 79.",
   "good": [
    "Second stray is up at 73 s and both first buys are affordable by 105 s",
    "576 of 829 new accounts had a second stray waiting"
   ],
   "bad": [
    "First rescue is the step players stall on most: 160 waited over 2 minutes",
    "Session thumbs: only 8 answers"
   ],
   "todo": [
    [
     "First rescue",
     "Is a trapped cat up and pointed out right after the bait cat? Design-Agent is on it."
    ]
   ]
  }
 ]
};