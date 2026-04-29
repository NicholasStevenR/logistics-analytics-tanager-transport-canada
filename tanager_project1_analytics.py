"""
tanager_project1_analytics.py
Logistics Analytics Portfolio -- Cargo Insurance & Claims Analysis
Employer: Tanager Transport Canada
Author: Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
SEED=1424; BASE_CR=2.9; Y1_Q=[0.64, 0.59, 0.45, 0.52]; Y2_Q=[0.61, 0.56, 0.5, 0.57]
LGREY="#F5F5F5"; NAVY="#1B3A5C"; TEAL="#00897B"; RED="#C62828"; SLATE="#546E7A"
rng=np.random.default_rng(SEED); months=np.arange(1,25)
cr=BASE_CR+rng.normal(0,0.35,24); cr=np.clip(cr,BASE_CR-1.3,BASE_CR+1.3)
quarters=["Q1","Q2","Q3","Q4"]
y1=np.array(Y1_Q)+rng.normal(0,0.02,4); y2=np.array(Y2_Q)+rng.normal(0,0.02,4)
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4),facecolor=LGREY)
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months,cr,color=RED,lw=2.2,marker="o",ms=4)
ax1.fill_between(months,cr,alpha=0.18,color=RED)
ax1.axhline(BASE_CR,color=SLATE,lw=1.2,ls="--",label=f"Baseline {BASE_CR}%")
ax1.set_xlabel("Month"); ax1.set_ylabel("Claims Rate (%)"); ax1.legend(fontsize=8)
ax1.set_xticks(months); ax1.tick_params(axis="x",labelsize=7)
ax1.set_title("Monthly Claims Rate -- 24 Months",color=NAVY,fontsize=10,fontweight="bold")
x=np.arange(4); w=0.35
ax2.bar(x-w/2,y1,w,color=NAVY,alpha=0.8,label="Year 1")
ax2.bar(x+w/2,y2,w,color=TEAL,alpha=0.8,label="Year 2")
ax2.set_xticks(x); ax2.set_xticklabels(quarters); ax2.set_ylabel("Claims Rate (%)"); ax2.legend(fontsize=8)
ax2.set_title("Quarterly Claims: Year 1 vs Year 2",color=NAVY,fontsize=10,fontweight="bold")
fig.suptitle("Cargo Insurance & Claims Analysis",color=NAVY,fontsize=12,fontweight="bold")
plt.tight_layout()
fig.savefig("tanager_project1_chart.png",dpi=150,bbox_inches="tight",facecolor=LGREY); plt.close(fig)
print(f"Peak claims: {np.max(cr):.2f}% | Trough: {np.min(cr):.2f}%")
print("Chart saved: tanager_project1_chart.png")
