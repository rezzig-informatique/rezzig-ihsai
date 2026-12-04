import subprocess,os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(HERE+'/../index.html').read()
def shot(code,out,w,h):
    t=src.replace('\ninit();\n</script>','\ninit();\n(async()=>{try{'+code+'}catch(e){document.body.insertAdjacentHTML("beforeend","<pre style=position:fixed;top:0;background:#fff;z-index:99>"+e.stack+"</pre>")}})();\n</script>')
    open(HERE+'/_s.html','w').write(t)
    subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--hide-scrollbars",f"--window-size={w},{h}","--virtual-time-budget=20000","--screenshot="+out,"file://"+HERE+"/_s.html"],capture_output=True)
shot("sample();document.querySelector('.menubar .mn button').click();","/tmp/m1.png",412,915)
shot("sample();dlg('reg');","/tmp/m2.png",412,915)
shot("sample();specs.chart2.run({type:'meanbar',y:4,x:1,v:[]});document.getElementById('out').scrollIntoView();","/tmp/m3.png",412,915)
