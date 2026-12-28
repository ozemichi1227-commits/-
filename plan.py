import pickle, numpy as np
from scipy import stats
rng=np.random.default_rng(11)
D=pickle.load(open('raw.pkl','rb')); recs=D['recs']
G={'KRAS':[0,1,2],'GFP':[3,4,5],'tram':[6,7,8],'DMSO':[9,10,11]}
byname={}
for r in recs: byname.setdefault(r['name'].split('\n')[0], r)
# --- セット平均 z の群内 S.D.（＝セット単位エンドポイントの実効ばらつき）---
Z={}; 
for r in recs:
    v=r['v']
    if any(x is None or x<=0 for x in v): continue
    l=np.log2(np.array(v,float)); s=l.std(ddof=1)
    if s>0: Z[r['name'].split('\n')[0]]=(l-l.mean())/s
NS=['UDP-N-acetylgalactosamine','UDP-glucuronic acid','UDP-galactose','CMP-N-acetylneuraminate',
    'dTDP-glucose','GDP-fucose','GDP-mannose','UDP','CDP']
m=np.mean([Z[n] for n in NS if n in Z],axis=0)
sds=[np.std([m[i] for i in G[g]],ddof=1) for g in G]
print("糖ヌクレオチドセット（9種）の検体ごと平均 z")
for g in G: print(f"  {g:5s} " + " ".join(f"{m[i]:+.2f}" for i in G[g]) + f"   S.D. {np.std([m[i] for i in G[g]],ddof=1):.3f}")
s_set=float(np.mean(sds))
print(f"  群内 S.D. の平均 = {s_set:.3f}（z単位）  観測された群間差 Δz = 1.22 / -1.18")

# --- 単一代謝物の群内 S.D. 中央値 ---
sd=[]
for r in recs:
    for g in G:
        v=[r['v'][i] for i in G[g] if r['v'][i] is not None and r['v'][i]>0]
        if len(v)==3: sd.append(np.std(np.log2(v),ddof=1))
s1=float(np.percentile(sd,50)); B=20000
def mc(n,d,s,al):
    a=rng.normal(d,s,(B,n)); b=rng.normal(0,s,(B,n))
    return float(np.mean(stats.ttest_ind(a,b,axis=1,equal_var=False).pvalue<al))
print(f"\n主要エンドポイント（事前登録5項目、α=0.05/5=0.01）での検出力  単一代謝物 S.D.={s1:.3f} log2")
print(f"{'n/群':>5s} | {'糖ヌクレオチドset':>16s} {'SAH 2.58倍':>11s} {'SAM 2.34倍':>11s} {'S7P 1.70倍':>11s} {'2倍':>7s}")
for n in (4,5,6,8,10):
    row=[mc(n,1.20,s_set,0.01), mc(n,np.log2(2.58),s1,0.01), mc(n,np.log2(2.34),s1,0.01),
         mc(n,np.log2(1.70),s1,0.01), mc(n,1.0,s1,0.01)]
    print(f"{n:5d} | " + " ".join(f"{x:>16.2f}" if i==0 else f"{x:>11.2f}" if i<4 else f"{x:>7.2f}" for i,x in enumerate(row)))
print("\n二元配置（主効果・交互作用）での必要 n（α=0.01, 検出力0.8, 等分散仮定）")
for lab,d,s in (('糖ヌクレオチドset Δz=1.2',1.20,s_set),('2倍の効果',1.0,s1),('1.5倍の効果',np.log2(1.5),s1)):
    n=3
    while n<60 and mc(n,d,s,0.01)<0.8: n+=1
    print(f"  {lab:24s} → n = {n}/群（交互作用はこの約2倍が目安）")
