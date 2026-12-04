import numpy as np,pandas as pd,sys,scipy.stats as st
sys.path.insert(0,'.')
from jx import js
from statsmodels.stats.contingency_tables import cochrans_q,StratifiedTable
def ok(n,a,b,t):print("PASS" if abs(a-b)<=t*max(1,abs(b)) else "FAIL",n,a,b)
rng=np.random.default_rng(11)
B=pd.DataFrame({"a":rng.random(50)<.3,"b":rng.random(50)<.5,"c":rng.random(50)<.6}).astype(int)
r=js("specs.cochran.run({v:[0,1,2]});return LAST",B);q=cochrans_q(B.values,return_object=True);ok("cochran Q",r["Q"],q.statistic,1e-9);ok("cochran p",r["p"],q.pvalue,1e-8)
M=pd.DataFrame({"a":rng.normal(0,1,25),"b":rng.normal(.5,1,25),"c":rng.normal(1,1,25),"d":rng.integers(1,5,25).astype(float)})
r=js("specs.kendallw.run({v:[0,1,2,3]});return LAST",M)
# columns = raters, rows = items: Friedman over items treats columns... W = chi_friedman over (items as blocks?) use ranks per column
from scipy.stats import rankdata
R=np.column_stack([rankdata(M[c]) for c in M]);m,k=R.shape[0],R.shape[1];Ri=R.sum(1);S=((Ri-Ri.mean())**2).sum()
ties=sum((np.unique(M[c],return_counts=True)[1]**3-np.unique(M[c],return_counts=True)[1]).sum() for c in M)
W=12*S/(k*k*(m**3-m)-k*ties);ok("kendall W",r["W"],W,1e-9)
# cross-check by friedman: items as 'treatments' ranks within raters
fr=st.friedmanchisquare(*[M.values[i] for i in range(m)]);ok('kendall W vs friedman chi',r['chi'],fr.statistic,1e-6)
ok("kendall p",r["p"],st.chi2.sf(k*(m-1)*W,m-1),1e-8)
# JT
g=np.repeat([1,2,3,4],[12,15,10,13]);y=rng.normal(g*.4,1,len(g)).round(1);dj=pd.DataFrame({"y":y,"g":g})
r=js("specs.jt.run({y:0,g:1});return LAST",dj)
gs=[y[g==i] for i in [1,2,3,4]];J=sum(((x<yy)+.5*(x==yy)).sum() for i in range(4) for j in range(i+1,4) for x in gs[i] for yy in [gs[j]] ) if False else sum(sum((xv<gs[j]).sum()+.5*(xv==gs[j]).sum() for xv in gs[i]) for i in range(4) for j in range(i+1,4))
ok("JT stat",r["J"],J,1e-12)
# permutation p
perm=[];
for _ in range(4000):
    pg=rng.permutation(g);perm.append(sum(sum((xv<y[pg==j]).sum()+.5*(xv==y[pg==j]).sum() for xv in y[pg==i]) for i in range(1,5) for j in range(i+1,5)))
perm=np.array(perm);pp=(np.abs(perm-perm.mean())>=abs(J-perm.mean())).mean();ok("JT p vs perm",r["p"],pp,0.25)
# MH
rows_=[]
for s_ in range(5):
    n=60;x=rng.integers(0,2,n);yv=(rng.random(n)<(.25+.2*x)).astype(int);rows_+= [(a,b,s_) for a,b in zip(x,yv)]
dm=pd.DataFrame(rows_,columns=["x","y","s"]);r=js("specs.mh.run({x:0,y:1,s:2});return LAST",dm)
tabs=[np.array([[((dm.x==xx)&(dm.y==yy)&(dm.s==s_)).sum() for yy in (0,1)] for xx in (0,1)]) for s_ in range(5)]
sm=StratifiedTable(tabs);ok("MH OR",r["or"],sm.oddsratio_pooled,1e-9);ok("MH se",r["se"],sm.logodds_pooled_se,1e-6)
t0=sm.test_null_odds(correction=False);t1=sm.test_null_odds(correction=True);ok("MH chi",r["chi"],t0.statistic,1e-9);ok("MH chi corr",r["chic"],t1.statistic,1e-9)
b0=sm.test_equal_odds(adjust=False);b1=sm.test_equal_odds(adjust=True);ok("BD",r["bd"],b0.statistic,1e-5);ok("BD Tarone",r["bdT"],b1.statistic,1e-5)
# syntax
d=pd.DataFrame({"y":rng.normal(0,1,60).cumsum(),"a":rng.normal(0,1,60),"b":rng.normal(0,1,60),"c":rng.normal(0,1,60),"g":np.tile([1,2,3],20),"s":np.repeat(np.arange(12),5),"u":rng.integers(0,2,60),"v":rng.integers(0,2,60),"w":rng.integers(0,2,60)})
cmds="""DESCRIPTIVES a b /SAVE.
MANOVA a b BY g WITH c.
MIXED a WITH b /SUBJECT=s.
MIXED a WITH b /SUBJECT=s /RANDOM_SLOPE.
ARIMA y (1,1,0) FORECAST 3.
NPAR TESTS /WILCOXON=a WITH b.
NPAR TESTS /SIGN=a WITH b.
NPAR TESTS /FRIEDMAN=a b c.
NPAR TESTS /COCHRAN=u v w.
NPAR TESTS /KENDALL=a b c.
NPAR TESTS /JONCKHEERE=a BY g.
NPAR TESTS /RUNS(MEDIAN)=a.
KAPPA u v.
ICC a b c.
MANTEL u v BY w.
CLUSTER a b /K=3."""
r=js("const l=runSyntaxText(%s);const errs=[...document.querySelectorAll('#out .blk h3')].filter(h=>h.textContent.trim()=='خطأ').map(h=>h.parentElement.innerText);return l.concat(errs.map(e=>'ERR '+e))"%__import__('json').dumps(cmds),d)
bad=[l for l in r if not l.startswith("✓")]
print("PASS" if not bad and len(r)==16 else "FAIL","syntax new commands",len(r),bad)
