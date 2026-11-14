from make import *
U,D,E=UP,DN,EQ
pages={}
pages['1-overview-home-recs']=page("How we're doing","Stats recap, 12:05 UTC Nov 14. Creator Hub numbers run 1 to 2 days behind.",
[("Visits","5,293",U+" 2,461 since Nov 12 night"),("Favourites","280",U+" 140, doubled"),("Likes","82%",U+" 32 up, 7 down (was 81%)"),
 ("Avg playtime (7 day)","18.4 min",U+" 92nd percentile"),("Day 1 return","6.5%",U+" from 1.4% (Nov 9 players)"),("Payer conversion","1.07%",U+" 93rd percentile")],
[("What Home recommendations rank on",[
 E+" <b>Home is not sending players yet.</b> It has shown us to a few people a day but no Home plays, so all 8 Home signal boxes on Creator Hub read \"--\". Our own numbers stand in below.",
 U+" <b>Playtime:</b> 18.4 min a player (92nd), genre middle 12.5. Was 14.8 on Nov 10.",
 U+" <b>Play days (coming back):</b> day 1 return 1.4%, 3.7%, 5.1%, 6.5% for Nov 9, 10, 11, 12 players. Rising every day, still under the genre middle of 8.2%.",
 U+" <b>Qualified sessions:</b> 48% of new players play 5 minutes (was 35% on Nov 9).",
 D+" <b>First play bounce:</b> 23% leave in the first minute, 12% before they move. This is the next thing to fix.",
 E+" <b>Spend days and Robux per user:</b> lots of buyers (93rd) but small buys (48 Robux a payer, 18th). Today's price rise and Today's Deal go after this.",
 E+" <b>Co-play days:</b> friend join notes went on at 11:54 today. First read Nov 16.",
 E+" <b>Play through rate:</b> 0% because it only counts Home players. It fills once Home sends some."])],
"Read from Creator Hub and the public counters 11:55 to 12:05 UTC Nov 14. Day 7 left out for now. Ages 13 to 15 can play since 00:56 UTC Nov 14.")
pages['2-ab-tests']=page("A/B test: the intro","Test intro_abc_nov13: full intro, short intro, no intro. New players only. Running since 22:21 UTC Nov 13, decision Nov 27.",
[("Full intro (now)","9.9 min","playtime, 30 players"),("Short intro","10.6 min",U+" 7% vs full"),("No intro","7.6 min",D+" 23% vs full")],
[("What it says so far",[
 U+" <b>Short intro is ahead:</b> 10.6 minutes against 9.9 for the full one.",
 D+" <b>No intro is worst:</b> 7.6 minutes. An early hint that some intro helps players stay.",
 E+" <b>Too early to call.</b> About 30 players per group in the first read, and Roblox has not reached confidence. Day 1 return per group shows from Nov 15.",
 E+" <b>Spending:</b> one buyer, in the no intro group. Noise at this size."]),
 ("Changes measured before and after (not A/B)",[
 E+" Quiet start, fewer early pop-ups: on since 22:00 UTC Nov 13.",
 E+" Tier 2 sooner (4 kinds, 7,500 coins): live 04:45 UTC today.",
 E+" Bait bowl from the start, 250 coins: live 09:35 UTC today.",
 E+" Friend join notes: on 11:54 UTC today.",
 E+" First reads of today's changes on Nov 15, when Roblox fills Nov 14."])],
"Experiment page read 12:00 UTC Nov 14 (metrics last updated about 11:55 UTC). The old 50/50 intro split was replaced by this test.")
def bars(rows):
    s='<table><tr><th>Step (Nov 13, 1,074 new players)</th><th>Players</th><th>Share</th><th></th></tr>'
    for n,v,p in rows: s+=f'<tr><td>{n}</td><td>{v:,}</td><td>{p}%</td><td style="width:300px;text-align:left"><span class=bar style="width:{p*3}px"></span></td></tr>'
    return s+'</table>'
pages['3-funnels']=page("New player funnels","First full day of the new funnels (Nov 13). Arrows compare with the Nov 9 baseline.",
[("First catch","80%","of new players"),("Reach Tier 2","42%",U+" from 20%"),("Play 5 minutes","48%",U+" from 35%")],
[("Onboarding, step by step",bars([("Loaded in",1040,96),("First move",959,89),("First catch",862,80),("Second cat",683,63),("Bait cat done",663,61),("Tier 2",454,42),("Tier 3",280,26),("Tier 4",134,12)])),
 ("Points",[
 U+" <b>Bait cat:</b> 99% finish it (663 of 670). Was 65%.",
 U+" <b>Tier 2:</b> 42% of new players, was 20%. Tier 2 sooner went live today, read Nov 15.",
 U+" <b>Store:</b> 517 opens, 29 Buy presses, 11 bought (Nov 12: 465, 22, 9).",
 D+" <b>Second cat:</b> 160 players (18%) stop after the first cat gets a job, with no window or hint on screen. Bait bowl from the start (live 09:35 today) aims here.",
 D+" <b>Bait cat to Tier 2</b> loses 31%, the biggest single drop.",
 D+" <b>Phones lag:</b> first catch 77% on phone against 85% on PC, second cat 59% against 70%.",
 E+" Playtime: 35% reach 10 min, 18% reach 30 min, 9% reach 1 hour. 35% of collectors reach a Mythical, 3 found a Secret cat."])],
"Analytics run for Nov 13 UTC (read 11:10 UTC Nov 14). Nov 9 baseline was 85 players, so compare direction, not decimals.")
pages['4-sales']=page("Sales","Whole life of the game, Robux after fees, read 12:00 UTC Nov 14.",
[("Robux earned","1,689",U+" 837 since Nov 12 (852)"),("Sales","70",U+" 42 since Nov 12 (28)"),("Robux per payer","48",D+" 18th percentile")],
[("Points",[
 U+" <b>Since last night (19:35 UTC):</b> 7 more sales and 243 more Robux.",
 U+" <b>Last 3 days</b> players spent 1,648 Robux before fees: passes 930, products 683, private servers 35.",
 E+" <b>2x Money</b> is the top seller (40 sales) but only made 136 Robux, about 3 each at the old price. New prices since 11:53 today: 2x 25, 3x 59, 4x 99.",
 U+" <b>Cafe Pass</b> sold its second (315 Robux). Starter Bundle 5 sales (350).",
 E+" 3x Money 6 sales (82), VIP 6 (92), 4x Money 3 (51). Long Nap 1 is the top earner (139).",
 U+" <b>Buyers:</b> 1.07% of players pay (93rd), well above the genre middle of 0.38%.",
 D+" <b>Spend per buyer:</b> 48 Robux (18th), genre middle 65. The fix is bigger buys, not more pop-ups.",
 E+" <b>Coming:</b> Today's Deal (a reason to buy on more days), the Starter Bundle card after 10 to 15 min, and \"New today\" on update days. Each has an off switch if new player numbers drop.",
 E+" <b>Price check Nov 17:</b> money pass Robux per day against the old prices."])],
"Creator Hub Passes and Developer products Analytics tabs, last 28 days (the whole life of the game).")
for k,v in pages.items(): open(k+'.html','w').write(v)
print(list(pages))
