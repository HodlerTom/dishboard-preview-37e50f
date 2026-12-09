const { chromium } = require('/usr/local/lib/pnpm/5/.pnpm/playwright-core@1.59.1/node_modules/playwright-core');
const path=require('path');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for (const [f,w] of [['mock-whatsapp',440],['mock-x',600]]){
 const p=await b.newPage({viewport:{width:w,height:400},deviceScaleFactor:2});
 await p.goto('file://'+path.join(__dirname,'html',f+'.html'));await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:path.join(__dirname,'..',f+'.png'),fullPage:true});}
await b.close();})();
