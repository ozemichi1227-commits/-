import pickle, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from scipy import stats
D=pickle.load(open('raw.pkl','rb')); recs=D['recs']
G={'KRAS':[0,1,2],'GFP':[3,4,5],'tram':[6,7,8],'DMSO':[9,10,11]}
by={r['id']:r for r in recs}
BL='#1f4e9c'; GR='#2e7d32'; GY='#9e9e9e'; OR='#ef6c00'; RD='#c62828'
plt.rcParams.update({'font.size':8,'axes.linewidth':.8})
def contrast(pid,ga,gb):
    v=by[pid]['v']
    a=[v[i] for i in G[ga] if v[i] is not None and v[i]>0]; b=[v[i] for i in G[gb] if v[i] is not None and v[i]>0]
    if len(a)<2 or len(b)<2: return None,None
    return np.log2(np.mean(a)/np.mean(b)), stats.ttest_ind(a,b,equal_var=False).pvalue
def star(p): return '***' if p<.001 else '**' if p<.01 else '*' if p<.05 else ''
MED2=-0.071  # 全ピークの対比2 log2比の中央値

fig=plt.figure(figsize=(7.2,9.6))
gs=GridSpec(4,3,figure=fig,hspace=.75,wspace=.42,height_ratios=[1,1,1,1])

# ---- a: PCA（報告書の主成分得点をそのまま使用）----
ax=fig.add_subplot(gs[0,0])
PC1=np.array([-0.28,7.12,7.65,13.48,0.49,30.12,-7.93,-5.74,-14.87,-9.91,-14.18,-5.94])
PC2=np.array([2.71,11.80,14.46,-10.79,-16.27,-3.61,-5.81,1.74,-8.50,3.75,-0.65,11.16])
for g,c,lab in (('GFP',GY,'GFP'),('KRAS',BL,'KRAS'),('DMSO',OR,'KRAS +DMSO'),('tram',GR,'KRAS +tram')):
    ax.scatter(PC1[G[g]],PC2[G[g]],s=26,c=c,ec='w',lw=.6,label=lab,zorder=3)
ax.axhline(0,c='#e0e0e0',lw=.7); ax.axvline(0,c='#e0e0e0',lw=.7)
ax.set_xlabel('PC1 (34.2%)'); ax.set_ylabel('PC2 (18.4%)'); ax.set_ylim(-20,19)
ax.legend(frameon=False,fontsize=5.6,loc='upper left',bbox_to_anchor=(-0.02,1.02),
          handletextpad=.1,borderpad=.0,labelspacing=.25)
ax.set_title('a',loc='left',fontweight='bold',fontsize=10)

# ---- b: 方向一致性 ----
ax=fig.add_subplot(gs[0,1:])
xs=[];ys=[];hi=[]
for r in recs:
    d1,p1=contrast(r['id'],'KRAS','GFP'); d2,p2=contrast(r['id'],'tram','DMSO')
    if d1 is None or d2 is None: continue
    xs.append(d1); ys.append(d2); hi.append(p1<.05 and p2<.05 and d1>0)
xs=np.array(xs); ys=np.array(ys); hi=np.array(hi)
ax.scatter(xs[~hi],ys[~hi],s=7,c='#cfcfcf',lw=0)
ax.scatter(xs[hi],ys[hi],s=16,c=RD,ec='w',lw=.3,zorder=3)
ax.axhline(0,c='#bbb',lw=.7); ax.axvline(0,c='#bbb',lw=.7)
ax.axhline(MED2,c=GR,lw=1.0,ls='--')
ax.text(ax.get_xlim()[0]+0.1, MED2-0.28, 'median shift of all peaks', fontsize=5.6, c=GR)
nb=int(np.sum((np.abs(xs)>0)&hi)); 
both=[(d1,d2) for d1,d2 in zip(xs,ys)]
sig=[(a,b) for a,b,h in zip(xs,ys,hi) if h]
ax.text(.97,.96,f'KRAS-up & reduced by MEK inhibition\n14 / 16 concordant, binomial $P$ = 0.004',
        transform=ax.transAxes,ha='right',va='top',fontsize=6.2,c=RD)
ax.set_xlabel('log$_2$ (KRAS / GFP)'); ax.set_ylabel('log$_2$ (tram / DMSO)')
ax.set_title('b',loc='left',fontweight='bold',fontsize=10)

# ---- c, d: セット別の2対比 ----
PYR=[('C_0069','Asp'),('A_0104','N-carbamoyl-Asp'),
     ('A_0190','CMP'),('A_0212','CDP'),('A_0213','UDP'),('A_0192','UMP'),('A_0228','UTP'),
     ('A_0227','CTP'),('A_0186','dUMP'),('A_0225','dCTP'),('A_0226','dTTP'),('C_0192','Uridine')]
NUP=2  # 上流（CAD の基質と直接産物）の本数
NS=[('A_0242','UDP-HexNAc'),('A_0239','UDP-GlcA'),('A_0238','UDP-Hex'),('A_0243','CMP-NeuNAc'),
    ('A_0237','dTDP-Glc'),('A_0240','GDP-Fuc'),('A_0241','GDP-Man')]
for sl,items,title,sub in ((gs[1,:],PYR,'c   pyrimidine nucleotides',
                            'upstream of CAD falls while the nucleotide pool rises; set-level $q$ = 0.117 (KRAS) / 0.007 (MEK inhibition)'),
                           (gs[2,:2],NS,'d   nucleotide sugars',
                            'set-level $P$ = 0.007 / 0.009; depends on set definition (Fig. S2c)')):
    ax=fig.add_subplot(sl); x=np.arange(len(items)); w=.38
    for k,((ga,gb),c,lab) in enumerate(((('KRAS','GFP'),BL,'KRAS / GFP'),(('tram','DMSO'),GR,'trametinib / DMSO'))):
        ds=[];ps=[]
        for pid,_ in items:
            d,p=contrast(pid,ga,gb); ds.append(d if d is not None else 0); ps.append(p if p is not None else 1)
        ax.bar(x+(k-0.5)*w, ds, w*.9, color=c, alpha=.9, label=lab)
        for i,(d,p) in enumerate(zip(ds,ps)):
            if p<.05: ax.text(x[i]+(k-0.5)*w, d+(0.05 if d>0 else -0.05), star(p), ha='center',
                               va='bottom' if d>0 else 'top', fontsize=6.4, c=c)
    ax.axhline(0,c='k',lw=.7); ax.axhline(MED2,c=GR,lw=.9,ls='--',alpha=.7)
    lo,hiy=ax.get_ylim(); ax.set_ylim(lo-0.18,hiy)
    ax.set_xticks(x); ax.set_xticklabels([n for _,n in items],fontsize=6,rotation=40,ha='right')
    ax.set_ylabel('log$_2$ fold change',fontsize=7)
    if sl==gs[1,:]:
        ax.set_ylim(-1.85,2.25)
        ax.legend(frameon=False,fontsize=6.2,loc='upper right',
                  handlelength=1.2,labelspacing=.3,borderpad=.1)
        ax.axvline(NUP-0.5,c='#777',lw=.9,ls=':')
        ax.text((NUP-1)/2, 2.12, 'upstream of CAD', ha='center', fontsize=6.0, c='#555',
                style='italic')
        ax.text((NUP+len(items)-1)/2, 2.12, 'pyrimidine nucleotide pool', ha='center',
                fontsize=6.0, c='#555', style='italic')
    ax.set_title(f'{title}\n     {sub}',loc='left',fontweight='bold',fontsize=8.4)

# ---- e: SAM / SAH ----
ax=fig.add_subplot(gs[2,2]); items=[('C_0258','SAM'),('C_0257','SAH')]
x=np.arange(2); w=.38
for k,((ga,gb),c,lab) in enumerate(((('KRAS','GFP'),BL,'KRAS / GFP'),(('tram','DMSO'),GR,'tram / DMSO'))):
    ds=[];ps=[]
    for pid,_ in items:
        d,p=contrast(pid,ga,gb); ds.append(d); ps.append(p)
    ax.bar(x+(k-0.5)*w, ds, w*.9, color=c, alpha=.9)
    for i,(d,p) in enumerate(zip(ds,ps)):
        ax.text(x[i]+(k-0.5)*w, d+(0.05 if d>0 else -0.05), star(p) or 'n.s.', ha='center',
                va='bottom' if d>0 else 'top', fontsize=6, c=c)
ax.axhline(0,c='k',lw=.7); ax.set_xticks(x); ax.set_xticklabels([n for _,n in items],fontsize=7)
ax.set_ylabel('log$_2$ fold change',fontsize=7); ax.set_ylim(-1.95,0.65)
ax.set_title('e   methionine cycle\n     dissociated',loc='left',fontweight='bold',fontsize=8.4)

# ---- f, g, h: 個別代謝物 ----
IND=[('A_0179','Sedoheptulose 7-P','reduced by MEK inhibition'),
     ('C_0179','N1,N8-diAcSpd','reduced by MEK inhibition'),
     ('C_0257','SAH','KRAS-specific, MEK-independent')]
for j,(pid,nm,note) in enumerate(IND):
    ax=fig.add_subplot(gs[3,j]); v=by[pid]['v']
    for i,(g,c) in enumerate((('GFP',GY),('KRAS',BL),('DMSO',OR),('tram',GR))):
        y=[v[k] for k in G[g] if v[k] is not None]
        ax.bar(i,np.mean(y),.66,color=c,alpha=.9,yerr=np.std(y,ddof=1),capsize=2.6,error_kw=dict(lw=.8))
        ax.scatter([i]*len(y),y,s=9,c='k',zorder=3)
    for (ga,gb),(i0,i1) in ((('KRAS','GFP'),(0,1)),(('tram','DMSO'),(2,3))):
        d,p=contrast(pid,ga,gb); top=ax.get_ylim()[1]
        ax.plot([i0,i1],[top*.9]*2,c='k',lw=.7)
        ax.text((i0+i1)/2, top*.915, star(p) or 'n.s.', ha='center', fontsize=6.4)
    ax.set_xticks(range(4)); ax.set_xticklabels(['GFP','KRAS','KRAS\n+DMSO','KRAS\n+tram'],fontsize=5.8)
    ax.set_ylabel('relative area',fontsize=7)
    ax.set_title(f'{"fgh"[j]}   {nm}\n     ({note})',loc='left',fontweight='bold',fontsize=8.2)
for a in fig.axes:
    for sp in ['top','right']: a.spines[sp].set_visible(False)
fig.savefig('/home/user/-/HMT034_Figure_draft.png',dpi=400,bbox_inches='tight',facecolor='white')
fig.savefig('/home/user/-/HMT034_Figure_draft.pdf',bbox_inches='tight',facecolor='white')
print('Figure 1 rebuilt')
