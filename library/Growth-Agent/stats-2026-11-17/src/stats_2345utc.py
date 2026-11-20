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
OUT="/mnt/project-files/Growth-Agent/stats-2026-11-17/"
DELAY="Roblox analytics reporting delay (Nov 17): Creator Hub daily data ends Nov 15. Funnels are last 24 h and may be incomplete. No calls from Nov 16-17 dips."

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

# 1 STATS
fig=page("Stats","Engagement and retention, Creator Hub daily (to Nov 15) plus live player counts tonight")
tiles(fig,[("DAU Nov 15","1,026","peak 1,409 on Nov 13",None),("Playtime per DAU","12.6 min","Nov 15; was 21.1 on Nov 12",BAD),
 ("D1 retention","2.7%","Nov 14-15 cohorts; 6.5% on Nov 12",BAD),("D7 retention","0.63%","56-day average",BAD),
 ("Likes","82%","47 up, 10 down",GOOD),("Visits","10,551","424 favourites",None)])
d=["Nov 8","Nov 9","Nov 10","Nov 11","Nov 12","Nov 13","Nov 14","Nov 15"]
ax=fig.add_axes([0.05,0.43,0.42,0.30]); bars(ax,d,[149,195,851,1122,1257,1409,1216,1026],title="Daily active users")
ax=fig.add_axes([0.55,0.43,0.42,0.30]); bars(ax,d,[12.9,14.8,19.3,18.4,21.1,11.7,12.4,12.6],color=AQUA,fmt="{}",title="Playtime per DAU (min)")
ax.text(0.0,-0.16,"Auto rejoin from Nov 12 15:47 UTC splits visits, so Nov 13+ is not like for like with earlier days.",transform=ax.transAxes,fontsize=9.5,color=MUTE)
c=["Nov 10","Nov 11","Nov 12","Nov 13","Nov 14","Nov 15"]
ax=fig.add_axes([0.05,0.07,0.42,0.27]); bars(ax,c,[3.74,5.13,6.54,4.70,2.74,2.66],color=ORANGE,fmt="{}%",title="D1 retention by first-play day")
t=["15:52","19:51","20:20","20:32 restart","20:40","20:47","22:00","22:13 restart","22:21"]
ax=fig.add_axes([0.55,0.07,0.42,0.27]); bars(ax,t,[7,14,15,15,16,14,9,5,6],fmt="{}",title="Players online tonight (UTC)")
ax.tick_params(axis="x",labelsize=8.5)
fig.savefig(OUT+"1_stats.png"); plt.close(fig)

# 2 MONEY (private)
fig=page("Money (private, Library only)","Robux and payers, Creator Hub daily to Nov 15 (Nov 16 worked out from the 7-day total)")
tiles(fig,[("Robux, 7 days","2,002","Nov 10 to 16",None),("Payer conversion","0.73%","7-day average",None),
 ("Robux per payer","38.5","7-day average",None),("Robux per DAU","0.28","7-day average",None),("Store buys, last 24 h","8","store_v1 completed (live)",GOOD)])
dd=["Nov 9","Nov 10","Nov 11","Nov 12","Nov 13","Nov 14","Nov 15","Nov 16"]
ax=fig.add_axes([0.05,0.40,0.42,0.33]); bars(ax,dd,[70,19,1116,303,311,139,44,70],color=BLUE,title="Robux per day")
ax=fig.add_axes([0.55,0.40,0.42,0.33]); bars(ax,dd[:-1],[1,5,18,18,4,3,3],color=ORANGE,fmt="{}",title="Paying users per day")
ax=fig.add_axes([0.13,0.07,0.34,0.25])
src=["Passes","Dev products","Private servers"]; v=[1109,858,35]
ax.barh(src[::-1],v[::-1],color=BLUE,height=0.55)
for i,x in enumerate(v[::-1]): ax.text(x+15,i,f"{x:,}",va="center",fontsize=10,color=INK)
ax.set_title("Robux by source, 7 days",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="y",visible=False)
ax=fig.add_axes([0.55,0.07,0.42,0.25])
s=["Opened","Tab viewed","Buy pressed","Prompt closed","Completed"]; sv=[340,179,25,21,8]
ax.barh(s[::-1],sv[::-1],color=AQUA,height=0.55)
for i,x in enumerate(sv[::-1]): ax.text(x+4,i,f"{x}",va="center",fontsize=10,color=INK)
ax.set_title("Store funnel, last 24 h (store_v1, storeRework on)",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="y",visible=False)
fig.savefig(OUT+"2_money_private.png"); plt.close(fig)

# 3 FUNNELS
fig=page("Funnels","onboarding_v9, last 24 h by device (share of players who joined), plus time played")
steps=["Joined","Bowl opened","Bowl cat tamed","Alley","First catch","Rank up pressed","Park","Park catch","Tier 3","Tier 4"]
dev={"Phone (219)":[219,171,161,146,108,88,80,42,19,7],"Tablet (144)":[144,117,104,103,88,67,55,34,10,4],"Computer (60)":[60,53,49,48,40,34,32,28,16,12]}
ax=fig.add_axes([0.05,0.40,0.92,0.42])
import numpy as np
x=np.arange(len(steps)); w=0.26
for i,(k,col) in enumerate(zip(dev,[BLUE,ORANGE,AQUA])):
    v=[100*a/dev[k][0] for a in dev[k]]
    b=ax.bar(x+(i-1)*w,v,w-0.02,color=col,label=k)
    for r,val in zip(b,v):
        if r.get_x()>0.5: ax.text(r.get_x()+r.get_width()/2,val+1,f"{val:.0f}",ha="center",fontsize=8.5,color=INK)
ax.set_xticks(x,steps); ax.set_ylim(0,108); ax.set_ylabel("% of joined"); ax.grid(axis="x",visible=False)
ax.legend(frameon=False,loc="upper right",fontsize=11)
ax.annotate("Biggest leak: park catch to Tier 3\nall devices 118 to 49",xy=(7.55,26),xytext=(7.9,62),fontsize=10.5,color=BAD,arrowprops=dict(arrowstyle="->",color=BAD))
ax.set_title("Onboarding v9 (477 players; all: 73% tame, 45% rank up, 25% park catch, 10% Tier 3)",loc="left",fontsize=13,weight="bold",color=INK,pad=10)
ax=fig.add_axes([0.05,0.07,0.55,0.25])
pt=["30 s","1 m","2 m","5 m","10 m","15 m","30 m","1 h","2 h"]; pv=[1530,1314,1001,542,327,231,105,40,10]
pp=[100*a/1866 for a in pv]
b=ax.bar(pt,pp,color=BLUE,width=0.6)
for r,val in zip(b,pp): ax.text(r.get_x()+r.get_width()/2,val+1,f"{val:.0f}%",ha="center",fontsize=9.5,color=INK)
ax.set_title("Time played, last 24 h (playtime_v1, 1,866 joins)",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="x",visible=False)
fig.text(0.64,0.29,"Read",fontsize=13,weight="bold",color=INK)
fig.text(0.64,0.08,"Load and intro hold 96%.\nBowl hint to bowl opened loses 11%.\nRank up screen to press loses 10%.\nPark catch to Tier 3 loses 53%:\nthe largest single drop.\nPhone reaches park catch 19%,\ncomputer 47%.\n71% have left by 5 minutes.",fontsize=11,color=INK2,linespacing=1.5)
fig.savefig(OUT+"3_funnels.png"); plt.close(fig)

# 4 HOME + JOURNEYS
fig=page("Home recs and Journeys","Home read only from Nov 13, when Home impressions started (Derek rule)")
tiles(fig,[("Home play rate Nov 15","1.25%","58 plays / 4,623 seen",GOOD),("Home play rate Nov 14","1.07%","88 / 8,192",GOOD),
 ("Home play rate Nov 13","0.37%","41 / 10,962",None),("Home bounce under 3 min","44%","20% under 60 s, 23% 1 to 3 min",BAD),("Not interested","83 per M","impressions",None)])
hd=["Nov 13","Nov 14","Nov 15"]
ax=fig.add_axes([0.05,0.43,0.27,0.30]); bars(ax,hd,[10962,8192,4623],title="Home impressions (users)")
ax=fig.add_axes([0.37,0.43,0.27,0.30]); bars(ax,hd,[41,88,58],color=AQUA,fmt="{}",title="Home plays (users)")
ax=fig.add_axes([0.70,0.43,0.27,0.30])
srcs=["Sponsored ads","Continue play","Home","Friends","Other","Search"]; sv=[803,105,58,55,39,4]
ax.barh(srcs[::-1],sv[::-1],color=BLUE,height=0.55)
for i,x in enumerate(sv[::-1]): ax.text(x+8,i,f"{x}",va="center",fontsize=10,color=INK)
ax.set_title("Plays by source, Nov 15",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="y",visible=False)
ax=fig.add_axes([0.14,0.07,0.42,0.27])
jl=["Ranked up","Left at first bowl","Left before bowl","Left at 3rd cannon","Left at 2nd menu","Left elsewhere","Still playing"]; jv=[205,102,46,33,26,9,6]
cols=[GOOD]+[ORANGE]*5+[MUTE]
ax.barh(jl[::-1],jv[::-1],color=cols[::-1],height=0.55)
for i,x in enumerate(jv[::-1]): ax.text(x+3,i,f"{x}",va="center",fontsize=10,color=INK)
ax.set_title("Journey FirstTenMinutes, 427 finished sessions (to Nov 15)",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="y",visible=False)
fig.text(0.62,0.29,"Read",fontsize=13,weight="bold",color=INK)
fig.text(0.62,0.075,"Home play rate went up 3x in two days (0.37% to 1.25%),\nwell over the 0.5% bar for the held-hands icon.\nImpressions fell as Roblox tests us; plays per view rose.\nJourneys: 48% of sessions rank up in 10 minutes.\nFirst bowl is the biggest leave point (102),\nbefore Nov 17 bowl and rank up fixes went live.\nStoreVisit, Trade and EventAsk read with\nthe Thursday store read.",fontsize=11,color=INK2,linespacing=1.5)
fig.savefig(OUT+"4_home_journeys.png"); plt.close(fig)

# 5 ADS
fig=page("Ads","Ads Manager 23:45 UTC Nov 17 (view only). Plays column lags about a day, so CPP since Derek's restart is not readable yet")
tiles(fig,[("Best CPP","0.027 USD","Nov 11 Female Plays 18+, 2,157 plays",GOOD),("CTR since restart","3.1%","both 18+ campaigns",GOOD),
 ("Weakest","0.345","Nov 14 Female Plays CPP, now paused",BAD),("Spend since 16:40","15.47 USD","plus 3.38 ad credit",None)])
camps=["Nov 11 Female Plays 18+","CCC 18+ Plays Nov 10","Nov 11 Female Engagement","CCC Launch Test Nov 8","CCC Nov 9","CCC 18+ Engagement Nov 10","Nov 14 All Plays","Nov 14 Female Plays"]
cpp=[0.027,0.059,0.068,0.091,0.096,0.127,0.290,0.345]
cc=[GOOD if v<0.15 else (BAD if v>0.25 else ORANGE) for v in cpp]
ax=fig.add_axes([0.20,0.38,0.32,0.36]); ax.barh(camps[::-1],cpp[::-1],color=cc[::-1],height=0.55)
for i,x in enumerate(cpp[::-1]): ax.text(x+0.005,i,f"{x:.3f}",va="center",fontsize=10,color=INK)
ax.axvline(0.15,color=MUTE,lw=1,ls="--"); ax.axvline(0.25,color=MUTE,lw=1,ls="--")
ax.set_title("Lifetime cost per play (keep under 0.15, cut over 0.25)",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="y",visible=False)
ctr=[3.0,1.7,2.4,1.6,1.6,1.6,2.2,2.5]
ax=fig.add_axes([0.66,0.38,0.31,0.36]); ax.barh(camps[::-1],ctr[::-1],color=BLUE,height=0.55)
for i,x in enumerate(ctr[::-1]): ax.text(x+0.03,i,f"{x}%",va="center",fontsize=10,color=INK)
ax.set_yticklabels([]); ax.set_title("Lifetime CTR",loc="left",fontsize=13,weight="bold",color=INK,pad=10); ax.grid(axis="y",visible=False)
ax=fig.add_axes([0.05,0.06,0.88,0.24]); ax.axis("off")
rows=[["Campaign","Status","Spend added","Impressions added","Clicks added","CTR on new"],
 ["Nov 11 Female Plays 18+","Learning","8.37 USD","37,140","1,143","3.1%"],
 ["Nov 16 Female 18+","Active","7.10 USD","34,182","1,063","3.1%"],
 ["Nov 14 Female Plays","Paused","3.38 credit","20,579","379","1.8%"]]
tb=ax.table(cellText=rows[1:],colLabels=rows[0],loc="upper left",cellLoc="left",colLoc="left")
tb.auto_set_font_size(False); tb.set_fontsize(11); tb.scale(1,2.0)
for (r,c),cell in tb.get_celld().items():
    cell.set_edgecolor("#e4e3de"); cell.set_facecolor("#fcfcfb" if r else "#f2f1ed")
    if r==0: cell.set_text_props(weight="bold")
ax.set_title("Since Derek's restart (16:40 to 23:45 UTC)",loc="left",fontsize=13,weight="bold",color=INK)
fig.savefig(OUT+"5_ads.png"); plt.close(fig)

# 6 STORE ART + GOOD/BAD/RECS
fig=page("Store page, what is good, what is bad, what to do","Thumbnails, Detail Page and the calls from tonight's read")
ax=fig.add_axes([0.04,0.60,0.92,0.30]); ax.axis("off")
art=[("Icon","Bacon holding Excalipurr (J1) is live. Home play rate 1.25% clears the 0.5% bar, so K1 to K3 stay on hold to the Nov 20 read."),
 ("Detail Page","Gallery now shows the preview video plus 5 images, all approved. The 2 old images are gone, so the 5 new gameplay pictures are up."),
 ("Name and text","[UPDATE6] Catch a Cat Cafe with the Harvest NEXT and Better on every device lines. Christmas Event page is public with a new picture in moderation."),
 ("Thumbnail data","Roblox does not split Home results by thumbnail for us; the Nov 20 Home read is the first fair look at the new set.")]
for i,(k,v) in enumerate(art):
    ax.text(0,1-i*0.25,k,fontsize=13,weight="bold",color=INK,transform=ax.transAxes,va="top")
    ax.text(0.16,1-i*0.25,v,fontsize=11.5,color=INK2,transform=ax.transAxes,va="top",wrap=True)
cols=[("Doing good",GOOD,["Ads: Nov 11 Female 18+ at 0.027 a play, CTR 3.1% on both 18+","Home play rate up 3x since Nov 13 (0.37% to 1.25%)","82% likes, 424 favourites","v9 onboarding: 96% load, 73% tame, 45% rank up","Store rework: 8 buys in the last 24 h","Computer players: 47% reach park catch"]),
 ("Doing bad",BAD,["D1 2.7% for Nov 14-15 (6.5% on Nov 12)","Payers 18 a day Nov 11-12, 3 a day since","Park catch to Tier 3 loses 53%","Phone: only 19% reach park catch","71% leave inside 5 min; Home bounce 44% under 3 min","Store: 7% of openers press buy, 8 of 25 finish"]),
 ("What to do",BLUE,["1. After park catch, dim plus arrow to Rank Up","2. Phone: check catch controls at the park on touch","3. Keep the two 18+ ads; keep Nov 14 Female paused","4. Read tomorrowCard and palDay A/B on Nov 19-20 for D1","5. Thursday storeRework read: buy press per opener","6. Re-read all once the Roblox delay clears"])]
for j,(h,c,items) in enumerate(cols):
    ax=fig.add_axes([0.04+j*0.31,0.06,0.295,0.50]); ax.axis("off")
    ax.add_patch(plt.Rectangle((0,0),1,1,transform=ax.transAxes,color="#f2f1ed"))
    ax.add_patch(plt.Rectangle((0,0.97),1,0.03,transform=ax.transAxes,color=c))
    ax.text(0.05,0.90,h,fontsize=15,weight="bold",color=INK,transform=ax.transAxes)
    for i,it in enumerate(items):
        ax.text(0.05,0.78-i*0.13,it,fontsize=10.5,color=INK,transform=ax.transAxes,wrap=True)
fig.savefig(OUT+"6_store_good_bad_todo.png"); plt.close(fig)
print("ok")
