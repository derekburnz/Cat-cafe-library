// Render the detailed funnels PNG: node render-funnels.js funnels-<stamp>.json
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
(async()=>{const dir=__dirname,src=process.argv[2],out=process.argv[3]||src.replace(/\.json$/,'.png');
 fs.writeFileSync(path.join(dir,'fdata.js'),'window.FDATA='+fs.readFileSync(path.resolve(src),'utf8')+';');
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900},deviceScaleFactor:1.5});
 await p.goto('file://'+path.join(dir,'funnels.html'));await (await p.$('#app')).screenshot({path:path.resolve(out)});await b.close();console.log(out)})();
