from make import *
U,D,E=UP,DN,EQ
P={}
P['1-overview']=page("How we're doing","Stats update, 17:50 UTC Nov 14. Arrows compare with the 12:05 UTC update unless a line says otherwise.",
[("Visits","5,787",U+" 494 since 12:05"),("Favourites","287",U+" 7"),("Likes","82%",D+" 31 up, 7 down (1 up vote gone)"),
 ("New players (Nov 13)","1,169",U+" 99 vs Nov 12"),("Playtime a player (Nov 13)","21.1 min",U+" from 18.4"),("Returning players (Nov 13)","88",U+" from 52")],
[("Points",[
 U+" <b>Nov 13 was our best day yet:</b> 1,169 new players, 21.1 minutes a player and 17.4 minute sessions (Nov 12: 1,070, 18.4, 15.2).",
 U+" <b>Coming back:</b> day 1 return 1.4%, 3.7%, 5.1%, 6.5% for Nov 9 to 12 players. Still under the genre middle of 8.2%, but up every day.",
 U+" <b>Returning players</b> went 12, 52, 88 a day from Nov 11 to 13.",
 D+" <b>Today is quiet:</b> 18 players online on average so far against 26 in the same hours yesterday (down 31%), and sessions ending today average 10.3 minutes against 18.3.",
 E+" <b>Why:</b> every old ad campaign is paused or finished, and the two new ones only start at 18:00 UTC. Ages 13 to 15 joined at 00:56 UTC and play shorter, and the easier tiers went out at 17:19. Tomorrow's read splits these.",
 E+" <b>Home recommendations:</b> still not sending players, so its 8 signal boxes read \"--\". More ad players and a longer playtime are what push it.",
 E+" <b>Day 7 return</b> has no value yet. The first real read is Nov 17."])],
"Public counters 17:48 UTC; Creator Hub daily metrics to Nov 13 and hourly to 17:00 UTC Nov 14.")
P['2-ab-tests']=page("A/B tests and changes","Test intro_abc_nov13: full intro, short intro, no intro. New players only. Running since 22:21 UTC Nov 13, decision Nov 27.",
[("Full intro (now)","9.0 min","playtime, was 9.9"),("Short intro","9.7 min",U+" 8% vs full (was 7%)"),("No intro","7.3 min",D+" 19% vs full (was 23%)")],
[("Points",[
 U+" <b>Short intro still leads</b> and its lead grew a little, from 7% to 8%.",
 D+" <b>No intro stays worst</b> at 19% less playtime. If it holds to Nov 17, drop that arm and run full against short.",
 E+" <b>Not called yet:</b> about 30 players a group so far. Roblox has not reached confidence, and day 1 return per group starts Nov 15.",
 E+" <b>Spending:</b> one buyer, in the no intro group. Noise at this size."]),
 ("Before and after changes (not A/B)",[
 E+" Quiet start (fewer early pop-ups): on since 22:00 UTC Nov 13. First full day read Nov 15.",
 E+" Bait bowl from the start: 09:35 UTC today. Friend join notes: 11:54 UTC today.",
 E+" New money pass prices (2x 25, 3x 59, 4x 99): 11:53 UTC today. Today's Deal: 15:18 UTC.",
 E+" Easier tiers (Tier 2 at 3 kinds, Tiers 3 to 7 cheaper): new servers 17:19 UTC. Clean \"after\" starts with the 22:00 UTC restart.",
 E+" First reads of all of today's changes on Nov 15, when Roblox fills Nov 14."])],
"Experiment metrics last updated 17:45 UTC Nov 14.")
def bars(rows):
    s='<table><tr><th>Step (Nov 13, 1,074 new players)</th><th>Players</th><th>Share</th><th></th></tr>'
    for n,v,p in rows: s+=f'<tr><td>{n}</td><td>{v:,}</td><td>{p}%</td><td style="width:300px;text-align:left"><span class=bar style="width:{p*3}px"></span></td></tr>'
    return s+'</table>'
P['3-funnels']=page("New player funnels","Nov 13 is still the newest full day (Roblox fills Nov 14 overnight). Arrows compare with the Nov 9 baseline.",
[("First catch","80%",E+" same as Nov 12"),("Reach Tier 2","42%",U+" from 20%"),("Play 5 minutes","48%",U+" from 35%")],
[("Onboarding, step by step",bars([("Loaded in",1040,96),("First move",959,89),("First catch",862,80),("Second cat",683,63),("Bait cat done",663,61),("Tier 2",454,42),("Tier 3",280,26),("Tier 4",134,12),("Tier 5",70,6.5)])),
 ("Points",[
 U+" <b>Bait cat:</b> 99% finish it (was 65%).",
 D+" <b>Second cat:</b> 18% stop after the first cat gets a job. The bait bowl at the start (09:35 today) aims at this.",
 D+" <b>Bait cat to Tier 2</b> loses 31%, the biggest drop. Tier 2 at 3 kinds went out at 17:19 for exactly this.",
 D+" <b>Phones lag:</b> first catch 77% on phone against 85% on PC.",
 E+" <b>Tier reach</b> Nov 13: Tier 3 26%, Tier 4 12.5%, Tier 5 6.5%, Tier 7 0.3%. This is the baseline for the easier tiers."])],
"Analytics run for Nov 13 UTC. Next funnel read Nov 15 with the first day of the bowl start and quiet start.")
ads='<table><tr><th>Campaign (all off now)</th><th>Spent</th><th>Plays</th><th>Per play</th><th>Min a play</th><th>CTR</th></tr>'
for r in [("18+ Plays Nov 10","50.64 cr","714","0.071","13.0","1.7%"),("Launch Test Nov 8","$46.88","485","0.097","11.8","1.6%"),("Nov 9","$20.86","207","0.101","12.5","1.6%"),("Female Plays 18+","$50.97","477","0.107","10.5","3.0%"),("Female Engagement","$37.15","180","0.206","12.2","2.4%"),("18+ Engagement Nov 10","67.73 cr","324","0.209","14.5","1.6%")]:
    ads+='<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>'
ads+='</table>'
P['4-ads']=page("Ads overall","All six old campaigns, whole life, from Ads Manager (view only) 17:52 UTC Nov 14.",
[("Spent (USD + credit)","$274","$155.59 + 118.36 credit"),("Plays","2,387","1.2m ads shown"),("Cost a play","$0.115","12.4 min a play")],
[("By campaign",ads),("Points",[
 U+" <b>Plays campaigns win:</b> $0.09 a play against $0.21 for Engagement, with the same minutes a play. Both new campaigns are Plays.",
 U+" <b>Best single campaign:</b> 18+ Plays Nov 10, $0.071 a play and 154 hours played.",
 E+" <b>Female ads</b> got the most clicks (3.0%) but cost more a play ($0.107). Clicks don't predict plays.",
 D+" <b>Ads barely pay back yet:</b> Ads Manager credits ad players with about $2.50 of purchases against $274 spent. Ads buy players for Home ranking, not sales.",
 E+" <b>Now:</b> the old campaigns are off, which is part of today's quiet day. The new pair start 18:00 UTC: Female (cute ads, about 10 credit a day for 7 days) and All ($20 a day, action ads). First read Nov 17."])],
"Ad earnings and plays can lag up to 48 hours.")
P['5-monetization']=page("Monetization","Robux spent by players before fees. Arrows compare with the 12:05 UTC update.",
[("Robux spent (3 days)","1,746",U+" 98 since 12:05"),("Sales (all time)","73",U+" 3 since 12:05"),("Payer conversion (28 day)","1.19%",U+" from 1.07%"),
 ("Paying users (Nov 13)","18","same as Nov 12"),("Robux a payer (28 day)","35",D+" from 48"),("Robux a daily player","0.42","28 day average")],
[("Points",[
 U+" <b>More people buy:</b> 1.19% of players pay, about 3 times the genre middle of 0.38%.",
 D+" <b>But they buy small:</b> 35 Robux a payer over 28 days, down from 48. Nov 13's 18 payers spent about 17 each.",
 E+" <b>Top sellers:</b> 2x Money 40 sales (136 Robux), VIP 7, 3x Money 6, Starter Bundle 5 (350), Cafe Pass 2 (315). Long Nap is the top earner (139).",
 E+" <b>New money pass prices</b> (2x 25, 3x 59, 4x 99, since 11:53): no money pass sales yet at the new prices in 6 hours. Too early to judge; read Nov 17.",
 D+" <b>Outfit packs</b> (Space, Chef, Winter, Stylish, 99 each, on sale 13:20): no sales yet. They get the in-game \"New today\" slot with tonight's update.",
 E+" <b>Today's Deal</b> (on since 15:18): no sale yet.",
 U+" <b>Starter Bundle</b> store text now lists everything it gives (Sprinkles the Epic cat, 2x money, potions, sign)."])],
"Creator Hub Monetization Overview, Passes and Developer products tabs, read 17:55 UTC Nov 14.")
P['6-summary']=page("Summary","What's working, what isn't and what to do next.",[],
[("Doing well",[
 U+" Nov 13 was the best day: 1,169 new players and 21 minutes a player.",
 U+" Day 1 return and returning players go up every day.",
 U+" Half of new players play 5 minutes, and 42% reach Tier 2 (was 20%).",
 U+" 1.19% of players buy something, about 3 times the genre middle.",
 U+" The short intro is ahead in the A/B test."]),
 ("Doing badly",[
 D+" Today is down a third on players online, most likely because no ads ran today.",
 D+" Buyers spend little: 35 Robux each. No sales yet at the new pass prices, on outfit packs or on Today's Deal.",
 D+" Home recommendations still send nobody.",
 D+" 18% stop at the second cat, and 31% between the bait cat and Tier 2.",
 D+" Phones trail PC by 8 points at the first catch."]),
 ("Suggestions",[
 E+" <b>Never leave ads fully off.</b> Keep at least one campaign running between campaigns, so players don't dip while new ones wait to start.",
 E+" <b>Hold prices until Nov 17.</b> Six hours with no pass sales is too soon to judge. If money pass Robux a day falls below the old prices by Nov 17, go back to 15/39/69.",
 E+" <b>Show the outfit packs</b> on the update screen tonight and in a post. They have been on sale 4 hours with no buyer.",
 E+" <b>Drop the no intro arm</b> on Nov 17 if it is still last, to reach a call on full against short sooner.",
 E+" <b>Phone first catch</b> stays the biggest early fix: bigger catch circle or reach on touch."])],
"Next full update: Nov 15 after Roblox fills Nov 14 (first read of the bowl start, quiet start and easier tiers).")
for k,v in P.items(): open(k+'.html','w').write(v)
print(list(P))
