import numpy as np,pandas as pd,sys,scipy.stats as st
sys.path.insert(0,'.')
from jx import js
def ok(n,c):print("PASS" if c else "FAIL",n)
rng=np.random.default_rng(4);d=pd.DataFrame({"x":rng.normal(5,2,40),"g":rng.choice(["a","b","c"],40)})
r=js("specs.zscore.run({v:[0]});return rows.map(r=>+r[2])",d);ok("zscore",np.allclose(r,st.zscore(d.x,ddof=1),atol=1e-9))
r=js("specs.bin.run({y:0,k:'4',m:'q',tn:'b'});return rows.map(r=>+r[2])",d);q=np.quantile(d.x,[.25,.5,.75]);ok("bin quantile",list(r)==list(1+(d.x.values[:,None]>q).sum(1)))
x=d.x.copy();x[[3,10,11]]=np.nan;d2=pd.DataFrame({"x":x})
r=js("specs.replmiss.run({v:[0],m:'lin',new:true});return rows.map(r=>r[1])",d2);ok("interp linear",np.allclose([float(v) for v in r],x.interpolate().values,atol=1e-9))
r=js("specs.replmiss.run({v:[0],m:'mean',new:true});return rows.map(r=>r[1])",d2);ok("fill mean",np.allclose([float(v) for v in r],x.fillna(x.mean()).values,atol=1e-9))
r=js("specs.missrep.run({v:[0]});return LAST",d2);ok("missrep complete",r["complete"]==37)
for t,code in [("meanbar","{type:'meanbar',y:0,x:1,v:[]}"),("err","{type:'err',y:0,x:1,v:[]}"),("pie","{type:'pie',y:'',x:1,v:[]}"),("line","{type:'line',y:0,x:'',v:[]}"),("smatrix","{type:'smatrix',y:'',x:'',v:[0,2]}")]:
    dd=d.copy();dd["w"]=dd.x*2+rng.normal(0,1,40)
    n=js("specs.chart2.run(%s);return document.querySelectorAll('#out svg').length"%code,dd);ok("chart2 "+t+" svg count %s"%n,n>=1)
