import {validate,download,clone} from './model.js';
import {Runtime} from './runtime.js';
import {Studio} from './editor.js';
const root=document.getElementById('root');
const original=validate(JSON.parse(document.getElementById('project-data').textContent));
let project=original, runtime, studio;
const published=window.HORIZON_PUBLISHED===true||new URLSearchParams(location.search).has('play');
try{const p=published?null:localStorage.getItem('horizon-v7-project');if(p)project=validate(JSON.parse(p));}catch(e){console.warn(e);}
// Self-contained export bundles the same runtime modules as the deployed game.
async function exportHtml(p){let code=window.HORIZON_BUNDLE,css=window.HORIZON_CSS;if(!code){const base=new URL('./assets/engine/',document.baseURI);const parts=await Promise.all(['model.js','geometry.js','runtime.js','advanced.js','editor.js','main.js'].map(async name=>{const r=await fetch(new URL(name,base));if(!r.ok)throw Error('Module absent : '+name);return r.text();}));code=parts.map(x=>x.replace(/^import .*?;\s*$/gm,'').replace(/^export /gm,'')).join('\n');css=await (await fetch(new URL('engine.css',base))).text();}const data=JSON.stringify(p).replace(/</g,'\\u003c');const js=code.replace(/<\/script/gi,'<\\/script');download('jeu.html','<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Point &amp; Click</title><style>'+css+'</style><div id="root"></div><script type="application/json" id="project-data">'+data+'</script><script>window.HORIZON_PUBLISHED=true;window.HORIZON_BUNDLE='+JSON.stringify(code).replace(/</g,'\\u003c')+';window.HORIZON_CSS='+JSON.stringify(css).replace(/</g,'\\u003c')+';</script><script type="module">'+js+'</script></html>','text/html');}
function play(p){project=p;runtime?.destroy();runtime=new Runtime(root,p,{published,onExit:()=>{runtime.destroy();runtime=null;openStudio(project);}});runtime.stage.style.setProperty('--aspect',String(p.width/p.height));}
function openStudio(p){studio=new Studio(root,p,{onExit:play,onExport:exportHtml});}
if(!published&&new URLSearchParams(location.search).has('studio'))openStudio(project);else play(project);
