const {chromium}=require('playwright');const fs=require('fs');const [src,dst,size]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+size,height:+size}});fs.mkdirSync(dst,{recursive:true});
for(const f of fs.readdirSync(src).filter(f=>f.endsWith('.svg'))){await p.setContent(`<style>body{margin:0}</style><img src="data:image/svg+xml;base64,${fs.readFileSync(src+'/'+f).toString('base64')}" width=${size} height=${size}>`);await p.screenshot({path:dst+'/'+f.replace('.svg','.png')});}
// contact sheet
const imgs=fs.readdirSync(src).filter(f=>f.endsWith('.svg')).sort();await p.setViewportSize({width:6*170,height:4*170});
await p.setContent('<body style="margin:0;display:grid;grid-template-columns:repeat(6,170px)">'+imgs.map(f=>`<img style="width:160px;margin:5px;border-radius:36px" src="data:image/svg+xml;base64,${fs.readFileSync(src+'/'+f).toString('base64')}">`).join(''));await p.screenshot({path:'/tmp/sheet.png'});await b.close()})();
