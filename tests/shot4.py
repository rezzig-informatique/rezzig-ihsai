import subprocess,os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(HERE+'/../index.html').read()
def shot(code,out,w=1400,h=850):
    t=src.replace('\ninit();\n</script>','\ninit();\n(async()=>{try{'+code+'}catch(e){document.body.insertAdjacentHTML("beforeend","<pre style=position:fixed;top:0;background:#fff;z-index:99>"+e.stack+"</pre>")}})();\n</script>')
    open(HERE+'/_s.html','w').write(t)
    subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--hide-scrollbars",f"--window-size={w},{h}","--virtual-time-budget=20000","--screenshot="+out,"file://"+HERE+"/_s.html"],capture_output=True)
D="/downloads/"
shot("sample();runDesc({v:[2,3,4,5]});runT && specs.mw && 0;specs.chart.run&&0;",D+"ihsai-screenshot-1-data.png",1900,900)
shot("sample();specs.compute.run({tn:'ناجح',ex:'IF(الدرجة>=70,1,0)',cond:''});specs.logit.run({y:6,cov:[3],fac:[]});specs.chart2.run({type:'meanbar',y:4,x:1,v:[]});",D+"ihsai-screenshot-3-chart-logistic.png",1900,1100)
shot("sample();specs.compute.run({tn:'ناجح',ex:'IF(الدرجة>=70,1,0)',cond:''});runAssume({y:4,g:1});specs.reg.run({y:4,x:[3,2],save:false,plots:false});",D+"ihsai-screenshot-2-regression-report.png",1900,1200)
