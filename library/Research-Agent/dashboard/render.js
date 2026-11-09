// Render a stats dashboard PNG: node render.js data-<stamp>.json [out.png]
// Copies the JSON into data.js beside template.html, opens it in Chromium and screenshots the page.
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
(async()=>{const dir=__dirname,src=process.argv[2],out=process.argv[3]||src.replace(/\.json$/,'.png').replace('data-','dashboard-');
 fs.writeFileSync(path.join(dir,'data.js'),'window.DATA='+fs.readFileSync(path.resolve(src),'utf8')+';');
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900},deviceScaleFactor:1.5});
 await p.goto('file://'+path.join(dir,'template.html'));const app=await p.$('#app');await app.screenshot({path:path.resolve(out)});await b.close();console.log(out)})();
