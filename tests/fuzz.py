import sys,json;sys.path.insert(0,'.')
from jx import js
import numpy as np,pandas as pd
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1);n=90
d=pd.DataFrame({"n1":rng.normal(10,3,n),"n2":rng.normal(0,1,n),"n3":rng.integers(0,6,n).astype(float),"n4":rng.exponential(2,n)+.1,"n5":rng.normal(5,1,n),"c2":rng.choice(["a","b"],n),"c3":rng.choice(["x","y","z"],n),"bin":rng.integers(0,2,n).astype(float),"t":np.arange(n,dtype=float)})
for c in ["n1","n2","n4"]:d.loc[rng.choice(n,8,replace=False),c]=np.nan
r=js("""const NUM=[0,1,2,3,4],CAT=[5,6],BIN=7,TIME=8;const out=[];window.RAN=0;window.ERRS=[];const skip=new Set(['merge','compute','recode','delvars','select','split','weight','sort','aggregate','casestovars','varstocases','rank','zscore','bin','replmiss']);
const snapshot=JSON.stringify({cols,rows});
for(const k of Object.keys(specs)){const s=specs[k];if(!s.f||skip.has(k))continue;const o=JSON.parse(snapshot);cols=o.cols;rows=o.rows;SEL={expr:'',fn:null};SPLIT=null;WCOL=null;
 const a={};let ni=0,ci=0;for(const f of s.f){const [id,lab,opts,multi,def,kind]=f;if(kind==='chk'){a[id]=!!def;continue}if(opts===null){a[id]=def===undefined?'':def;continue}
  const tmp=document.createElement('select');tmp.innerHTML=opts();const vals=[...tmp.options].map(o=>o.value).filter(v=>v!=='');const txt=tmp.innerHTML;
  const isCatField=/catO/.test(String(opts))||(f[1]||'').match(/فئ|مجموع|عامل|تصنيف|العامل|الصفوف|الأعمدة|ثنائي|قيمتان|الطبقة|التعرّض/);
  if(multi){const pickN=(id==='fac')?[]:NUM.slice(ni,ni+3);a[id]=(id==='fac'||id==='cov'&&k==='mixed')?[]:pickN;if(id==='cov')a[id]=NUM.slice(1,3);if(id==='fac')a[id]=[]}
  else if(vals.length&&!/^\\d+$/.test(vals[0])){a[id]=vals[0]}
  else{if(isCatField)a[id]=(f[1]||'').match(/ثنائي|قيمتان|الصفوف|الأعمدة|التعرّض|الطبقة/)?5:6;else a[id]=NUM[ni++%5]}
 }
 // overrides for known tricky specs
 if(k==='ts'||k==='arima'){a.y=4}
 if(k==='km'||k==='cox'){a.t=3;a.e=7;a.ev='1';a.cov=[1];if(k==='km')a.g=5}
 if(k==='logit'){a.y=7;a.cov=[1,3];a.fac=[5]}
 if(k==='mnl'||k==='ord'){a.y=6;a.cov=[1,3];a.fac=[]}
 if(k==='lda'){a.g=6;a.v=[1,3,4]}
 if(k==='manova'){a.y=[1,3];a.fac=[6];a.cov=[]}
 if(k==='mixed'){a.y=1;a.s=6;a.cov=[3];a.fac=[]}
 if(k==='glmx'){a.y=2;a.cov=[1,3];a.fac=[5];a.off='';}
 if(k==='tree'){a.y=6;a.x=[1,3,4]}
 if(k==='mh'){a.x=5;a.y=7;a.s=6}
 if(k==='perm'){a.y=1;a.g=5}
 if(k==='cochran'){a.v=[7,7,7]}
 if(k==='kappa'){a.y=5;a.z=5}
 if(k==='chi'||k==='cross'){a.a=5;a.b=6}
 if(k==='mw'||k==='ks2'||k==='ttest'){a.y=1;a.g=5}
 if(k==='anova'||k==='kw'||k==='jt'){a.y=1;a.g=k==='jt'?2:6}
 if(k==='reg'){a.y=1;a.x=[3,4]}
 if(k==='wilcoxon'||k==='sign'){a.y=1;a.z=4}
 if(k==='mcnemar'){a.y=5;a.z=5}
 if(k==='binom'){a.y=5}
 if(k==='gof'){a.y=6}
 if(k==='roc'){a.y=7;a.v=[1]}
 if(k==='partial'){a.y=1;a.z=3;a.c=[4]}
 const nb=document.querySelectorAll('#out .blk').length;
 try{s.run(a);RAN++}catch(e){const m=e.message;ERRS.push(k+': '+m.slice(0,60));if(/Cannot|undefined|not a function|is not|Invalid|NaN|Maximum/.test(m))out.push([k,'JSERR',m,JSON.stringify(a)]);continue}
 const blk=document.querySelector('#out .blk');const t=blk?blk.innerText:'';if(/NaN|undefined|Infinity|null/.test(t))out.push([k,'BADTEXT',t.match(/.{0,30}(NaN|undefined|Infinity|null).{0,20}/)[0].replace(/\\n/g,' '),JSON.stringify(a)]);
}
out.push(['RAN',RAN,JSON.stringify(ERRS)]);return out""",d,timeout=120)
for x in r:print(x)
print(len(r),"findings")
