import numpy as np,pandas as pd,sys,warnings
warnings.filterwarnings("ignore")
sys.path.insert(0,'.')
from jx import js
from statsmodels.multivariate.manova import MANOVA
rng=np.random.default_rng(31)
def ok(name,a,b,tol=1e-6):print(("PASS" if abs(float(a)-float(b))<=tol*max(1,abs(float(b))) else "FAIL"),name,a,b)
M=pd.DataFrame({"a":rng.normal(0,1,90),"b":rng.normal(0,1,90),"c":rng.normal(0,1,90),"g":rng.choice(["u","v","w"],90),"h":rng.choice(["p","q"],90),"k":rng.normal(0,1,90)})
M["a"]+=(M.g=="u")*.8+.5*M.k;M["b"]-=(M.g=="w")*.7+.4*M.k
r=js("runMANOVA({y:[0,1,2],fac:[3],cov:[5]});return LAST",M)
mv=MANOVA.from_formula("a+b+c~C(g,Sum)+k",M).mv_test()
for i,nmx in enumerate(["Wilks' lambda","Pillai's trace","Hotelling-Lawley trace","Roy's greatest root"]):
    ok("manova cov g "+nmx,r["tests"][0]["tests"][i][1],mv.results["C(g, Sum)"]["stat"].loc[nmx,"Value"],1e-6)
    ok("manova cov k p "+nmx,r["tests"][1]["tests"][i][5],mv.results["k"]["stat"].loc[nmx,"Pr > F"],1e-5)
# ARIMA
from statsmodels.tsa.arima.model import ARIMA
import statsmodels.formula.api as smf
def simarma(n,phi,theta,mu,seed):
    rg=np.random.default_rng(seed);e=rg.normal(0,1,n+50);y=np.zeros(n+50)
    for t in range(2,n+50):y[t]=sum(f*y[t-1-i] for i,f in enumerate(phi))+e[t]+sum(th*e[t-1-i] for i,th in enumerate(theta))
    return y[50:]+mu
for (p,d,q,seed) in [(1,0,1,1),(2,0,1,2),(1,1,1,3),(0,0,2,4)]:
    y=simarma(200,[.6,-.25][:p] if p else [],[.4,.3][:q] if q else [],3.0,seed)
    if d:y=np.cumsum(y)
    df=pd.DataFrame({"y":y})
    r=js("runARIMA({y:0,p:'%d',d:'%d',q:'%d',h:'3'});return LAST"%(p,d,q),df)
    m=ARIMA(y,order=(p,d,q),trend="c" if d==0 else "n").fit()
    sm_par=[m.params[i] for i,nme in enumerate(m.param_names) if nme.startswith("ar.")]+[m.params[i] for i,nme in enumerate(m.param_names) if nme.startswith("ma.")]+([m.params[m.param_names.index("const")]] if d==0 else [])
    tag="ARIMA(%d,%d,%d)"%(p,d,q)
    for i,(a_,b_) in enumerate(zip(r["params"],sm_par)):ok(tag+" param%d"%i,a_,b_,5e-3)
    ok(tag+" llf",r["ll"],m.llf,1e-4);ok(tag+" sigma2",r["sigma2"],m.params[-1],5e-3)
    fc=m.get_forecast(3).predicted_mean;ok(tag+" fc1",r["forecast"][0],fc[0],5e-3);ok(tag+" fc3",r["forecast"][2],fc[2],5e-3)
# random slope mixed
G=40;ng=np.repeat(np.arange(G),10);xx=rng.normal(0,1,len(ng));b0=rng.normal(0,1,G)[ng];b1=rng.normal(0,.6,G)[ng];yy=2+.7*xx+b0+b1*xx+rng.normal(0,.8,len(ng))
dm=pd.DataFrame({"y":yy,"x":xx,"s":ng});r=js("runMixed({y:0,s:2,cov:[1],fac:[],rs:1});return LAST",dm)
m=smf.mixedlm("y~x",dm,groups=dm["s"],re_formula="~x").fit(reml=True)
ok("slope b0",r["beta"][0],m.params["Intercept"],2e-3);ok("slope bx",r["beta"][1],m.params["x"],2e-3);ok("slope varE",r["varE"],m.scale,1e-2)
ok("slope var int",r["G"][0][0],m.cov_re.iloc[0,0],2e-2);ok("slope var slope",r["G"][1][1],m.cov_re.iloc[1,1],2e-2);ok("slope cov",r["G"][0][1],m.cov_re.iloc[0,1],3e-2)
