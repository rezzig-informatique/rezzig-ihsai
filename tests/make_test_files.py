# Generates .sav / .zsav / .xlsx test files with pyreadstat (ReadStat) and openpyxl.
# pip install pyreadstat pandas numpy openpyxl
import pandas as pd, numpy as np, pyreadstat, datetime, openpyxl
rng=np.random.default_rng(1); n=40
df=pd.DataFrame({"id":np.arange(1,n+1).astype(float),"gender":rng.integers(1,3,n).astype(float),
 "score":np.round(rng.normal(60,10,n),2),"age":rng.integers(18,60,n).astype(float),
 "city":rng.choice(["الجزائر","وهران","قسنطينة","Sétif"],n),"short":rng.choice(["a","bb","ccc"],n),
 "notes":["ملاحظة طويلة جدا رقم %d "%i+"x"*int(rng.integers(5,60)) for i in range(n)],
 "satisf":rng.choice([1.,2.,3.,4.,5.,99.],n)})
df.loc[3,"score"]=np.nan; df.loc[7,"city"]=""
df["birth"]=[datetime.datetime(1990,1,1)+datetime.timedelta(days=int(d)) for d in rng.integers(0,9000,n)]
labels={"gender":"الجنس","score":"الدرجة","city":"المدينة","satisf":"الرضا"}
vv={"gender":{1.0:"ذكر",2.0:"أنثى"},"satisf":{1.0:"سيء",5.0:"ممتاز",99.0:"لا جواب"},"short":{"a":"أول","bb":"ثاني"},"city":{"وهران":"Oran"}}
mr={"satisf":[99.0],"age":[{"lo":55,"hi":60}]}
kw=dict(column_labels=[labels.get(c) for c in df.columns],variable_value_labels=vv,missing_ranges=mr,variable_measure={"gender":"nominal","score":"scale","satisf":"ordinal"})
pyreadstat.write_sav(df,"t_plain.sav",file_label="ملف اختبار",**kw)
pyreadstat.write_sav(df,"t_comp.sav",file_label="ملف اختبار",compress=True,**kw)
pyreadstat.write_sav(df,"t_z.zsav",file_label="ملف اختبار",compress=True,**kw)
df.to_pickle("orig.pkl")
wb=openpyxl.Workbook();ws=wb.active;ws.title="بيانات";ws.append(["اسم","درجة","تاريخ","نشط"])
for i in range(10):ws.append(["طالب%d"%i,round(50+i*1.5,1),datetime.date(2026,1,1+i),i%2==0])
wb.create_sheet("ورقة2").append(["x"]);wb.save("t.xlsx")
