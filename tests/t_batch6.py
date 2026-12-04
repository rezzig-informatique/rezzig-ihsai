import numpy as np,pandas as pd,sys,warnings
warnings.filterwarnings("ignore")
sys.path.insert(0,'.')
from jx import js
import statsmodels.api as sm,statsmodels.formula.api as smf
from statsmodels.tsa.stattools import acf,pacf
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.ar_model import AutoReg
rng=np.random.default_rng(8)
def ok(name,a,b,tol=1e-6):print(("PASS" if abs(float(a)-float(b))<=tol*max(1,abs(float(b))) else "FAIL"),name,a,b)
# mixed
G=30;ng=np.repeat(np.arange(G),8);u=rng.normal(0,1.2,G)[ng];x=rng.normal(0,1,len(ng));z=rng.choice(["a","b"],len(ng));y=1+.8*x+.5*(z=="a")+u+rng.normal(0,.9,len(ng))
df=pd.DataFrame({"y":y,"x":x,"z":z,"s":ng})
r=js("runMixed({y:0,s:3,cov:[1],fac:[2]});return LAST",df)
dz=pd.DataFrame({"y":y,"x":x,"za":(z=="a").astype(float),"s":ng})  # last level (b) is reference -> a indicator... designFrom uses levels[0]='a' as indicator
m=smf.mixedlm("y~x+za",dz,groups=dz["s"]).fit(reml=True)
ok("mixed b0",r["beta"][0],m.params["Intercept"],1e-4);ok("mixed bx",r["beta"][1],m.params["x"],1e-4);ok("mixed bza",r["beta"][2],m.params["za"],1e-4)
ok("mixed se x",r["se"][1],m.bse["x"],1e-4);ok("mixed varU",r["varU"],float(m.cov_re.iloc[0,0]),1e-3);ok("mixed varE",r["varE"],m.scale,1e-4)
# ts
s=np.zeros(150);e=rng.normal(0,1,150)
for i in range(2,150):s[i]=.6*s[i-1]-.3*s[i-2]+e[i]+.1
t=pd.DataFrame({"s":s});r=js("runTS({y:0,d:'0',lags:'10',ar:'2',h:'3'});return LAST",t)
a1=acf(s,nlags=10,fft=False);ok("acf3",r["acf"][3],a1[3],1e-9);ok("acf10",r["acf"][10],a1[10],1e-9)
p1=pacf(s,nlags=10,method="ywm");ok("pacf2",r["pacf"][2],p1[2],1e-8);ok("pacf7",r["pacf"][7],p1[7],1e-8)
lb=acorr_ljungbox(s,lags=[5,10]);ok("ljung5",r["lb"][4]["Q"],lb.lb_stat.iloc[0],1e-8);ok("ljung10 p",r["lb"][9]["p"],lb.lb_pvalue.iloc[1],1e-7)
ar=AutoReg(s,lags=2,trend="c").fit();ok("ar c",r["ar"]["b"][0],ar.params[0],1e-6);ok("ar phi1",r["ar"]["b"][1],ar.params[1],1e-6);ok("ar phi2",r["ar"]["b"][2],ar.params[2],1e-6)
fc=ar.predict(start=150,end=152);ok("ar forecast1",r["forecast"][0],fc[0],1e-6);ok("ar forecast3",r["forecast"][2],fc[2],1e-6)
d=pd.DataFrame({"a":[1,2,3,4,5.],"b":[2,4,5,4,5.],"g":["x","y","x","y","x"]})
l=js("return runSyntaxText('COMPUTE c = a*2 + b.\\nSORT CASES BY a (D).\\nSELECT IF (c > 5).\\nDESCRIPTIVES VARIABLES=a b c.\\nFOO BAR.')",d);print(l)
print("PASS" if l[0].startswith("✓") and l[1].startswith("✓") and l[2].startswith("✓") and l[3].startswith("✓") and l[4].startswith("✗") else "FAIL","syntax run+error stop")
r=js("runSyntaxText('COMPUTE c = a*2 + b. SORT CASES BY a (D).');return rows.map(r=>r[0]+':'+r[3])",d);print("PASS" if r==["5.0:15","4.0:12","3.0:11","2.0:8","1.0:4"] else "FAIL",r)
