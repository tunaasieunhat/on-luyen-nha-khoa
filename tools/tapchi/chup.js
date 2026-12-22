// node chup.js <html> <png> <rộng> <cao> [tỷ lệ]
const{chromium}=require('playwright');(async()=>{const[h,o,w,g,s]=process.argv.slice(2);const b=await chromium.launch(),p=await b.newPage({viewport:{width:+w,height:+g},deviceScaleFactor:+(s||1)});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:o});await b.close()})()
