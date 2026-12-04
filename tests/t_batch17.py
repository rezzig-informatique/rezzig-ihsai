import numpy as np,pandas as pd,sys
sys.path.insert(0,'.')
from jx import js
from sklearn.tree import DecisionTreeClassifier
def ok(n,c,e=""):print("PASS" if c else "FAIL",n,e)
rng=np.random.default_rng(8);n=400
X=rng.normal(0,1,(n,3));yy=np.where(X[:,0]+.5*X[:,1]**2+rng.normal(0,.7,n)>.6,"hi",np.where(X[:,2]<-.5,"mid","lo"))
d=pd.DataFrame({"c":yy,"a":X[:,0],"b":X[:,1],"e":X[:,2]})
for md,ml in [(3,5),(5,10),(2,1)]:
    r=js("specs.tree.run({y:0,x:[1,2,3],md:'%d',ml:'%d'});return LAST"%(md,ml),d)
    m=DecisionTreeClassifier(max_depth=md,min_samples_leaf=ml,min_samples_split=2*ml,random_state=0).fit(X,yy)
    lv=sorted(set(yy));pr=[lv[i] for i in r["pred"]];sk=m.predict(X)
    ok("tree depth%d leaf%d pred agreement"%(md,ml),(np.array(pr)==sk).mean()>.995,(np.array(pr)==sk).mean())
    ok("tree acc",abs(r["acc"]-(sk==yy).mean())<.01,(r["acc"],(sk==yy).mean()))
    imp=np.array(r["imp"]);ok("tree importance",np.abs(imp-m.feature_importances_).max()<.02,(imp,m.feature_importances_))
r=js("const l=runSyntaxText('GENLIN y BY f WITH x /DISTRIBUTION=POISSON.\\nTREE c WITH x /MAXDEPTH=3.');return [l,[...document.querySelectorAll('#out .blk h3')].map(h=>h.textContent)]",pd.DataFrame({"y":rng.poisson(3,50).astype(float),"f":rng.choice(["u","v"],50),"x":rng.normal(0,1,50),"c":rng.choice(["p","q"],50)}))
ok("syntax genlin/tree",all(l.startswith("✓") for l in r[0]) and "خطأ" not in r[1],r)
