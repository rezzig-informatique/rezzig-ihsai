import numpy as np,pandas as pd,sys
sys.path.insert(0,'.')
from jx import js
from sklearn.metrics import cohen_kappa_score
from statsmodels.stats.power import TTestIndPower,TTestPower
from statsmodels.sandbox.stats.runs import runstest_1samp
def ok(n,a,b,t):print("PASS" if abs(a-b)<=t*max(1,abs(b)) else "FAIL",n,a,b)
rng=np.random.default_rng(7);a=rng.choice(list("xyz"),80);b=np.where(rng.random(80)<.6,a,rng.choice(list("xyz"),80));d=pd.DataFrame({"a":a,"b":b})
r=js("specs.kappa.run({y:0,z:1});return LAST",d);ok("kappa",r["kappa"],cohen_kappa_score(a,b),1e-9)
from statsmodels.stats.inter_rater import cohens_kappa,fleiss_kappa
T=pd.crosstab(a,b).values;n=T.sum();P=T/n;rr=P.sum(1);cc=P.sum(0);pe=(rr*cc).sum();se0=np.sqrt(pe+pe**2-(rr*cc*(rr+cc)).sum())/((1-pe)*np.sqrt(n));ok("kappa se0",r["se0"],se0,1e-9)
x=rng.normal(0,1,60);d2=pd.DataFrame({"x":x});r=js("specs.runs.run({y:0,c:'median'});return LAST",d2)
z,p=runstest_1samp(x,cutoff='median',correction=False);ok("runs p",r["p"],p,1e-6)
for dd in (.3,.5,.8):
    r=js("specs.power.run({ty:'ind',d:'%s',al:'0.05',pw:'0.8'});return LAST"%dd,d2);n=TTestIndPower().solve_power(dd,power=.8,alpha=.05);ok("power ind %s"%dd,r["n"],int(np.ceil(n)),0)
    r=js("specs.power.run({ty:'paired',d:'%s',al:'0.05',pw:'0.8'});return LAST"%dd,d2);n=TTestPower().solve_power(dd,power=.8,alpha=.05);ok("power paired %s"%dd,r["n"],int(np.ceil(n)),0)
import pingouin as pg
sub=rng.normal(0,2,30);dI=pd.DataFrame({"r%d"%j:sub+rng.normal(j*.3,1,30) for j in range(4)})
r=js("specs.icc.run({v:[0,1,2,3]});return LAST",dI)
L=dI.melt(ignore_index=False).reset_index();t=pg.intraclass_corr(L,targets="index",raters="variable",ratings="value")
for idx,ty in enumerate(["ICC1","ICC2","ICC3","ICC1k","ICC2k","ICC3k"]):
    ok("icc "+ty,r[ty],t.ICC[idx],1e-5);lo,hi=t.CI95[idx];ok("icc ci lo "+ty,r["ci"][ty][0],lo,1e-2);ok("icc ci hi "+ty,r["ci"][ty][1],hi,1e-2)
