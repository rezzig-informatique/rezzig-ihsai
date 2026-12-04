import sys,json;sys.path.insert(0,'.')
from jx import js
r=js("""sample();const out=[];for(const k of Object.keys(specs)){const s=specs[k];if(!s.f)continue;
 try{const a={};for(const f of s.f){const [id,lab,opts,multi,def,kind]=f;if(kind==='chk'){a[id]=!!def;continue}
  if(opts===null){a[id]=def===undefined?'':def;continue}
  const tmp=document.createElement('select');tmp.innerHTML=opts();const os=[...tmp.options].filter(o=>o.value!=='');
  if(multi)a[id]=os.slice(0,Math.min(3,os.length)).map(o=>+o.value);else a[id]=os.length?(/^\\d+$/.test(os[0].value)?+os[0].value:os[0].value):null}
  const before=document.querySelectorAll('#out .blk').length;
  try{s.run(a)}catch(e){out.push([k,'THROW',e.message]);continue}
  const h=document.querySelector('#out .blk h3');out.push([k,h?h.textContent:'?',document.querySelector('#out .blk')?.innerText.slice(0,70).replace(/\\n/g,' ')])
 }catch(e){out.push([k,'HARNESS',e.message])}}
return out""")
for k,t,m in r:
    flag="" if t not in("THROW","HARNESS","خطأ") else "  <<<<"
    if flag:print(k,t,m,flag)
print(len(r),"specs smoke-run; flagged lines above")
