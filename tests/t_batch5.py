import numpy as np,pandas as pd,scipy.stats as st,sys,warnings
warnings.filterwarnings("ignore")
sys.path.insert(0,'.')
from jx import js
import statsmodels.api as sm,statsmodels.formula.api as smf
from statsmodels.miscmodels.ordinal_model import OrderedModel
from statsmodels.duration.survfunc import SurvfuncRight,survdiff
from statsmodels.duration.hazard_regression import PHReg
from statsmodels.multivariate.manova import MANOVA
rng=np.random.default_rng(21)
def ok(name,a,b,tol=1e-6):print(("PASS" if abs(float(a)-float(b))<=tol*max(1,abs(float(b))) else "FAIL"),name,a,b)
n=200;x1=rng.normal(0,1,n);x2=rng.normal(0,1,n);g=rng.choice(["a","b","c"],n)
u=np.c_[.8*x1-.5*x2,-.6*x1+.9*x2,np.zeros(n)];pr=np.exp(u);pr/=pr.sum(1,keepdims=True);y3=np.array([rng.choice(["k1","k2","k3"],p=p_) for p_ in pr])
lat=1.1*x1-.7*x2+rng.logistic(0,1,n);yo=np.digitize(lat,[-1,.7])
T=rng.exponential(np.exp(-(.6*x1)),n)*5;Cn=rng.exponential(6,n);tm=np.minimum(T,Cn).round(3);ev=(T<=Cn).astype(int)
df=pd.DataFrame({"x1":x1,"x2":x2,"g":g,"y3":y3,"yo":yo,"tm":tm,"ev":ev})
# MNL: ref = last (k3)
r=js("runMNL({y:3,cov:[0,1],fac:[]});return LAST",df)
yy=df.y3.map({"k3":0,"k1":1,"k2":2});m=sm.MNLogit(yy,sm.add_constant(df[["x1","x2"]])).fit(disp=0)
ok("mnl ll",r["ll"],m.llf,1e-8);ok("mnl B k1 x1",r["coef"][1]["B"],m.params.loc["x1",0],1e-5);ok("mnl se k2 x2",r["coef"][5]["se"],m.bse.loc["x2",1],1e-4);ok("mnl chi",r["chi"],m.llr,1e-5)
# ordinal
r=js("runOrd({y:4,cov:[0,1],fac:[]});return LAST",df)
om=OrderedModel(df.yo,df[["x1","x2"]],distr="logit").fit(method="bfgs",disp=0,maxiter=500)
ok("ord ll",r["ll"],om.llf,1e-7);ok("ord beta1",r["beta"][0],om.params["x1"],1e-4);ok("ord beta2",r["beta"][1],om.params["x2"],1e-4);ok("ord se1",r["seB"][0],om.bse["x1"],1e-3);ok("ord theta1",r["thresholds"][0],om.params["0/1"],1e-4)
# KM
r=js("runKM({t:5,e:6,ev:'1',g:2});return LAST",df)
for gv in ["a","b"]:
    d=df[df.g==gv];sf=SurvfuncRight(d.tm,d.ev);t=r["groups"][gv]["tab"];ok("km S last "+gv,t[-1]["S"],sf.surv_prob[-1],1e-9);ok("km se mid "+gv,t[len(t)//2]["se"],sf.surv_prob_se[len(sf.surv_prob_se)-len(t)+len(t)//2] if False else dict(zip(sf.surv_times,sf.surv_prob_se))[t[len(t)//2]["t"]],1e-8)
    ok("km median "+gv,r["groups"][gv]["median"] if r["groups"][gv]["median"]!="NaN" else 0,sf.quantile(.5),1e-9)
lr=survdiff(df.tm,df.ev,df.g);ok("logrank chi",r["logrank"]["chi"],lr[0],1e-6);ok("logrank p",r["logrank"]["p"],lr[1],1e-6)
# Cox
r=js("runCox({t:5,e:6,ev:'1',cov:[0,1],fac:[]});return LAST",df)
ph=PHReg(df.tm,df[["x1","x2"]],status=df.ev,ties="breslow").fit()
ok("cox b1",r["coef"][0]["B"],ph.params[0],1e-6);ok("cox se2",r["coef"][1]["se"],ph.bse[1],1e-5);ok("cox ll",r["ll"],ph.llf,1e-7)
# LDA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
ya=np.where(df.x1>.5,"p",np.where(df.x2>0,"q","r"));Xd=df[["x1","x2"]].copy();Xd["x3"]=df.x1*.3+rng.normal(0,1,n);Xd["y"]=ya
r=js("runLDA({g:3,v:[0,1,2],pri:'size'});return LAST",Xd[["x1","x2","x3","y"]])
l=LDA(solver="eigen",priors=pd.Series(ya).value_counts(normalize=True).sort_index().values).fit(Xd[["x1","x2","x3"]],ya)
ok("lda acc",r["acc"],(l.predict(Xd[["x1","x2","x3"]])==ya).mean(),1e-9);ok("lda eig share",r["eig"][0]/sum(r["eig"]),l.explained_variance_ratio_[0],1e-6)
mo=MANOVA.from_formula("x1+x2+x3~C(y)",Xd.assign(y=ya)).mv_test()["C(y)"]["stat"];ok("lda wilks",r["wilks"][0]["L"],mo.loc["Wilks' lambda","Value"],1e-6)
# MDS vs PCA
from sklearn.decomposition import PCA
P=PCA(2).fit(df[["x1","x2","tm"]]);r=js("runMDS({v:[0,1,5],dim:'2',std:false,save:false});return LAST",df)
ok("mds eig1",r["eig"][0],P.explained_variance_[0]*(n-1),1e-6);ok("mds eig2",r["eig"][1],P.explained_variance_[1]*(n-1),1e-6)
# MANOVA
M=pd.DataFrame({"a":rng.normal(0,1,90),"b":rng.normal(0,1,90),"c":rng.normal(0,1,90),"g":rng.choice(["u","v","w"],90),"h":rng.choice(["p","q"],90)});M["a"]+=(M.g=="u")*.8;M["b"]-=(M.g=="w")*.7+(M.h=="p")*.4
r=js("runMANOVA({y:[0,1,2],fac:[3]});return LAST",M);mv=MANOVA.from_formula("a+b+c~C(g)",M).mv_test()["C(g)"]["stat"]
for i,nmx in enumerate(["Wilks' lambda","Pillai's trace","Hotelling-Lawley trace","Roy's greatest root"]):
    ok("manova "+nmx+" val",r["tests"][0]["tests"][i][1],mv.loc[nmx,"Value"],1e-6);ok("manova "+nmx+" p",r["tests"][0]["tests"][i][5],mv.loc[nmx,"Pr > F"],1e-5)
r=js("runMANOVA({y:[0,1,2],fac:[3,4]});return LAST",M);mv=MANOVA.from_formula("a+b+c~C(g,Sum)*C(h,Sum)",M).mv_test()
ok("manova2 wilks g",r["tests"][0]["tests"][0][1],mv.results["C(g, Sum)"]["stat"].loc["Wilks' lambda","Value"],1e-6);ok("manova2 pillai inter p",r["tests"][2]["tests"][1][5],mv.results["C(g, Sum):C(h, Sum)"]["stat"].loc["Pillai's trace","Pr > F"],1e-5)
# aggregate / restructure / merge
d=pd.DataFrame({"id":[1,1,2,2,2],"t":["a","b","a","b","c"],"v":[1,2,3,5,8.]})
r=js("specs.aggregate.run({b:[0],v:[2],fn:'mean',rep:true});return rows",d);print("PASS" if r==[["1","1.5"],["2","5.333333333333"]] or (r[0][1]=="1.5" and abs(float(r[1][1])-16/3)<1e-9) else "FAIL","aggregate",r)
r=js("specs.casestovars.run({id:0,ix:1,v:2});return [cols.map(c=>c.name),rows]",d);print("PASS" if [float(v) if v else None for v in r[1][0][1:]]==[1,2,None] and [float(v) for v in r[1][1][1:]]==[3,5,8] else "FAIL","long->wide",r)
w=pd.DataFrame({"id":[1,2],"x":[1,2.],"y":[3,4.]})
r=js("specs.varstocases.run({v:[1,2],idn:'k',vn:'val'});return rows",w);print("PASS" if [(a,b,float(c)) for a,b,c in r]==[("1","x",1),("1","y",3),("2","x",2),("2","y",4)] else "FAIL","wide->long",r)
r=js("SECOND={name:'s',cols:[{name:'id',kind:'num'},{name:'z',kind:'num'}],rows:[['2','20'],['1','10']]};specs.merge.run({mode:'vars',key:0});return rows",w);print("PASS" if [x[-1] for x in r]==["10","20"] else "FAIL","merge vars",r)
r=js("SECOND={name:'s',cols:[{name:'id',kind:'num'},{name:'x',kind:'num'}],rows:[['3','9']]};specs.merge.run({mode:'cases'});return [rows.length,rows[2]]",w);print("PASS" if r[0]==3 and r[1][0]=="3" and r[1][1]=="9" else "FAIL","merge cases",r)
