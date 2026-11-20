import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
steps=['bowl hint\nshows','bowl\nopened','gets in\ncannon','walks to\nfirst stray','catch\nbutton','swings\nnet','rank up\ncard','reaches\nPark','starts Park\ncatch','finishes\nPark catch']
d={ # step loss %, onboarding_v9, last 7 days to Nov 19 13:00
 'Phone':[7.46,6.29,7.21,10.08,5.85,6.04,4.32,14.06,11.31,35.76],
 'Tablet':[8.82,7.14,5.71,9.07,3.07,4.27,11.01,14.38,9.50,29.74],
 'Console':[10.96,6.40,7.41,6.12,3.62,2.26,6.40,12.28,5.15,27.17],
 'PC':[4.68,3.00,7.45,5.80,2.54,2.60,4.12,7.48,4.71,12.09]}
col={'Phone':'#d9534f','Tablet':'#f0ad4e','Console':'#5b8def','PC':'#7a7a7a'}
fig,ax=plt.subplots(figsize=(13,6.2),dpi=150)
x=np.arange(len(steps)); w=0.2
for i,(k,v) in enumerate(d.items()):
    ax.bar(x+(i-1.5)*w,v,w,label=k,color=col[k])
ax.set_xticks(x); ax.set_xticklabels(steps,fontsize=10)
ax.set_ylabel('% of players lost at this step')
ax.set_title('Where new players quit, by device (last 7 days)',fontsize=15,loc='left',fontweight='bold',pad=28)
ax.text(0,1.015,'Touch players lose 2 to 3 times more than PC at the steps that need steering and catching',transform=ax.transAxes,fontsize=11,color='#444')
for s in ['top','right']: ax.spines[s].set_visible(False)
ax.axvspan(2.55,5.45,color='#d9534f',alpha=0.07); ax.axvspan(7.55,9.45,color='#d9534f',alpha=0.07)
ax.text(4,38,'walking to and catching\nthe first cat',ha='center',fontsize=10,color='#a33')
ax.text(8.5,38,'first Park catch\n(phones lose 36%,\n40% in the last day)',ha='center',fontsize=10,color='#a33')
ax.text(0.5,38,'waiting steps:\nall devices leak\n(fix #5443 testing)',ha='center',fontsize=10,color='#555')
ax.set_ylim(0,45); ax.legend(frameon=False,loc='upper left',bbox_to_anchor=(0.47,0.62),ncol=2)
fig.text(0.01,0.01,'Creator Hub funnel onboarding_v9, Nov 12 to Nov 19. Bowl opened on phones is already fixed: 6.3% over the week, 2.4% in the last day.',fontsize=9,color='#666')
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig('/mnt/project-files/Growth-Agent/reads-2026-11-19/touch-leaks-2026-11-19.png')
