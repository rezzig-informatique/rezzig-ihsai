import json,base64,subprocess,re,os,sys
import pandas as pd,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
def js(code,df=None,kinds=None,timeout=120):
    """run JS in the app with df loaded as cols/rows; code must `return` a JSON-able value (async allowed)"""
    src=open(os.path.join(HERE,'..','index.html')).read()
    pre=""
    if df is not None:
        cols=[{"name":c,"kind":("str" if df[c].dtype==object else "num")} for c in df.columns]
        rws=[["" if (isinstance(v,float) and np.isnan(v)) or v is None else str(v) for v in r] for r in df.itertuples(index=False)]
        pre="cols=%s;rows=%s;"%(json.dumps(cols),json.dumps(rws))
    t=src.replace('\ninit();\n</script>','''\ninit();
(async()=>{let out;try{'''+pre+'''out=await (async()=>{'''+code+'''})();}catch(e){out={__error:e.message+" "+(e.stack||"").slice(0,300)}}
document.body.insertAdjacentHTML("beforeend","<pre id=RES>"+btoa(unescape(encodeURIComponent(JSON.stringify(out,(k,v)=>typeof v==="number"&&!isFinite(v)?String(v):v))))+"</pre>")})();
</script>''')
    p=os.path.join(HERE,'_t.html');open(p,'w').write(t)
    d=subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--virtual-time-budget=60000","--dump-dom","file://"+p],capture_output=True,text=True,timeout=timeout).stdout
    m=re.search(r'<pre id="RES">(.*?)</pre>',d,re.S)
    if not m: raise RuntimeError("no result: "+d[-400:])
    r=json.loads(base64.b64decode(m.group(1)).decode())
    if isinstance(r,dict) and "__error" in r: raise RuntimeError(r["__error"])
    return r
