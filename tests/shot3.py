import subprocess,os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(HERE+'/../index.html').read()
def shot(code,out,w=1500,h=900):
    t=src.replace('\ninit();\n</script>','\ninit();\n(async()=>{try{'+code+'}catch(e){document.body.insertAdjacentHTML("beforeend","<pre style=position:fixed;top:0;background:#fff;z-index:99>"+e.stack+"</pre>")}})();\n</script>')
    open(HERE+'/_s.html','w').write(t)
    subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--hide-scrollbars",f"--window-size={w},{h}","--virtual-time-budget=20000","--screenshot="+out,"file://"+HERE+"/_s.html"],capture_output=True)

pre="sample();"
shot(pre+"specs.compute.run({tn:'ناجح',ex:'IF(الدرجة>=70,1,0)',cond:''});runAssume({y:4,g:1});specs.logit.run({y:6,cov:[3],fac:[]});specs.reg.run({y:4,x:[3,2],save:false,plots:false});","/downloads/ihsai/tests/p1.png",1500,1500)
