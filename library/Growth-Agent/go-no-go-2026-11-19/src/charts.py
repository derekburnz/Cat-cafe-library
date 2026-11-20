import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import numpy as np, os
for f in ["/usr/share/fonts/opentype/inter/Inter-Regular.otf","/usr/share/fonts/opentype/inter/Inter-SemiBold.otf","/usr/share/fonts/opentype/inter/Inter-Bold.otf"]:
    if os.path.exists(f): fm.fontManager.addfont(f)
plt.rcParams.update({"font.family":"Inter","font.size":15,"axes.edgecolor":"#d9d8d3","axes.labelcolor":"#52514e",
  "xtick.color":"#52514e","ytick.color":"#52514e","axes.spines.top":False,"axes.spines.right":False,
  "axes.grid":True,"grid.color":"#ecebe7","grid.linewidth":0.8,"axes.axisbelow":True,"figure.facecolor":"#fcfcfb","axes.facecolor":"#fcfcfb"})
BLUE,ORANGE,AQUA="#2a78d6","#eb6834","#1baf7a"
INK,INK2,MUTE,GREY="#0b0b0b","#52514e","#8a8983","#c9c8c2"
GOOD,BAD="#008300","#c62828"
OUT="/mnt/project-files/Growth-Agent/go-no-go-2026-11-19/"
SRC="Creator Hub and Ads Manager, read Nov 19 2026. Days are UTC. Typical = median simulation game on Roblox (Creator Hub benchmark)."

def page(title, sub, src=SRC, size=(14,8.6)):
    fig=plt.figure(figsize=size,dpi=120)
    fig.text(0.04,0.945,title,fontsize=27,weight="bold",color=INK)
    fig.text(0.04,0.895,sub,fontsize=15.5,color=INK2)
    fig.text(0.04,0.02,src,fontsize=11.5,color=MUTE)
    return fig

days=["Nov 9","10","11","12","13","14","15","16","17","18"]
x=np.arange(len(days))

# 1 scorecard
fig=page("Every key number is below a typical Roblox game","Our last four days (Nov 15 to 18) as a share of the typical simulation game. The line at 100% is typical.")
rows=[("Come back next day","2.7%","7.9%",2.7/7.87),
      ("Come back a week later","0.2%","0.7%",0.2/0.71),
      ("Minutes played per player","9.8","12.2",9.8/12.2),
      ("Click play when Roblox shows it","0.4%","2.1%",0.43/2.13),
      ("Players who buy something","0.33%","0.37%",0.33/0.37),
      ("Robux per buyer","24","61",23.5/61.2)]
ax=fig.add_axes([0.33,0.12,0.50,0.70])
y=np.arange(len(rows))[::-1]
vals=[100*r[3] for r in rows]
cols=[BAD if v<50 else ORANGE for v in vals]
ax.barh(y,vals,color=cols,height=0.58)
ax.axvline(100,color=INK,lw=1.6)
ax.text(102,len(rows)-0.42,"typical game",ha="left",fontsize=13,color=INK)
for yy,(lab,ours,typ,_),v in zip(y,rows,vals):
    if v>70: ax.text(v-2,yy,f"{v:.0f}%",va="center",ha="right",fontsize=16,weight="bold",color="white")
    else: ax.text(v+2,yy,f"{v:.0f}%",va="center",fontsize=16,weight="bold",color=INK)
    ax.text(-3,yy+0.08,lab,ha="right",va="center",fontsize=16,color=INK)
    ax.text(-3,yy-0.27,f"us {ours}, typical {typ}",ha="right",va="center",fontsize=12.5,color=MUTE)
ax.set_xlim(0,125); ax.set_ylim(-0.6,len(rows)-0.1); ax.set_yticks([]); ax.set_xticks([0,25,50,75,100],["0","25%","50%","75%","100%"])
ax.grid(axis="y",visible=False)
fig.text(0.04,0.055,"Week later: about 2 of our first 1,000 or so players. Minutes per player was 7.7 on Nov 18, the newest day. Click play is the 7 day figure.",fontsize=11.5,color=MUTE)
fig.savefig(OUT+"1_scorecard.png"); plt.close(fig)

# 2 trend
ads=[130,165,730,950,1032,1128,910,793,1642,2002]
new=[143,187,839,1070,1169,1314,1129,941,1840,2163]
oth=[a-b for a,b in zip(new,ads)]
pt=[12.9,14.8,19.3,18.4,21.1,11.7,12.4,12.6,9.15,7.71]
d1=[0,1.4,3.7,5.1,6.5,4.7,2.7,2.7,2.8,2.7]
fig=page("More ad players came in, and they stayed less","Ten days since launch. Playtime halved on Nov 14 and next day return fell to 2.7% and stuck there.",size=(14,10.4))
fig.texts[0].set_position((0.04,0.955)); fig.texts[1].set_position((0.04,0.915))
ax=fig.add_axes([0.08,0.63,0.88,0.23])
ax.bar(x,ads,color=BLUE,width=0.62,label="From paid ads"); ax.bar(x,oth,bottom=ads,color=GREY,width=0.62,label="Everything else")
for i,v in enumerate(new): ax.text(i,v+40,f"{v:,}",ha="center",fontsize=12.5,color=INK)
ax.set_xticks(x,days); ax.set_ylim(0,2600); ax.grid(axis="x",visible=False); ax.legend(frameon=False,fontsize=13,loc="upper left",ncol=2)
ax.set_title("New players per day",loc="left",fontsize=16,weight="bold",color=INK,pad=8)
ax=fig.add_axes([0.08,0.35,0.88,0.20])
ax.plot(x,pt,color=AQUA,lw=3,marker="o",ms=7)
for i,v in enumerate(pt): ax.text(i,v+1.6,f"{v:.0f}" if v>=10 else f"{v:.1f}",ha="center",fontsize=12.5,color=INK)
ax.axhline(12.2,color=INK2,lw=1.3,ls="--"); ax.text(9.45,12.9,"typical 12.2",ha="right",fontsize=12.5,color=INK2)
ax.axvline(4.5,color=BAD,lw=1.2,ls=":")
ax.set_xticks(x,days); ax.set_ylim(0,27); ax.grid(axis="x",visible=False)
ax.set_title("Minutes played per player",loc="left",fontsize=16,weight="bold",color=INK,pad=8)
ax=fig.add_axes([0.08,0.08,0.88,0.20])
ax.plot(x[1:],d1[1:],color=ORANGE,lw=3,marker="o",ms=7)
for i,v in list(enumerate(d1))[1:]:
    if i==4: ax.text(i-0.12,v+0.1,f"{v}%",ha="right",va="bottom",fontsize=12.5,color=INK)
    else: ax.text(i,v+0.75,f"{v}%",ha="center",fontsize=12.5,color=INK)
ax.axhline(7.87,color=INK2,lw=1.3,ls="--"); ax.text(1.0,8.35,"typical 7.9%",ha="left",fontsize=12.5,color=INK2)
ax.axvline(4.5,color=BAD,lw=1.2,ls=":")
ax.text(4.6,0.5,"Nov 14: a cheaper all ages ad campaign starts\nand about 150 game changes merge the same day",fontsize=12,color=BAD,va="bottom")
ax.set_xticks(x,days); ax.set_xlim(-0.5,9.5); ax.set_ylim(0,10.5); ax.grid(axis="x",visible=False)
ax.set_title("Players who came back the next day",loc="left",fontsize=16,weight="bold",color=INK,pad=8)
fig.axes[1].set_xlim(-0.5,9.5); fig.axes[0].set_xlim(-0.5,9.5)
fig.savefig(OUT+"2_trend.png"); plt.close(fig)

# 3 home
fig=page("Roblox tried the game on Home, then stopped showing it","Times Roblox showed the game on its Home page each day. Home is where games grow without paying.")
hd=["Nov 14","Nov 15","Nov 16","Nov 17","Nov 18"]; hv=[10962,8189,4619,3405,637]; cv=[0.4,1.1,1.3,1.2,0.6]
ax=fig.add_axes([0.08,0.14,0.56,0.66])
b=ax.bar(hd,hv,color=BLUE,width=0.6)
for r,v,c in zip(b,hv,cv):
    ax.text(r.get_x()+r.get_width()/2,v+180,f"{v:,}",ha="center",fontsize=16,weight="bold",color=INK)
    ax.text(r.get_x()+r.get_width()/2,-1250,f"{c}% played",ha="center",fontsize=12.5,color=INK2)
ax.set_ylim(0,12500); ax.grid(axis="x",visible=False); ax.tick_params(axis="x",pad=4)
ax.set_title("Home impressions per day",loc="left",fontsize=16,weight="bold",color=INK,pad=10)
fig.text(0.69,0.76,"Why it matters",fontsize=17,weight="bold",color=INK)
fig.text(0.69,0.72,"Of the people Roblox showed\nthe game to, about 1 in 100\npressed play. A typical game\ngets 2 in 100.\n\nRoblox gives Home space to\ngames people click, stay in\nand return to. We are low on\nall three, so it dropped us\nby 94% in five days.\n\nWithout Home, every player\nhas to be bought with ads.",fontsize=14.5,color=INK2,linespacing=1.45,va="top")
fig.savefig(OUT+"3_home.png"); plt.close(fig)

# 4 money
fig=page("Ads cost about 50 times what players earn","Money numbers are private. Left: all ad spend against all earnings. Right: how long each ad campaign's players stayed.")
ax=fig.add_axes([0.07,0.20,0.30,0.58])
ax.bar([0],[268.59],color=ORANGE,width=0.55,label="Cash"); ax.bar([0],[155.30],bottom=[268.59],color="#f3b08f",width=0.55,label="Ad credit")
ax.bar([1],[8.79],color=AQUA,width=0.55)
ax.text(0,430,"$424",ha="center",fontsize=20,weight="bold",color=INK)
ax.text(0,134,"$269 cash",ha="center",fontsize=13,color="white"); ax.text(0,345,"$155 credit",ha="center",fontsize=13,color=INK)
ax.text(1,18,"$9",ha="center",fontsize=20,weight="bold",color=INK)
ax.set_xticks([0,1],["Spent on ads","Earned\n(2,313 Robux)"]); ax.set_ylim(0,500); ax.set_xlim(-0.55,1.55); ax.grid(axis="x",visible=False)
ax.set_yticks([0,100,200,300,400],["$0","$100","$200","$300","$400"])
ax.set_title("Since launch",loc="left",fontsize=16,weight="bold",color=INK,pad=10)
ax=fig.add_axes([0.60,0.20,0.36,0.58])
camp=[("Nov 11 Engagement\n6.3 cents a player",16.4),("Nov 11 Plays 18+\n3.1 cents a player",9.0),("Nov 14 Plays, all ages\n2.4 cents a player",6.2),("Nov 16 Plays 18+\n4.4 cents a player",6.0)]
y=np.arange(len(camp))[::-1]
ax.barh(y,[c[1] for c in camp],color=[AQUA,BLUE,BLUE,BLUE],height=0.55)
for yy,(l,v) in zip(y,camp): ax.text(v-0.3,yy,f"{v} min",va="center",ha="right",fontsize=15,weight="bold",color="white")
ax.axvline(12.2,color=INK2,lw=1.3,ls="--"); ax.text(12.5,3.42,"typical 12.2",fontsize=12.5,color=INK2)
ax.set_yticks(y,[c[0] for c in camp],fontsize=13); ax.set_xlim(0,21); ax.set_ylim(-0.5,3.7); ax.grid(axis="y",visible=False)
ax.set_title("Minutes played per ad player",loc="left",fontsize=16,weight="bold",color=INK,pad=10)
fig.text(0.04,0.055,"Each ad player costs about 4.5 cents and each new player earns about 0.08 cents. Robux at Roblox's payout rate of $0.0038. Roblox only pays out from 30,000 Robux.",fontsize=11.5,color=MUTE)
fig.savefig(OUT+"4_money_private.png"); plt.close(fig)

# 5 hundred players
fig=page("What happens to 100 new players","Half are gone in two minutes, three come back the next day, and almost none a week later.")
lab=["Join","1 minute","2 minutes","5 minutes\n(goal 35)","10 minutes","30 minutes","Next day\n(typical 8)","A week later\n(typical 0.7)"]
val=[100,71,53,25,12,2.7,2.7,0.2]
ax=fig.add_axes([0.07,0.18,0.89,0.62])
b=ax.bar(lab,val,color=[BLUE]*6+[ORANGE]*2,width=0.62)
for r,v in zip(b,val): ax.text(r.get_x()+r.get_width()/2,v+1.5,("under 1" if v<1 else f"{v:.0f}"),ha="center",fontsize=18,weight="bold",color=INK)
ax.set_ylim(0,112); ax.set_ylabel("players out of 100"); ax.grid(axis="x",visible=False)
fig.text(0.04,0.055,"Still playing: playtime funnel, 1,758 joins, day to Nov 19 6 AM ET. Next day and week later: Creator Hub retention, Nov 15 to 18.",fontsize=11.5,color=MUTE)
fig.savefig(OUT+"5_hundred_players.png"); plt.close(fig)
print("ok")
