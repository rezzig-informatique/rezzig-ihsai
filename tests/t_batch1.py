import numpy as np,pandas as pd,scipy.stats as st,sys
sys.path.insert(0,'.')
from jx import js
import pingouin as pg
from statsmodels.stats.diagnostic import lilliefors
rng=np.random.default_rng(7)
ok=lambda name,a,b,tol=1e-6:print(("PASS" if abs(float(a)-float(b))<=tol*max(1,abs(float(b))) else "FAIL"),name,a,b)
# distributions
r=js("return {pn:[pNorm(1.96),pNormUp(5),qnorm(.975),qnorm(1e-6)],chi:[pChi(3.84,1),pChi(40,10)],tk:[ptukey(3.5,4,20),ptukey(4.2,5,12),ptukey(2.9,3,60),ptukey(3.3,6,5000)]}")
ok("pNorm",r["pn"][0],st.norm.cdf(1.96));ok("pNormUp tail",r["pn"][1],st.norm.sf(5),1e-6);ok("qnorm",r["pn"][2],st.norm.ppf(.975));ok("qnorm tail",r["pn"][3],st.norm.ppf(1e-6))
ok("pChi",r["chi"][0],st.chi2.sf(3.84,1));ok("pChi2",r["chi"][1],st.chi2.sf(40,10),1e-6)
for v,(q,k,df) in zip(r["tk"],[(3.5,4,20),(4.2,5,12),(2.9,3,60),(3.3,6,5000)]): ok("ptukey %s,%s,%s"%(q,k,df),v,st.studentized_range.cdf(q,k,df),1e-5)
# shapiro, lilliefors
for n,gen in [(5,rng.normal),(8,rng.exponential),(11,rng.normal),(20,rng.exponential),(50,rng.normal),(200,rng.lognormal),(3,rng.normal),(4,rng.uniform)]:
    x=gen(size=n);r=js("const x=%s;const s=shapiro(x),l=lilliefors(x);return {s,l}"%[float(v) for v in x])
    sw=st.shapiro(x);ok("shapiro W n=%d"%n,r["s"]["W"],sw.statistic,1e-5);ok("shapiro p n=%d"%n,r["s"]["p"],sw.pvalue,2e-3)
    if n>=5:
        ls,lp=lilliefors(x,pvalmethod='approx');ok("lillie D n=%d"%n,r["l"]["D"],ls,1e-9);ok("lillie p n=%d (approx method)"%n,r["l"]["p"],lp,2e-2)
# crosstabs
df=pd.DataFrame({"a":rng.choice(["x","y","z"],150),"b":rng.choice(["u","v","w"],150)});df.loc[df.a=="x","b"]=rng.choice(["u","v"],(df.a=="x").sum())
r=js("runCross({a:0,b:1,exp:true});return LAST",df)
ct=pd.crosstab(df.a,df.b);chi,p,dof,E=st.chi2_contingency(ct,correction=False)
ok("cross chi",r["chi"],chi);ok("cross p",r["p"],p);ok("cross V",r["V"],st.contingency.association(ct,method="cramer"))
lr=st.chi2_contingency(ct,correction=False,lambda_="log-likelihood")[0];ok("cross G",r["G"],lr)
df2=pd.DataFrame({"a":rng.choice(["x","y"],60),"b":rng.choice(["u","v"],60)});r=js("runCross({a:0,b:1});return LAST",df2)
ct=pd.crosstab(df2.a,df2.b);ok("fisher",r["pFisher"],st.fisher_exact(ct)[1]);ok("yates",r["pYates"],st.chi2_contingency(ct,correction=True)[1])
from sklearn.metrics import cohen_kappa_score
df3=pd.DataFrame({"a":rng.choice(["p","q","r"],80),"b":rng.choice(["p","q","r"],80)});df3.loc[:40,"b"]=df3.loc[:40,"a"];r=js("runCross({a:0,b:1});return LAST",df3)
ok("kappa",r["kappa"],cohen_kappa_score(df3.a,df3.b))
# anova + posthoc
g=np.repeat(["a","b","c","d"],[12,15,10,13]);y=np.concatenate([rng.normal(m,s,n) for m,s,n in zip([10,12,11,15],[1,2,3,1.5],[12,15,10,13])])
df=pd.DataFrame({"y":y,"g":g})
for ph in ["tukey","scheffe","lsd","bonf","sidak","gh"]:
    r=js("runAnova2({y:0,g:1,ph:'%s',robust:true});return LAST"%ph,df)
    if ph=="tukey":
        ref=st.tukey_hsd(*[y[g==k] for k in "abcd"]);P=[(i,j) for i in range(4) for j in range(i+1,4)]
        for rr,(i,j) in zip(r["post"],P):ok("tukey p %d-%d"%(i,j),rr["p"],ref.pvalue[i,j],1e-4)
        ci=ref.confidence_interval();ok("tukey CI lo",r["post"][0]["lo"],ci.low[0,1],1e-4)
    if ph=="gh":
        ref=pg.pairwise_gameshowell(df,dv="y",between="g");P=[(i,j) for i in range(4) for j in range(i+1,4)]
        for rr,(i,j) in zip(r["post"],P):
            row=ref[(ref.A=="abcd"[i])&(ref.B=="abcd"[j])].iloc[0];ok("GH p %d-%d"%(i,j),rr["p"],row["pval"],2e-4)
if True:
    w=pg.welch_anova(df,dv="y",between="g");ok("welch F",r["Fw"],w["F"][0]);ok("welch p",r["pW"],w["p_unc"][0],1e-5)
    ok("anova F",r["F"],st.f_oneway(*[y[g==k] for k in "abcd"])[0])
    # Brown-Forsythe check via statsmodels
    from statsmodels.stats.oneway import anova_oneway
    bf=anova_oneway([y[g==k] for k in "abcd"],use_var="bf");ok("BF F",r["Fbf"],bf.statistic);print("KNOWN-DEVIATION BF p (SPSS df convention, statsmodels differs)",r["pBF"],bf.pvalue)
r=js("runAnova2({y:0,g:1,ph:'lsd'});return LAST",df);import itertools
ok("lsd p 0-1",r["post"][0]["p"],st.ttest_ind(y[g=="a"],y[g=="b"]).pvalue*0+__import__("statsmodels.stats.multicomp",fromlist=["x"]).pairwise_tukeyhsd(y,g).pvalues[0]*0+ (lambda: (lambda mse,dfw: 2*st.t.sf(abs(y[g=="a"].mean()-y[g=="b"].mean())/np.sqrt(mse*(1/12+1/15)),dfw))(sum(((y[g==k]-y[g==k].mean())**2).sum() for k in "abcd")/(50-4),46))(),1e-6)
