const fs=require("fs");
const sym=f=>`<span style="color:#019494;display:inline-block">${fs.readFileSync(f,"utf8").replace("<svg ","<svg fill=\"currentColor\" ")}</span>`;
const row=f=>`<div class=r>${[200,32,16].map(z=>`<div style="width:${z}px;height:${z}px">${sym(f)}</div>`).join("")}</div>`;
fs.writeFileSync("symsheet.html",`<style>body{margin:0;padding:30px;background:#fff}.r{display:flex;gap:40px;align-items:end;margin-bottom:30px}.r svg{width:100%;height:100%;display:block}.r div{display:flex}.r div span{width:100%;height:100%}</style>${["symA.svg","symB.svg","symC.svg"].map(row).join("")}`);
