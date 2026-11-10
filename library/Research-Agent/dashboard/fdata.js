window.FDATA={
 "title": "Catch a Cat Cafe funnels in detail",
 "asOf": "2026-11-10 11:00 UTC",
 "window": "Before = 22:10 read (Creator Hub, 7 days to Nov 9 20:00 UTC, 68 players). Now = Open Cloud, Nov 8 and 9 UTC (85 players). v482 (03:35 Nov 10) is not in either",
 "sampleNote": "85 players. Under 100, one player moves a step by about 1.2 points",
 "headline": "The catch and Tier 2 got better (62% first catch, 20% Tier 2). The biggest single drop is now the second cat: 21% leave right after the first customer, at about 77 s. On phones the first catch circle loses 23% of players.",
 "funnels": [
  {
   "name": "Onboarding: the tutorial step by step",
   "sub": "How many new players reach each tutorial step. \"Of start\" is the share of everyone who joined.",
   "before": "22:10, 68 players",
   "after": "now, 85 players",
   "steps": [
    [
     "Joined",
     68,
     85
    ],
    [
     "Loaded",
     67,
     84
    ],
    [
     "First move",
     61,
     76
    ],
    [
     "First cannon flight",
     55,
     70
    ],
    [
     "Near a stray",
     50,
     65
    ],
    [
     "Close enough to catch (prompt shown)",
     47,
     62
    ],
    [
     "First circle hit",
     41,
     54
    ],
    [
     "First catch",
     40,
     53
    ],
    [
     "Brought first cat home",
     40,
     53
    ],
    [
     "Cats served the first customer (automatic)",
     39,
     52
    ],
    [
     "Second cat",
     32,
     41
    ],
    [
     "Tutorial 3: bought a table upgrade",
     30,
     39
    ],
    [
     "Cats earned the first tip (automatic)",
     26,
     35
    ],
    [
     "Tutorial 5: put Kibble in the bowl",
     25,
     34
    ],
    [
     "First rescue started",
     20,
     28
    ],
    [
     "First rescue (not a tutorial step)",
     19,
     27
    ],
    [
     "Tamed or let go the bait cat",
     15,
     22
    ],
    [
     "Five cats",
     12,
     19
    ],
    [
     "Tier 2",
     10,
     17
    ],
    [
     "First park catch",
     7,
     13
    ]
   ],
   "extra": "By device (joined, first catch, second cat, Tier 2): Phone 47, 27 (57%), 22, 8. Tablet 20, 12 (60%), 8, 2. Computer 12, 9 (75%), 7, 4. Console 2, 2, 1, 1. Leavers (quit_state, 12): after first customer 3 (about 77 s), first bait 2 (332 s), catch started 2 (85 s), tutorial start 2.",
   "good": [
    "First catch 62%, ▲ 3 pts; Tier 2 20%, ▲ 5 pts",
    "First park catch 15%, ▲ 5 pts",
    "Everyone who catches brings the cat home and gets a customer served"
   ],
   "bad": [
    "First customer to second cat: 52 to 41 (21%), the biggest single drop",
    "Phone first circle: 35 start, 27 hit; computer 9 of 9",
    "Kibble in bowl to bait resolved: 34 to 22"
   ],
   "todo": [
    [
     "#2912 second cat",
     "After the first customer, point at the next stray right away (leavers quit about 77 s after it)."
    ],
    [
     "#2913 phone circle",
     "Wider first circle on phones, or auto-hit the first catch."
    ],
    [
     "Read v482 tomorrow",
     "First flight now lands by the stray: near_stray and first_catch should rise."
    ]
   ]
  },
  {
   "name": "First hour: how long new players stay",
   "sub": "Share of new players still in the game at each time mark (first session).",
   "before": "22:10, 64 players",
   "after": "now, 80 players",
   "steps": [
    [
     "Joined",
     64,
     80
    ],
    [
     "30 s",
     56,
     71
    ],
    [
     "60 s",
     50,
     63
    ],
    [
     "2 min",
     39,
     49
    ],
    [
     "5 min",
     19,
     28
    ],
    [
     "10 min",
     10,
     15
    ],
    [
     "20 min",
     5,
     9
    ],
    [
     "30 min",
     3,
     5
    ]
   ],
   "extra": "By device at 5 min and 10 min: Phone 29%, 20%. Tablet 47%, 5%. Computer 27%, 18%. 1 player reached 60 min (console).",
   "good": [
    "5 min 35% (▲ 5 pts), 20 min 11% (▲ 3 pts)",
    "Phones hold 84% at 60 s"
   ],
   "bad": [
    "2 to 5 min still loses 42%",
    "Tablet falls from 47% at 5 min to 5% at 10 min"
   ],
   "todo": [
    [
     "Tablet",
     "Check the tablet layout after the bait step (Laptop-Tester's tablet pass)."
    ],
    [
     "Restart cost",
     "3 restarts last night; check left_after_restart."
    ]
   ]
  }
 ]
};