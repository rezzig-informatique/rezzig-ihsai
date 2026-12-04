import subprocess,os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(HERE+'/../index.html').read()
def shot(code,out,w=1500,h=900):
    t=src.replace('\ninit();\n</script>','\ninit();\n(async()=>{try{'+code+'}catch(e){document.body.insertAdjacentHTML("beforeend","<pre style=position:fixed;top:0;background:#fff;z-index:99>"+e.stack+"</pre>")}})();\n</script>')
    open(HERE+'/_s.html','w').write(t)
    subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--hide-scrollbars",f"--window-size={w},{h}","--virtual-time-budget=20000","--screenshot="+out,"file://"+HERE+"/_s.html"],capture_output=True)
pre="sample();specs.compute.run({tn:'ناجح',ex:'IF(الدرجة>=70,1,0)',cond:''});"
shot(pre+"toggleMenu({stopPropagation(){},target:document.querySelectorAll('.mn button')[4]},4);","/downloads/ihsai/tests/m1.png")
shot(pre+"specs.glm.run({y:4,fac:[1,0],cov:[3]});specs.rm.run({v:[4,5]});specs.logit.run({y:6,cov:[3],fac:[1]});specs.factor.run({v:[2,3,4,5],method:'pca',nf:'auto',rot:'varimax'});specs.select.run({ex:'العمر>=19',del:false});","/downloads/ihsai/tests/m2.png",1500,1300)
shot(pre+"setTab('v');","/downloads/ihsai/tests/m3.png")
