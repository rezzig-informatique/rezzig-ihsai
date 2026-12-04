import numpy as np,pandas as pd,sys,statsmodels.api as sm
sys.path.insert(0,'.')
from jx import js
def ok(n,a,b,t):print("PASS" if abs(a-b)<=t*max(1,abs(b)) else "FAIL",n,a,b)
rng=np.random.default_rng(5);n=300
x1=rng.normal(0,1,n);x2=rng.normal(0,1,n);ex=rng.uniform(1,5,n);g=rng.choice(["a","b","c"],n)
mu=np.exp(.3+.5*x1-.4*x2+np.where(g=="b",.3,0))*ex
yp=rng.poisson(mu);yn=rng.negative_binomial(2.0,2.0/(2.0+mu));yg=rng.gamma(3.0,mu/3.0)
d=pd.DataFrame({"yp":yp.astype(float),"yn":yn.astype(float),"yg":yg,"x1":x1,"x2":x2,"ex":ex,"g":g})
G=pd.get_dummies(d.g).iloc[:,:2].astype(float)  # a,b ; reference c (last)
X=sm.add_constant(np.column_stack([x1,x2,G.values]))
def cmp(tag,r,m,ll=True):
    # js order: const, x1,x2, g=a, g=b (reference last)
    for i,(a_,b_) in enumerate(zip(r["b"],m.params)):ok(tag+" b%d"%i,a_,b_,1e-6)
    for i,(a_,b_) in enumerate(zip(r["se"],m.bse)):ok(tag+" se%d"%i,a_,b_,2e-5)
    ok(tag+" deviance",r["dev"],m.deviance,1e-7)
    ok(tag+" pearson",r["pearson"],m.pearson_chi2,1e-6)
r=js("specs.glmx.run({y:0,fam:'poisson',cov:[3,4],fac:[6],off:5});return LAST",d)
m=sm.GLM(yp,X,family=sm.families.Poisson(),offset=np.log(ex)).fit();cmp("poisson",r,m);ok("poisson llf",r["ll"],m.llf,1e-8);ok("poisson aic",r["aic"],m.aic,1e-8)
r=js("specs.glmx.run({y:2,fam:'gamma',cov:[3,4],fac:[6],off:''});return LAST",d)
m=sm.GLM(yg,X,family=sm.families.Gamma(sm.families.links.Log())).fit(scale='X2');cmp("gamma",r,m)
r=js("specs.glmx.run({y:1,fam:'nb',cov:[3,4],fac:[6],off:'',alpha:'0.5'});return LAST",d)
m=sm.GLM(yn,X,family=sm.families.NegativeBinomial(alpha=.5)).fit();cmp("nb fixed alpha",r,m)
r=js("specs.glmx.run({y:1,fam:'nb',cov:[3,4],fac:[6],off:''});return LAST",d)
m=sm.NegativeBinomial(yn,X).fit(disp=0,maxiter=200);ok("nb alpha ML",r["alpha"],m.params[-1],2e-3);ok("nb ML llf",r["ll"],m.llf,1e-5)
for i in range(5):ok("nb ML b%d"%i,r["b"][i],m.params[i],2e-3)
