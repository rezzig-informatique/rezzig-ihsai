import sys;sys.path.insert(0,'.')
from jx import js
import numpy as np,pandas as pd
def ok(n,c,e=""):print("PASS" if c else "FAIL",n,e)
rng=np.random.default_rng(1);n=90
d=pd.DataFrame({"x":rng.normal(0,1,n),"t":rng.exponential(2,n)+.1,"e":rng.integers(0,2,n).astype(float),"g":rng.choice(["a","b"],n)})
nev=int((d['e']==1).sum())
r=js("specs.cox.run({t:1,e:2,ev:'1',cov:[0],fac:[]});return LAST",d);ok("cox event '1' matches '1.0' cells",r is not None and r.get("events")==nev,str(r)[:60])
r=js("specs.km.run({t:1,e:2,ev:'1',g:3});return LAST",d);ok("km event '1' matches '1.0' cells",r is not None and sum(g["events"] for g in r["groups"].values())==nev,str(r)[:60])
r=js("const f=new File(['a,b\\n١٢,٣٫٥\\n١٥,٤\\n۲۰,−1\\n'],'t.csv');await handleFile(f);return [cols.map((c,i)=>isNum(i)),rows.map(r=>[cv(r,0),cv(r,1)])]",None);ok("arabic-indic digits numeric",r[0]==[True,True] and r[1]==[[12,3.5],[15,4],[20,-1]],r)
r=js("const f=new File(['x,x,,y z,X\\n1,2,3,4,5\\n'],'t.csv');await handleFile(f);return cols.map(c=>c.name)",None);ok("duplicate header names made unique",r==['x','x_2','VAR3','y z','X_3'],r)
