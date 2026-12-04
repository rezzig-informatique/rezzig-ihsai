import numpy as np,pandas as pd,sys,scipy.stats as st
sys.path.insert(0,'.')
from jx import js
def ok(n,c,extra=""):print("PASS" if c else "FAIL",n,extra)
rng=np.random.default_rng(3);x=rng.exponential(2,80);y=2*x+rng.normal(0,2,80);g=np.repeat([0,1],40);d=pd.DataFrame({"x":x,"y":y,"g":g})
r=js("specs.boot.run({y:0,st:'mean',z:'',B:'4000',seed:'7'});return LAST",d)
t=st.t.interval(.95,79,loc=x.mean(),scale=st.sem(x));ok("boot mean pct CI near t CI",abs(r["pct"][0]-t[0])<.12 and abs(r["pct"][1]-t[1])<.12,(r["pct"],t))
ok("boot se ~ analytic",abs(r["se"]-st.sem(x))<.02,(r["se"],st.sem(x)))
sc=st.bootstrap((x,),np.mean,n_resamples=9999,method='BCa',random_state=1);ok("boot BCa near scipy BCa",abs(r["bca"][0]-sc.confidence_interval.low)<.12 and abs(r["bca"][1]-sc.confidence_interval.high)<.12,(r["bca"],sc.confidence_interval))
r2=js("specs.boot.run({y:0,st:'mean',z:'',B:'4000',seed:'7'});return LAST",d);ok("boot reproducible",r["pct"]==r2["pct"])
r=js("specs.boot.run({y:0,st:'corr',z:1,B:'2000',seed:'1'});return LAST",d);sc=st.bootstrap((x,y),lambda a,b:np.corrcoef(a,b)[0,1],paired=True,n_resamples=4999,method='percentile',random_state=2);ok("boot corr CI",abs(r["pct"][0]-sc.confidence_interval.low)<.03 and abs(r["pct"][1]-sc.confidence_interval.high)<.03,(r["pct"],sc.confidence_interval))
r=js("specs.perm.run({y:1,g:2,B:'20000',seed:'5'});return LAST",d);p=st.permutation_test((y[g==0],y[g==1]),lambda a,b:a.mean()-b.mean(),n_resamples=20000,random_state=1).pvalue;ok("perm p near scipy",abs(r["p"]-p)<.02,(r["p"],p))
ok("perm obs",abs(r["obs"]-(y[g==0].mean()-y[g==1].mean()))<1e-9)
