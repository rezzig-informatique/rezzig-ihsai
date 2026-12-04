import sys;sys.path.insert(0,'.')
from jx import js
import pandas as pd,numpy as np
def ok(n,c):print("PASS" if c else "FAIL",n)
d=pd.DataFrame({"a":[1.0,2,3,4,5],"b":[2.0,4,6,8,11]})
r=js("""const n0=cols.length;runWrapped(specs.zscore,{v:[0]});const n1=cols.length;undoData();const n2=cols.length;
runWrapped(specs.sort,{y:1,o:'d'});const first=rows[0][1];undoData();const back=rows[0][1];
addRows(3);const l1=rows.length;undoData();const l2=rows.length;undoData();undoData();undoData();
return {n0,n1,n2,first,back,l1,l2,left:window._undo.length}""",d)
ok("undo zscore var",r["n0"]==2 and r["n1"]==3 and r["n2"]==2);ok("undo sort",float(r["first"])==11 and float(r["back"])==2);ok("undo addRows",r["l1"]==8 and r["l2"]==5);ok("undo empty stack safe",r["left"]==0)
