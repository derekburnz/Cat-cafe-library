import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import os
for f in ["/usr/share/fonts/opentype/inter/Inter-Regular.otf","/usr/share/fonts/opentype/inter/Inter-SemiBold.otf","/usr/share/fonts/opentype/inter/Inter-Bold.otf"]:
    if os.path.exists(f): fm.fontManager.addfont(f)
plt.rcParams.update({"font.family":"Inter","font.size":11,"axes.edgecolor":"#d9d8d3","axes.labelcolor":"#52514e",
  "xtick.color":"#52514e","ytick.color":"#52514e","axes.spines.top":False,"axes.spines.right":False,
  "axes.grid":True,"grid.color":"#ecebe7","grid.linewidth":0.8,"axes.axisbelow":True,"figure.facecolor":"#fcfcfb","axes.facecolor":"#fcfcfb"})
BLUE,ORANGE,AQUA="#2a78d6","#eb6834","#1baf7a"
INK,INK2,MUTE="#0b0b0b","#52514e","#8a8983"
GOOD,BAD="#008300","#c62828"
OUT="/mnt/project-files/Growth-Agent/stats-2026-11-19/"
DELAY="Read Nov 19 12:50 UTC (7:50 AM ET). Creator Hub daily data still ends Nov 16 (Roblox delay). Funnels are the last day to 6:00 AM ET Nov 19. Live counters read from the games API at 12:51 UTC."

def page(title, sub):
    fig=plt.figure(figsize=(16,10),dpi=110)
    fig.text(0.04,0.955,title,fontsize=24,weight="bold",color=INK)
    fig.text(0.04,0.925,sub,fontsize=12,color=INK2)
    fig.text(0.04,0.015,DELAY,fontsize=10,color=MUTE)
    return fig

def tiles(fig, items, y=0.80, h=0.09):
    n=len(items); w=0.92/n
    for i,(lab,val,note,col) in enumerate(items):
        x=0.04+i*w
        ax=fig.add_axes([x,y,w-0.012,h]); ax.axis("off")
        ax.add_patch(plt.Rectangle((0,0),1,1,transform=ax.transAxes,color="#f2f1ed",zorder=0))
        ax.text(0.06,0.72,lab,fontsize=11,color=INK2,transform=ax.transAxes)
        ax.text(0.06,0.30,val,fontsize=22,weight="bold",color=INK,transform=ax.transAxes)
        ax.text(0.06,0.08,note,fontsize=9.5,color=col or MUTE,transform=ax.transAxes)

def bars(ax, labels, vals, color=BLUE, fmt="{:,}", title=""):
    b=ax.bar(labels, vals, color=color, width=0.62)
    for r,v in zip(b,vals):
        ax.text(r.get_x()+r.get_width()/2, r.get_height(), fmt.format(v), ha="center", va="bottom", fontsize=10, color=INK)
    ax.set_title(title, loc="left", fontsize=13, weight="bold", color=INK, pad=10)
    ax.grid(axis="x", visible=False)

import numpy as np
d=["Nov 9","Nov 10","Nov 11","Nov 12","Nov 13","Nov 14","Nov 15","Nov 16"]
# 1 STATS
fig=page("Stats","Engagement and retention, Creator Hub daily (to Nov 16) plus live counters this morning")
tiles(fig,[("DAU Nov 16","1,914","record; 1,409 was the old peak",GOOD),("Playtime per DAU","9.2 min","Nov 16; 12.6 on Nov 15",BAD),
 ("D1 retention","2.8%","newest cohort; 7-day avg 4.0%",BAD),("D7 retention","0.59%","7-day average",BAD),
 ("Likes","84%","54 up, 10 down",GOOD),("Visits","13,541","481 favourites; 6 playing now",None)])
ax=fig.add_axes([0.05,0.43,0.42,0.30]); bars(ax,d,[195,851,1122,1257,1409,1216,1026,1914],title="Daily active users")
ax=fig.add_axes([0.55,0.43,0.42,0.30]); bars(ax,d,[14.8,19.3,18.4,21.1,11.7,12.4,12.6,9.2],color=AQUA,fmt="{}",title="Playtime per DAU (min)")
ax.text(0.0,-0.16,"Nov 16 doubled DAU with ad traffic, which plays shorter, so time per player fell.",transform=ax.transAxes,fontsize=9.5,color=MUTE)
c=["Nov 9","Nov 10","Nov 11","Nov 12","Nov 13","Nov 14","Nov 15"]
ax=fig.add_axes([0.05,0.07,0.42,0.27]); bars(ax,c,[3.74,5.13,6.54,4.70,2.74,2.66,2.76],color=ORANGE,fmt="{}%",title="D1 retention by first-play day (Creator Hub label)")
pt=["moved","30 s","1 m","2 m","3 m","5 m","10 m","15 m","30 m","1 h"]; pv=[1631,1425,1244,935,721,437,217,125,47,20]
pp=[100*a/1758 for a in pv]
ax=fig.add_axes([0.55,0.07,0.42,0.27]); b=ax.bar(pt,pp,color=BLUE,width=0.6)
for r,val in zip(b,pp): ax.text(r.get_x()+r.get_width()/2,val+1,f"{val:.0f}%",ha="center",fontsize=9.5,color=INK)
ax.set_title("Time played, last day (playtime_v1, 1,758 joins)",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="x",visible=False)
fig.savefig(OUT+"1_stats.png"); plt.close(fig)

# 2 MONEY
fig=page("Money (private, Library only)","Robux and payers, Creator Hub daily to Nov 16, store funnel last day")
tiles(fig,[("Robux, 7 days","2,179","Nov 10 to 16",None),("Payer conversion","0.68%","7-day avg, 69th pct of sims",GOOD),
 ("Robux per payer","36.3","7-day avg, 33rd pct",None),("Payers, 7 days","60","9 on Nov 16",None),("Store buys, last day","1","store_v1 completed; 8 on Nov 17",BAD)])
ax=fig.add_axes([0.05,0.40,0.42,0.33]); bars(ax,d,[70,19,1116,303,311,139,44,247],color=BLUE,title="Robux per day")
ax=fig.add_axes([0.55,0.40,0.42,0.33]); bars(ax,d,[1,5,18,18,4,3,3,9],color=ORANGE,fmt="{}",title="Paying users per day")
ax=fig.add_axes([0.13,0.07,0.34,0.25])
s_=["Opened","Tab viewed","Buy pressed","Prompt closed","Completed"]; now=[180,87,18,18,1]; old=[340,179,25,21,8]
y=np.arange(len(s_))[::-1]
ax.barh(y+0.2,old,0.38,color="#c9c8c2",label="Nov 17 read"); ax.barh(y-0.2,now,0.38,color=AQUA,label="Nov 19 read")
for yy,v in zip(y,now): ax.text(v+4,yy-0.2,f"{v}",va="center",fontsize=10,color=INK)
for yy,v in zip(y,old): ax.text(v+4,yy+0.2,f"{v}",va="center",fontsize=9,color=MUTE)
ax.set_yticks(y,s_); ax.legend(frameon=False,fontsize=9.5,loc="lower right")
ax.set_title("Store funnel, last day (store_v1)",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="y",visible=False)
fig.text(0.55,0.29,"Read",fontsize=13,weight="bold",color=INK)
fig.text(0.55,0.08,"Nov 16 Robux 247 from 9 payers, best day since Nov 13.\nPayer conversion 0.68% sits above the median simulator.\nStore opens halved (340 to 180) and only 1 of 18 buy\npresses finished in the last day: 17 closed the prompt.\nRead it again at the Thursday store read before acting;\none day of 18 presses is a small sample.",fontsize=11,color=INK2,linespacing=1.5)
fig.savefig(OUT+"2_money_private.png"); plt.close(fig)

# 3 FUNNELS
fig=page("Funnels","onboarding_v9, last day, 1,774 players (share of joined who reach each step)")
steps=["Joined","Moved","Bowl hint","Bowl opened","Cat tamed","Cannon","First stray","First catch","Rank up","Tier 2","Park","Park catch","Tier 3 ready","Tier 3","Tier 4"]
allv=[1774,1636,1473,1418,1304,1203,1054,937,768,750,638,358,195,168,92]
pv=[100*a/1774 for a in allv]
ax=fig.add_axes([0.05,0.40,0.92,0.42])
b=ax.bar(steps,pv,color=BLUE,width=0.62)
for r,val,n in zip(b,pv,allv): ax.text(r.get_x()+r.get_width()/2,val+1,f"{val:.0f}%\n{n:,}",ha="center",fontsize=9,color=INK)
ax.set_ylim(0,115); ax.set_ylabel("% of joined"); ax.grid(axis="x",visible=False); ax.tick_params(axis="x",labelsize=9.5)
ax.annotate("Biggest drops: park catch 44%\nand tier 3 ready 46%",xy=(11.3,22),xytext=(11.6,62),fontsize=10.5,color=BAD,arrowprops=dict(arrowstyle="->",color=BAD))
ax.set_title("Onboarding v9 milestones, all devices",loc="left",fontsize=13,weight="bold",color=INK,pad=10)
ax=fig.add_axes([0.05,0.10,0.50,0.22])
devs=["Phone","Tablet","PC","Console"]
bh=[8.9,11.7,5.8,17.4]; can=[7.9,5.7,10.3,10.6]; st=[11.4,12.2,3.9,8.9]; pk=[16.7,16.9,2.8,8.1]
x=np.arange(4); w=0.2
for i,(v,lab,col) in enumerate([(bh,"Bowl hint",BLUE),(can,"Cannon",AQUA),(st,"First stray",ORANGE),(pk,"Tier 2 to Park",BAD)]):
    bb=ax.bar(x+(i-1.5)*w,v,w-0.02,color=col,label=lab)
    for r,val in zip(bb,v): ax.text(r.get_x()+r.get_width()/2,val+0.4,f"{val:.0f}",ha="center",fontsize=8.5,color=INK)
ax.set_xticks(x,[f"{a}\n{n}" for a,n in zip(devs,["999","516","149","101"])]); ax.legend(frameon=False,fontsize=9.5,ncol=4,loc="upper left"); ax.set_ylim(0,22)
ax.set_title("Step loss % by device (full table in funnel-by-device-early.png)",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="x",visible=False)
fig.text(0.60,0.29,"Read",fontsize=13,weight="bold",color=INK)
fig.text(0.60,0.07,"Early leaks hit every device: bowl hint loses 10%,\ncannon 8%. Not a device bug.\nTouch only: first stray (11 to 12% vs 4% on PC) and\ntier 2 to Park (17% vs 3% on PC).\nTablet only: rank up popup loses 17%.\nPark catch to Tier 3 still the largest drop: 358 to 168.\n25% still playing at 5 minutes (29% on Nov 17).",fontsize=11,color=INK2,linespacing=1.5)
fig.savefig(OUT+"3_funnels.png"); plt.close(fig)

# 4 HOME
fig=page("Home recs and sources","Home read from Nov 13, when Home impressions started")
tiles(fig,[("Home play rate Nov 16","1.20%","41 plays / 3,406 seen",GOOD),("Nov 15","1.25%","58 / 4,623",GOOD),("Nov 14","1.07%","88 / 8,192",None),
 ("Nov 13","0.37%","41 / 10,962",None),("Play-through rate","0.43%","7-day avg, 5th pct of sims",BAD)])
hd=["Nov 13","Nov 14","Nov 15","Nov 16"]
ax=fig.add_axes([0.05,0.43,0.27,0.30]); bars(ax,hd,[10962,8192,4623,3406],title="Home impressions (users)")
ax=fig.add_axes([0.37,0.43,0.27,0.30]); bars(ax,hd,[41,88,58,41],color=AQUA,fmt="{}",title="Home plays (users)")
ax=fig.add_axes([0.73,0.43,0.24,0.30])
srcs=["Sponsored ads","Friends","Continue play","Other","Home"]; sv=[1655,112,94,60,41]
ax.barh(srcs[::-1],sv[::-1],color=BLUE,height=0.55)
for i,x_ in enumerate(sv[::-1]): ax.text(x_+15,i,f"{x_:,}",va="center",fontsize=10,color=INK)
ax.set_title("Players by source, Nov 16",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="y",visible=False)
fig.text(0.05,0.30,"Read",fontsize=13,weight="bold",color=INK)
fig.text(0.05,0.08,"Home impressions keep falling (10,962 to 3,406 in four days) while the play rate holds at 1.2%,\nso Roblox is showing us to fewer people, not fewer people clicking.\nAds brought 84% of Nov 16 players (1,655 of 1,962). Friends 112 is the best day yet.\nPlay-through rate (Roblox's own Home signal) is 0.43%, 5th percentile for simulators: it is the number\nthat decides more Home impressions, and it moves with D1 and playtime, so the funnel fixes are the lever.",fontsize=11.5,color=INK2,linespacing=1.6)
fig.savefig(OUT+"4_home_sources.png"); plt.close(fig)

# 5 ADS
fig=page("Ads","Ads Manager 12:55 UTC Nov 19, change since the 16:40 UTC Nov 17 baseline, plus live visits")
tiles(fig,[("Visits since baseline","+987","12,554 to 13,541, 20:33 to 12:51 UTC",None),("CTR on new traffic","3.7% / 3.3%","Nov 11 / Nov 16 campaign",GOOD),
 ("Spend since baseline","56.74 USD","28.20 Nov 11, 28.54 Nov 16",None),("Play attribution lag","up to 48 h","Ads Manager note",BAD)])
ax=fig.add_axes([0.05,0.40,0.90,0.30]); ax.axis("off")
rows=[["Campaign","Status now","Spend added","Clicks added","CTR on new","Plays added (lagging)"],
 ["Nov 11 Female Plays 18+","Learning (running)","28.20 USD","5,250","3.7%","68"],
 ["Nov 16 Female 18+ Plays","Inactive","28.54 USD","4,765","3.3%","29"],
 ["Nov 11 Female Engagement","Paused","0","0","","32 late"]]
tb=ax.table(cellText=rows[1:],colLabels=rows[0],loc="upper left",cellLoc="left",colLoc="left")
tb.auto_set_font_size(False); tb.set_fontsize(11.5); tb.scale(1,2.3)
for (r,c_),cell in tb.get_celld().items():
    cell.set_edgecolor("#e4e3de"); cell.set_facecolor("#fcfcfb" if r else "#f2f1ed")
    if r==0: cell.set_text_props(weight="bold")
ax.set_title("Campaigns",loc="left",fontsize=13,weight="bold",color=INK)
fig.text(0.05,0.30,"Plan from today (your rule: judge spend against live visits, not dashboard CPP)",fontsize=13,weight="bold",color=INK)
fig.text(0.05,0.08,"Thu Nov 19 9 AM ET to Fri 9 AM: Nov 16 Female 18+ only (right now Nov 16 is Inactive and Nov 11 is running).\nFri Nov 20 9 AM to Sat 9 AM: Nov 11 Female Plays 18+ only.\nSat Nov 21 9 AM to Sun 9 AM: Nov 16 again, to check.\nEach day: visits added per dollar from the live counter, then settled CPP two days later.\nAds hold the player count for Home recs; they are not meant to pay back.",fontsize=11.5,color=INK2,linespacing=1.6)
fig.savefig(OUT+"5_ads.png"); plt.close(fig)

# 6 GOOD BAD TODO
fig=page("What is good, what is bad, what to do","Calls from this morning's read")
cols=[("Doing good",GOOD,["Record DAU 1,914 on Nov 16 (ads plus friends)","Friends brought 112 players on Nov 16, best day yet","Home play rate holds at 1.2% (bar is 0.5%)","84% likes, 481 favourites","Payer conversion 0.68%, 69th pct of simulators","first_move and load hold on every device"]),
 ("Doing bad",BAD,["Playtime per DAU 9.2 min on Nov 16","D1 4.0% 7-day avg (16th pct), newest 2.8%","Only 25% still playing at 5 minutes","Park catch to Tier 3 loses 53% (358 to 168)","Home impressions down to 3,406 a day","Store: 1 of 18 buy presses finished in the last day"]),
 ("What to do",BLUE,["1. Bowl hint: 10% leave on every device","2. Cannon: 8% leave before getting in","3. Touch: first stray and tier 2 to Park","4. Tablet: rank up popup loses 17%","5. Run the one-campaign ad blocks from 9 AM","6. Store read today: why 17 of 18 closed the prompt"])]
for j,(h,c_,items) in enumerate(cols):
    ax=fig.add_axes([0.04+j*0.31,0.08,0.295,0.78]); ax.axis("off")
    ax.add_patch(plt.Rectangle((0,0),1,1,transform=ax.transAxes,color="#f2f1ed"))
    ax.add_patch(plt.Rectangle((0,0.98),1,0.02,transform=ax.transAxes,color=c_))
    ax.text(0.05,0.92,h,fontsize=16,weight="bold",color=INK,transform=ax.transAxes)
    for i,it in enumerate(items):
        ax.text(0.05,0.82-i*0.13,it,fontsize=11.5,color=INK,transform=ax.transAxes,wrap=True)
fig.savefig(OUT+"6_good_bad_todo.png"); plt.close(fig)
print("ok")
