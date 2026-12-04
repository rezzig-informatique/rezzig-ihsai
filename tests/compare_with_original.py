import json,pandas as pd,numpy as np,pyreadstat,sys
res=json.load(open('res.json'));orig=pd.read_pickle('orig.pkl')
for f in ["t_plain.sav","t_comp.sav","t_z.zsav"]:
    r=res[f];print("==",f,"compressed",r["meta"]["compressed"],"label",r["meta"]["fileLabel"])
    cols=r["cols"];rows=r["rows"];bad=0
    for ci,c in enumerate(cols):
        o=orig[orig.columns[ci]]
        for ri in range(len(orig)):
            v=rows[ri][ci];ov=o.iloc[ri]
            if c["kind"]=="num":
                if isinstance(ov,pd.Timestamp):
                    exp=(ov.to_pydatetime().timestamp()+12219379200+0) if False else None
                    continue
                exp="" if pd.isna(ov) else ov
                if (exp=="" and v!="") or (exp!="" and abs(float(v)-exp)>1e-9): bad+=1;print("num diff",c["name"],ri,v,ov)
            else:
                if v!=(ov if isinstance(ov,str) else ""): bad+=1;print("str diff",c["name"],ri,repr(v),repr(ov))
    print("cell mismatches:",bad)
    print("names",[c["name"] for c in cols]==list(orig.columns),"labels",{c["name"]:c.get("label") for c in cols if c.get("label")})
    print("vl",{c["name"]:c["vl"] for c in cols if c.get("vl")})
    print("miss",{c["name"]:c["miss"] for c in cols if c.get("miss")})
    print("meas",{c["name"]:c["measure"] for c in cols},"date",[c["name"] for c in cols if c.get("date")])
    # roundtrip JS reread equals first
    print("JS reread == first read:",r["rt"]["rows"]==rows,[ (a.get("vl"),a.get("miss"),a.get("label"),a.get("measure"))==(b.get("vl"),b.get("miss"),b.get("label"),b.get("measure")) for a,b in zip(cols,r["rt"]["cols"])].count(False)==0)
    # pyreadstat reads our output
    fn="resave_"+f.replace('.zsav','.sav')
    d,m=pyreadstat.read_sav(fn,user_missing=True)
    print("pyreadstat reads resave:",d.shape,"labels",{k:v for k,v in m.column_names_to_labels.items() if v})
    print(" value labels",m.variable_value_labels," missing",m.missing_ranges, "file_label",m.file_label)
    same=True
    for c in orig.columns:
        if c=="birth":continue
        a=d[c];b=orig[c]
        if b.dtype==object: ok=(a.fillna("").astype(str).values==b.fillna("").astype(str).values).all()
        else: ok=np.allclose(a.values.astype(float),b.values.astype(float),equal_nan=True)
        if not ok: same=False;print(" DIFF col",c)
    print(" data identical to original (excl. date col):",same, "date col dtype",d["birth"].dtype, d["birth"].iloc[0], orig["birth"].iloc[0])
