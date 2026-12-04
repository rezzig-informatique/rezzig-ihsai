import sys;sys.path.insert(0,'.')
from jx import js
import pandas as pd
def ok(n,c):print("PASS" if c else "FAIL",n)
d=pd.DataFrame({"a":[1.0,2,3,4,5],"b":[2.0,4,6,8,11]})
r=js("""openPalette();const q=document.getElementById('palq');q.value='ايسوا';q.dispatchEvent(new Event('input'));const n_bad=document.querySelectorAll('#palr a').length;
q.value='كوكران';q.dispatchEvent(new Event('input'));const hit=[...document.querySelectorAll('#palr a')].map(a=>a.textContent);
q.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter'}));const dlgOn=document.getElementById('dlg').classList.contains('on'),title=document.querySelector('#box h3')?.textContent;
closeD();toggleDark();const dark=document.documentElement.classList.contains('dark');toggleDark();const light=!document.documentElement.classList.contains('dark');
return {n_bad,hit,dlgOn,title,dark,light,palOn:document.getElementById('pal').classList.contains('on')}""",d)
ok("palette finds Cochran",any("كوكران" in h for h in r["hit"]));ok("palette Enter opens dialog",r["dlgOn"] and "كوكران" in (r["title"] or ""));ok("palette closes",not r["palOn"]);ok("dark toggle",r["dark"] and r["light"])
r=js("""render();await new Promise(r=>setTimeout(r,1800));const s=localStorage.getItem('ihsai_session');const o=JSON.parse(s);
cols=[{name:'x'}];rows=[[''],['']];render();restoreSession();return {saved:!!s,n:o.rows.length,after:rows.length,c:cols.map(c=>c.name)}""",d)
ok("autosave+restore",r["saved"] and r["n"]==5 and r["after"]==5 and r["c"]==["a","b"])
