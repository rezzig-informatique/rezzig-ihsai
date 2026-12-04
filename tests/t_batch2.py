import numpy as np,pandas as pd,scipy.stats as st,sys
sys.path.insert(0,'.')
from jx import js
import pingouin as pg
from statsmodels.stats.contingency_tables import mcnemar
rng=np.random.default_rng(11)
def ok(name,a,b,tol=1e-6):print(("PASS" if abs(float(a)-float(b))<=tol*max(1,abs(float(b))) else "FAIL"),name,a,b)
n=30
df=pd.DataFrame({"a":np.round(rng.normal(10,2,n),1),"b":np.round(rng.normal(11,2,n),1),"c":np.round(rng.normal(12,3,n),1)})
df.loc[3,"b"]=df.loc[3,"a"]
r=js("runWilcoxon({y:0,z:1});return LAST",df)
d=(df.b-df.a);d=d[d!=0]
w=st.wilcoxon(d,method="approx",correction=False);ok("wilcoxon p",r["p"],w.pvalue,1e-6)
ok("wilcoxon z",abs(r["z"]),abs(w.zstatistic),1e-6) if hasattr(w,"zstatistic") else None
r=js("runSign({y:0,z:1});return LAST",df);pos=(df.b>df.a).sum();neg=(df.b<df.a).sum();ok("sign p",r["p"],st.binomtest(min(pos,neg),pos+neg,.5).pvalue)
r=js("runFriedman({v:[0,1,2]});return LAST",df);f=st.friedmanchisquare(df.a,df.b,df.c);ok("friedman chi",r["chi"],f.statistic);ok("friedman p",r["p"],f.pvalue)
# ties in friedman
df2=df.round(0);r=js("runFriedman({v:[0,1,2]});return LAST",df2);f=st.friedmanchisquare(df2.a,df2.b,df2.c);ok("friedman ties chi",r["chi"],f.statistic)
x=pd.DataFrame({"s":rng.choice(["m","f"],80,p=[.65,.35])});r=js("runBinom({y:0,p0:'0.5'});return LAST",x);k=(x.s=="f").sum();ok("binom",r["p"],st.binomtest(k,80,.5).pvalue)
r=js("runBinom({y:0,p0:'0.3'});return LAST",x);ok("binom p0=.3",r["p"],st.binomtest(k,80,.3).pvalue)
y=pd.DataFrame({"c":rng.choice(["a","b","c","d"],100,p=[.4,.3,.2,.1])});r=js("runGOF({y:0,exp:''});return LAST",y);o=y.c.value_counts().sort_index().values;ok("gof chi",r["chi"],st.chisquare(o).statistic);ok("gof p",r["p"],st.chisquare(o).pvalue)
r=js("runGOF({y:0,exp:'4;3;2;1'});return LAST",y);ok("gof p exp",r["p"],st.chisquare(o,[40,30,20,10]).pvalue)
m=pd.DataFrame({"a":rng.choice(["y","n"],70),"b":rng.choice(["y","n"],70)});r=js("runMcNemar({y:0,z:1});return LAST",m)
t=pd.crosstab(m.a,m.b).reindex(index=["n","y"],columns=["n","y"]).values
ok("mcnemar exact",r["pExact"],mcnemar(t,exact=True).pvalue);ok("mcnemar chi",r["pChi"],mcnemar(t,exact=False,correction=True).pvalue)
g=pd.DataFrame({"v":np.concatenate([rng.normal(0,1,25),rng.normal(.6,1,30)]),"g":["a"]*25+["b"]*30});r=js("runKS2({y:0,g:1});return LAST",g)
k=st.ks_2samp(g.v[:25],g.v[25:],method="asymp");ok("ks2 D",r["D"],k.statistic);ok("ks2 p (classic Smirnov asymptotic = SPSS)",r["p"],st.kstwobign.sf(np.sqrt(25*30/55)*k.statistic),1e-6)
# alpha
it=pd.DataFrame({f"i{j}":np.round(rng.normal(3,1,60)+z,1) for j,z in enumerate([0]*5)});base=rng.normal(0,1,60)
it=pd.DataFrame({f"i{j}":np.round(3+base*.8+rng.normal(0,1,60),2) for j in range(5)})
r=js("runAlpha({v:[0,1,2,3,4]});return LAST",it);a=pg.cronbach_alpha(it)[0];ok("alpha",r["alpha"],a)
ok("alpha if deleted i2",r["items"][2]["adel"],pg.cronbach_alpha(it.drop(columns="i2"))[0])
ok("item-total r i0",r["items"][0]["rit"],st.pearsonr(it.i0,it.drop(columns="i0").sum(axis=1))[0])
# explore
x=pd.DataFrame({"x":np.round(rng.lognormal(0,.6,60),2)});r=js("runExplore({v:[0],plots:false});return LAST",x)[0]
ok("explore mean",r["mean"],x.x.mean());ok("explore trim5",r["trim5"],st.trim_mean(x.x,.05));ok("explore skew",r["skew"],st.skew(x.x,bias=False));ok("explore kurt",r["kurt"],st.kurtosis(x.x,bias=False))
