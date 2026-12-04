import pandas as pd,numpy as np,sys
sys.path.insert(0,'.')
from jx import js
def ok(n,c):print("PASS" if c else "FAIL",n)
d=pd.DataFrame({"a":[1,2,3,4,5,6],"b":[2,4,5,4,5,7.],"g":["x","y","x","y","x","y"]})
r=js("const l=runSyntaxText('RECODE a (1,2=1)(3 thru 4=2)(ELSE=9) INTO r.\\nRANK b (D).\\nNPAR TESTS /M-W=a BY g.\\nNPAR TESTS /K-W=a BY g.\\nEXPLORE VARIABLES=a b.\\nFACTOR VARIABLES=a b r.\\nMEANS a BY g.\\nDELETE VARIABLES r.');return [l,cols.map(c=>c.name),rows.map(r=>r[3])]",d)
print(r[0]);ok("all commands ok",all(x.startswith("✓") for x in r[0]));ok("recode col created then deleted",r[1]==["a","b","g","Rb"] and r[1].count("r")==0)
r=js("runSyntaxText('RECODE a (1,2=1)(3 thru 4=2)(ELSE=9) INTO r.');return rows.map(r=>r[3])",d);ok("recode values "+str(r),r==["1","1","2","2","9","9"])
