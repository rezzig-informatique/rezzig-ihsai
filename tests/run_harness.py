import base64,json,subprocess,re,html,sys
files=sys.argv[1:]
js="const F={"+",".join('"%s":"%s"'%(f,base64.b64encode(open(f,'rb').read()).decode()) for f in files)+"};"
src=open('../src/index.html').read()
test=src.replace('init();\n</script>','''init();
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;
(async()=>{const out={};
 for(const f in F){try{
  if(f.endsWith(".xlsx")){const r=await readXlsx(b64(F[f]));out[f]={xlsx:r};continue}
  const r=await readSav(b64(F[f]));cols=r.cols;rows=r.rows;meta={fname:"x",fileLabel:r.meta.fileLabel,weight:r.meta.weight,warn:[]};
  const w=buildSav();let s="";for(const b of w.bytes)s+=String.fromCharCode(b);
  const r2=await readSav(w.bytes.buffer);
  out[f]={cols:r.cols,rows:r.rows,meta:r.meta,resave:btoa(s),warn:w.warn,rt:{cols:r2.cols,rows:r2.rows}};
 }catch(e){out[f]={error:e.message+" "+e.stack}}}
 document.body.insertAdjacentHTML("beforeend","<pre id=RES>"+btoa(unescape(encodeURIComponent(JSON.stringify(out,(k,v)=>v===Infinity?"INF":v===-Infinity?"-INF":v))))+"</pre>");})();
</script>''').replace('<script>','<script>'+js,1)
open('h.html','w').write(test)
d=subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--virtual-time-budget=20000","--dump-dom","file://"+__import__('os').path.abspath('h.html')],capture_output=True,text=True).stdout
m=re.search(r'<pre id="RES">(.*?)</pre>',d,re.S)
if not m: print(d[-1500:]);sys.exit(1)
res=json.loads(base64.b64decode(m.group(1)).decode())
json.dump(res,open('res.json','w'),ensure_ascii=False)
for f,r in res.items():
    if "error" in r: print(f,"ERROR",r["error"][:400]);continue
    if "resave" in r: open("resave_"+f.replace('.zsav','.sav'),"wb").write(base64.b64decode(r["resave"]))
    print(f,"ok", r.get("warn"), (r.get("meta") or {}).get("warn"))
