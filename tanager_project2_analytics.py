"""
tanager_project2_analytics.py
Logistics Analytics Portfolio -- Incoterms & Modal Split Analysis
Employer: Tanager Transport Canada
Author: Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
SEED=1425; INCOTERMS=['CIF', 'FOB', 'DAP', 'FCA', 'CPT', 'EXW']; SHARES=[29, 26, 22, 14, 6, 3]; FCA_START=12.0; FCA_END=23.3
LGREY="#F5F5F5"; NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; SLATE="#546E7A"
rng=np.random.default_rng(SEED)
quarters=["Q1 Y1","Q2 Y1","Q3 Y1","Q4 Y1","Q1 Y2","Q2 Y2","Q3 Y2","Q4 Y2"]
fca_q=np.linspace(FCA_START,FCA_END,8)+rng.normal(0,0.4,8); fca_q=np.clip(fca_q,FCA_START-1,FCA_END+1)
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4),facecolor=LGREY)
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
cp=[NAVY,TEAL,AMBER,RED,SLATE,"#4CAF50"][:len(INCOTERMS)]
ax1.pie(SHARES,labels=INCOTERMS,autopct="%1.0f%%",colors=cp,startangle=140,pctdistance=0.82,textprops={"fontsize":8})
ax1.set_title("Incoterms Distribution",color=NAVY,fontsize=10,fontweight="bold")
ax2.plot(range(8),fca_q,color=TEAL,lw=2.2,marker="D",ms=5)
ax2.fill_between(range(8),fca_q,alpha=0.18,color=TEAL)
ax2.set_xticks(range(8)); ax2.set_xticklabels(quarters,rotation=30,ha="right",fontsize=7.5)
ax2.set_ylabel("FCA Share (%)"); ax2.set_title("FCA Modal Share Trend",color=NAVY,fontsize=10,fontweight="bold")
fig.suptitle("Incoterms & Modal Split Analysis",color=NAVY,fontsize=12,fontweight="bold")
plt.tight_layout()
fig.savefig("tanager_project2_chart.png",dpi=150,bbox_inches="tight",facecolor=LGREY); plt.close(fig)
print(f"Dominant: {INCOTERMS[0]} {SHARES[0]}% | FCA {fca_q[0]:.1f}%->{fca_q[-1]:.1f}%")
print("Chart saved: tanager_project2_chart.png")
