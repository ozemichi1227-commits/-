import numpy as np
from scipy import stats
rng=np.random.default_rng(23)
s1=0.289; s_set=0.579; B=20000
def anova2(n,d_main,d_int,s,alpha):
    """2x2 各セル n。主効果 d_main（log2）、交互作用 d_int。両方の検出力を返す"""
    mu=np.array([0.0, d_main, 0.0, d_main+d_int])   # GFP+D, KRAS+D, GFP+T, KRAS+T
    y=rng.normal(mu[None,:,None], s, (B,4,n))
    m=y.mean(2); v=y.var(2,ddof=1).mean(1); df=4*(n-1); se=np.sqrt(v/n)
    main=((m[:,1]+m[:,3])-(m[:,0]+m[:,2]))/2.0
    inter=(m[:,3]-m[:,2])-(m[:,1]-m[:,0])
    t_main=main/se; t_int=inter/(2*se)
    crit=stats.t.ppf(1-alpha/2,df)
    return float(np.mean(abs(t_main)>crit)), float(np.mean(abs(t_int)>crit))
print("2×2 要因デザイン（各セル n、α=0.01）の検出力\n")
print(f"{'n/セル':>6s} {'計':>4s} | {'主効果2倍':>9s} {'主効果1.5倍':>11s} | {'交互作用2倍':>11s} {'交互作用3倍':>11s} | {'set主効果':>10s} {'set交互':>9s}")
for n in (4,5,6,8,10,12):
    a,_=anova2(n,1.0,0.0,s1,0.01); b,_=anova2(n,np.log2(1.5),0,s1,0.01)
    _,c=anova2(n,1.0,1.0,s1,0.01); _,d=anova2(n,1.0,np.log2(3),s1,0.01)
    e,_=anova2(n,1.20,0,s_set,0.01); _,f=anova2(n,1.20,1.20,s_set,0.01)
    print(f"{n:6d} {4*n:4d} | {a:9.2f} {b:11.2f} | {c:11.2f} {d:11.2f} | {e:10.2f} {f:9.2f}")
print("\n検出可能な最小効果（検出力0.8, α=0.01）")
for n in (6,8,10):
    for lab,s in (('単一代謝物',s1),('糖ヌクレオチドset',s_set)):
        lo,hi=0.01,4.0
        for _ in range(40):
            mid=(lo+hi)/2
            if anova2(n,mid,0,s,0.01)[0]<0.8: lo=mid
            else: hi=mid
        mm=hi
        lo,hi=0.01,6.0
        for _ in range(40):
            mid=(lo+hi)/2
            if anova2(n,1.0,mid,s,0.01)[1]<0.8: lo=mid
            else: hi=mid
        unit='倍' if s==s1 else ' z'
        f=lambda x: f"{2**x:.2f}倍" if s==s1 else f"Δz={x:.2f}"
        print(f"  n={n:2d}/セル（計{4*n:2d}）{lab:10s}  主効果 {f(mm):>9s}   交互作用 {f(hi):>9s}")
