import numpy as np,pandas as pd,scipy.stats as st,sys,warnings
warnings.filterwarnings("ignore")
sys.path.insert(0,'.')
from jx import js
import statsmodels.api as sm,statsmodels.formula.api as smf,pingouin as pg
from statsmodels.stats.anova import anova_lm
from sklearn.metrics import roc_auc_score
from scipy.cluster.hierarchy import linkage,fcluster
rng=np.random.default_rng(5)
def ok(name,a,b,tol=1e-6):print(("PASS" if abs(float(a)-float(b))<=tol*max(1,abs(float(b))) else "FAIL"),name,a,b)
n=120
x1=rng.normal(0,1,n);x2=rng.normal(0,1,n);g=rng.choice(["a","b","c"],n)
yl=(rng.random(n)<1/(1+np.exp(-(.5+1.2*x1-.8*x2+(g=="a")*.9)))).astype(int)
yc=2+1.5*x1-.7*x2+(g=="a")*1+rng.normal(0,1,n)
df=pd.DataFrame({"x1":x1,"x2":x2,"g":g,"yl":yl,"yc":yc})
# regression
r=js("runReg2({y:4,x:[0,1]});return LAST",df);m=smf.ols("yc~x1+x2",df).fit()
ok("reg b1",r["b"][1],m.params["x1"]);ok("reg se2",r["se"][2],m.bse["x2"]);ok("reg R2",r["r2"],m.rsquared);ok("reg F",r["F"],m.fvalue);ok("reg p0",r["p"][0],m.pvalues["Intercept"])
from statsmodels.stats.stattools import durbin_watson;ok("reg DW",r["dw"],durbin_watson(m.resid))
from statsmodels.stats.outliers_influence import variance_inflation_factor as vif
X=sm.add_constant(df[["x1","x2"]]);ok("reg VIF",r["vif"][0],vif(X.values,1))
# logistic
r=js("runLogit({y:3,cov:[0,1],fac:[2]});return LAST",df)
mm=smf.logit("yl~x1+x2+C(g,Treatment('c'))",df).fit(disp=0)
ok("logit b x1",r["coef"][1]["B"],mm.params["x1"],1e-5);ok("logit se x2",r["coef"][2]["se"],mm.bse["x2"],1e-5)
ok("logit ll",r["ll"],mm.llf,1e-8);ok("logit chi",r["chi"],mm.llr,1e-6);ok("logit p g[a]",r["coef"][3]["p"],mm.pvalues.iloc[1],1e-4)
ok("logit nagelkerke",r["nag"],1-(1-(1-np.exp(2*(mm.llnull-mm.llf)/n)))*0-0 if False else (1-np.exp(2*(mm.llnull-mm.llf)/n))/(1-np.exp(2*mm.llnull/n)),1e-6)
ok("logit OR",r["coef"][1]["or"],np.exp(mm.params["x1"]),1e-5)
# GLM type III
r=js("runGLM({y:4,fac:[2],cov:[0]});return LAST",df)
mo=smf.ols("yc~C(g,Sum)+x1",df).fit();an=anova_lm(mo,typ=3)
ok("glm F g",r["terms"][0]["F"],an.loc["C(g, Sum)","F"],1e-6);ok("glm F cov",r["terms"][1]["F"],an.loc["x1","F"],1e-6);ok("glm SSE",r["sse"],mo.ssr,1e-8)
df["h"]=rng.choice(["u","v"],n)
r=js("runGLM({y:4,fac:[2,5]});return LAST",df);mo=smf.ols("yc~C(g,Sum)*C(h,Sum)",df).fit();an=anova_lm(mo,typ=3)
ok("glm2 F g",r["terms"][0]["F"],an.loc["C(g, Sum)","F"]);ok("glm2 F inter",r["terms"][2]["F"],an.loc["C(g, Sum):C(h, Sum)","F"]);ok("glm2 p h",r["terms"][1]["p"],an.loc["C(h, Sum)","PR(>F)"])
# repeated measures
b=rng.normal(0,1,40)[:,None];Mx=b+np.array([0,.5,1.1,1.2])+rng.normal(0,1,(40,4))*np.array([1,1.4,.8,2.0])
rm=pd.DataFrame(Mx,columns=list("abcd"));r=js("runRM({v:[0,1,2,3]});return LAST",rm)
long=rm.reset_index().melt("index");a=pg.rm_anova(data=long,dv="value",within="variable",subject="index",correction=True,detailed=True)
ok("rm F",r["F"],a["F"][0]);ok("rm p",r["p"],a[[c for c in a.columns if c.startswith("p-unc") or c=="p_unc" or c=="p-val"][0]][0]);print(list(a.columns));ok("rm pGG",r["pGG"],a[[c for c in a.columns if "GG" in c and "p" in c.lower()][0]][0],1e-5);ok("rm eps GG",r["gg"],a["eps"][0],1e-6)
sp=pg.sphericity(data=long,dv="value",within="variable",subject="index");ok("mauchly W",r["mauchly"]["W"],sp.W,1e-5);ok("mauchly p",r["mauchly"]["p"],sp.pval,1e-4)
# factor
F=pd.DataFrame(rng.normal(0,1,(200,2))@rng.normal(0,1,(2,6))+rng.normal(0,.8,(200,6)),columns=list("pqrstu"))
r=js("runFactor({v:[0,1,2,3,4,5],method:'pca',nf:'2',rot:'varimax'});return LAST",F)
from factor_analyzer.factor_analyzer import calculate_kmo,calculate_bartlett_sphericity,FactorAnalyzer
ok("kmo",r["kmo"],calculate_kmo(F)[1],1e-6);ok("bartlett chi",r["bartlett"]["chi"],calculate_bartlett_sphericity(F)[0],1e-6)
Rm=np.corrcoef(F.T.values);w,v=np.linalg.eigh(Rm);w=w[::-1]
ok("eig1",r["eig"][0],w[0]);ok("eig2",r["eig"][1],w[1])
ok("pca comm",sum(r["comm"]),w[:2].sum())
fa=FactorAnalyzer(2,rotation="varimax",method="principal");fa.fit(F)
a1=np.abs(np.array(r["rotated"])).round(4);a2=np.abs(fa.loadings_).round(4)
print("PASS" if np.allclose(np.sort(a1,axis=0),np.sort(a2,axis=0),atol=2e-3) or np.allclose(a1,a2,atol=2e-3) or np.allclose(a1,a2[:,::-1],atol=2e-3) else "FAIL","varimax loadings",a1[0],a2[0])
r=js("runFactor({v:[0,1,2,3,4,5],method:'paf',nf:'2',rot:'none'});return LAST",F)
fa=FactorAnalyzer(2,rotation=None,method="principal",is_corr_matrix=False);
# PAF communalities vs iterative principal axis via pingouin? use own numpy reference
comm=1-1/np.diag(np.linalg.inv(Rm))
for _ in range(500):
    Rr=Rm.copy();np.fill_diagonal(Rr,comm);ww,vv=np.linalg.eigh(Rr);ww=ww[::-1];vv=vv[:,::-1];L=vv[:,:2]*np.sqrt(ww[:2]);nc=(L**2).sum(1)
    if abs(nc-comm).max()<1e-8:comm=nc;break
    comm=nc
ok("paf comm",sum(r["comm"]),comm.sum(),1e-5)
# kmeans / hclust
C=pd.DataFrame(np.vstack([rng.normal(0,1,(30,2)),rng.normal(5,1,(30,2)),rng.normal([0,6],1,(30,2))]),columns=["u","w"])
r=js("runKMeans({v:[0,1],k:'3',std:false});return LAST",C);from sklearn.cluster import KMeans
km=KMeans(3,n_init=50,random_state=0).fit(C);ok("kmeans inertia",r["inertia"],km.inertia_,1e-6)
r=js("runHClust({v:[0,1],method:'ward',k:'3',std:false});return LAST",C);lk=linkage(C.values,"ward")
ok("ward last height",r["steps"][-1]["d"],lk[-1,2],1e-8);ok("ward 2nd last",r["steps"][-2]["d"],lk[-2,2],1e-8)
from sklearn.metrics import adjusted_rand_score as ari;ok("ward ARI",ari(r["member"],fcluster(lk,3,"maxclust")),1,1e-9)
for mth in["average","complete","single"]:
    r=js("runHClust({v:[0,1],method:'%s',k:'3',std:false});return LAST"%mth,C);lk=linkage(C.values,mth);ok(mth+" top",r["steps"][-1]["d"],lk[-1,2],1e-8)
# partial corr
r=js("runPartial({v:[0,4],c:[1]});return LAST",df);pc=pg.partial_corr(df,"x1","yc",covar="x2");ok("partial r",r[0]["r"],pc["r"][0],1e-8);ok("partial p",r[0]["p"],pc[[c for c in pc.columns if c.startswith("p")][0]][0],1e-6)
# ROC
r=js("runROC({y:0,s:3,pos:'1'});return LAST",df);ok("auc",r["auc"],roc_auc_score(df.yl,df.x1),1e-10)
