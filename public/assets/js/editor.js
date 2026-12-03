import { $, load, save } from './storage.js';
import { copy, resolveAsset, validateProject } from './project.js';
const clamp=(v,min,max)=>Math.min(max,Math.max(min,v));
const originalAssets=['hall','science','health','planet','people','atelier'].map(x=>`assets/scenes/${x}.svg`);
export function initEditor(game, defaults, initial, archiveInfo) {
    const dialog=$('editorDialog'), archiveIds=archiveInfo.map(a=>a.id);
    let project=copy(initial),draft,sceneIndex=0,spotIndex=-1,drag=null,dirty=false;
    const scene=()=>draft.scenes[sceneIndex],spot=()=>scene().spots[spotIndex];
    const status=t=>{$('edStatus').textContent=t;};
    const changed=()=>{dirty=true;status('Modifications non appliquées.');};
    const btn=(label,selected,action)=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.setAttribute('aria-current',String(selected));b.onclick=action;return b;};
    const selectOptions=(el,options,value)=>{el.replaceChildren();for(const [v,t] of options){const o=document.createElement('option');o.value=v;o.textContent=t;el.append(o);}el.value=value;};
    function lists(){
        $('edSceneList').replaceChildren(...draft.scenes.map((s,i)=>btn(`${s.number} · ${s.name}`,i===sceneIndex,()=>{sceneIndex=i;spotIndex=-1;render();})));
        $('edSpotList').replaceChildren(...scene().spots.map((z,i)=>btn(z.label,i===spotIndex,()=>{spotIndex=i;render();})));
        $('edDeleteScene').disabled=['hall','atelier'].includes(scene().id);$('edDeleteSpot').disabled=!spot();
    }
    function zoneStyle(el,z){Object.assign(el.style,{left:z.x/12+'%',top:z.y/6.8+'%',width:z.w/12+'%',height:z.h/6.8+'%'});}
    function stage(){
        const s=scene();$('edStageName').textContent=s.name;$('edBackground').src=resolveAsset(s.background);$('edGroundLine').style.top=s.ground+'%';Object.assign($('edSpawnMarker').style,{left:s.spawn+'%',top:s.ground+'%'});
        $('edZones').replaceChildren(...s.spots.map((z,i)=>{const el=document.createElement('div');el.className='editor-zone'+(i===spotIndex?' selected':'');el.dataset.index=i;zoneStyle(el,z);const title=document.createElement('span');title.textContent=z.label;const handle=document.createElement('i');handle.dataset.resize='true';el.append(title,handle);return el;}));
    }
    function coords(){if(spot()) for(const [id,k] of [['edX','x'],['edY','y'],['edW','w'],['edH','h']]) $(id).value=spot()[k];}
    function targets(z){
        let opts=[];if(z.type==='door')opts=draft.scenes.map(s=>[s.id,s.name]);if(z.type==='archive')opts=archiveInfo.map(a=>[a.id,a.label]);if(z.type==='npc')opts=[['curator','L’archiviste']];if(z.type==='activity')opts=[['quiz','Quiz'],['capsule','Capsule temporelle']];
        $('edTargetWrap').hidden=!opts.length;selectOptions($('edTarget'),opts,z.target);if(opts.length&&!opts.some(o=>o[0]===z.target)){z.target=opts[0][0];$('edTarget').value=z.target;}if(!opts.length)z.target='';
    }
    function inspector(){const s=scene();for(const [id,k] of [['edName','name'],['edDescription','description'],['edNarration','narration'],['edSpawn','spawn'],['edGround','ground'],['edHeight','actorHeight']]) $(id).value=s[k];selectOptions($('edAsset'),[...originalAssets.map(a=>[a,a.split('/').pop()]),...(originalAssets.includes(s.background)?[]:[[s.background,'Image personnalisée']])],s.background);$('edNoSpot').hidden=!!spot();$('edSpotFields').hidden=!spot();if(!spot())return;const z=spot();for(const [id,k] of [['edLabel','label'],['edType','type'],['edSpeaker','speaker'],['edLine','line']])$(id).value=z[k];targets(z);coords();}
    function render(){lists();stage();inspector();}
    function open(){draft=copy(project);sceneIndex=Math.max(0,draft.scenes.findIndex(s=>s.id===game.current()));spotIndex=-1;dirty=false;render();status('Les modifications sont locales jusqu’à leur export.');dialog.showModal();}
    function close(){if(!dirty||confirm('Abandonner les modifications non appliquées ?')) dialog.close();}
    $('openEditor').onclick=open;$('edClose').onclick=close;dialog.addEventListener('cancel',e=>{e.preventDefault();close();});
    for(const [id,k] of [['edName','name'],['edDescription','description'],['edNarration','narration']]) $(id).addEventListener('input',()=>{scene()[k]=$(id).value;changed();lists();$('edStageName').textContent=scene().name;});
    for(const [id,k,min,max] of [['edSpawn','spawn',5,95],['edGround','ground',40,100],['edHeight','actorHeight',10,60]])$(id).addEventListener('change',()=>{scene()[k]=clamp(Number($(id).value)||min,min,max);changed();render();});
    $('edAsset').onchange=()=>{scene().background=$('edAsset').value;changed();stage();};
    $('edImage').onchange=async()=>{const f=$('edImage').files[0],s=scene();$('edImage').value='';if(!f)return;if(!['image/png','image/jpeg','image/webp'].includes(f.type)||f.size>2*1024*1024){status('Image refusée : PNG, JPG ou WebP, 2 Mo maximum.');return;}try{const data=await new Promise((ok,no)=>{const r=new FileReader();r.onload=()=>ok(r.result);r.onerror=no;r.readAsDataURL(f);});const img=new Image();img.src=data;await img.decode();s.background=data;changed();render();}catch{status('Image illisible.');}};
    $('edNewScene').onclick=()=>{if(draft.scenes.length>=50){status('Limite : 50 scènes.');return;}let n=draft.scenes.length;while(draft.scenes.some(s=>s.id==='scene-'+n))n++;draft.scenes.push({id:'scene-'+n,name:'Nouvelle scène '+n,number:String(n).padStart(2,'0'),description:'',narration:'',background:scene().background,spawn:15,ground:86,actorHeight:36,spots:[{type:'door',target:'hall',label:'Vestibule',x:30,y:220,w:120,h:280,line:'',speaker:'narrator'}]});sceneIndex=draft.scenes.length-1;spotIndex=-1;changed();render();status('Scène créée. Ajoutez une porte vers cette scène depuis une autre salle, ou utilisez le plan.');};
    $('edDeleteScene').onclick=()=>{const id=scene().id;if(['hall','atelier'].includes(id))return;if(!confirm('Supprimer cette scène et les portes qui y mènent ?'))return;draft.scenes.splice(sceneIndex,1);draft.scenes.forEach(s=>s.spots=s.spots.filter(z=>z.type!=='door'||z.target!==id));sceneIndex=0;spotIndex=-1;changed();render();};
    $('edNewSpot').onclick=()=>{if(scene().spots.length>=100){status('Limite : 100 zones par scène.');return;}scene().spots.push({type:'dialogue',target:'',label:'Nouvelle interaction',x:450,y:200,w:200,h:180,line:'Que se cache-t-il ici ?',speaker:'narrator'});spotIndex=scene().spots.length-1;changed();render();};
    $('edDeleteSpot').onclick=()=>{if(!spot())return;scene().spots.splice(spotIndex,1);spotIndex=-1;changed();render();};
    for(const [id,k] of [['edLabel','label'],['edLine','line']])$(id).addEventListener('input',()=>{if(!spot())return;spot()[k]=$(id).value;changed();lists();stage();});
    $('edType').onchange=()=>{spot().type=$('edType').value;spot().target='';if(spot().type==='dialogue'&&!spot().line)spot().line='Que se cache-t-il ici ?';changed();render();};
    $('edTarget').onchange=()=>{spot().target=$('edTarget').value;changed();};$('edSpeaker').onchange=()=>{spot().speaker=$('edSpeaker').value;changed();};
    for(const [id,k] of [['edX','x'],['edY','y'],['edW','w'],['edH','h']])$(id).addEventListener('change',()=>{const z=spot();const v=Math.round(Number($(id).value)||0);z[k]=k==='x'?clamp(v,0,1200-z.w):k==='y'?clamp(v,0,680-z.h):k==='w'?clamp(v,20,1200-z.x):clamp(v,20,680-z.y);changed();render();});
    const zones=$('edZones');zones.addEventListener('pointerdown',e=>{const el=e.target.closest('.editor-zone');if(!el)return;e.preventDefault();spotIndex=Number(el.dataset.index);const z=spot();drag={id:e.pointerId,x:e.clientX,y:e.clientY,start:copy(z),resize:!!e.target.dataset.resize,box:zones.getBoundingClientRect()};zones.setPointerCapture(e.pointerId);lists();stage();inspector();});
    zones.addEventListener('pointermove',e=>{if(!drag||drag.id!==e.pointerId)return;const snap=v=>$('edSnap').checked?Math.round(v/10)*10:Math.round(v);const z=spot(),a=drag.start,dx=(e.clientX-drag.x)/drag.box.width*1200,dy=(e.clientY-drag.y)/drag.box.height*680;if(drag.resize){z.w=clamp(snap(a.w+dx),20,1200-a.x);z.h=clamp(snap(a.h+dy),20,680-a.y);}else{z.x=clamp(snap(a.x+dx),0,1200-a.w);z.y=clamp(snap(a.y+dy),0,680-a.h);}zoneStyle(zones.querySelector('.selected'),z);coords();changed();});
    for(const type of ['pointerup','pointercancel','lostpointercapture'])zones.addEventListener(type,()=>{drag=null;});
    function checked(){return validateProject(draft,archiveIds);}
    $('edApply').onclick=()=>{try{checked();game.applyProject(draft);project=copy(draft);const persisted=save('editor-project-v1',JSON.stringify(project)===JSON.stringify(defaults)?null:project);dirty=false;if(persisted)dialog.close();else status('Appliqué pour cette session seulement : stockage plein ou indisponible. Exportez le JSON avant de fermer.');}catch(e){status(e.message);}};
    $('edExport').onclick=()=>{try{checked();const url=URL.createObjectURL(new Blob([JSON.stringify(draft,null,2)],{type:'application/json'}));const a=document.createElement('a');a.href=url;a.download='game-project.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);status('JSON exporté. Placez-le dans data/game-project.json pour le partager via PHP.');}catch(e){status(e.message);}};
    $('edImport').onclick=()=>$('edImportFile').click();$('edImportFile').onchange=async()=>{const f=$('edImportFile').files[0];$('edImportFile').value='';if(!f)return;try{if(f.size>20*1024*1024)throw Error('Fichier trop volumineux (20 Mo maximum).');const p=validateProject(JSON.parse(await f.text()),archiveIds);draft=copy(p);sceneIndex=0;spotIndex=-1;changed();render();}catch(e){status('Import refusé : '+e.message);}};
    $('edReset').onclick=()=>{if(!confirm('Revenir au projet fourni par le serveur ?'))return;draft=copy(defaults);sceneIndex=0;spotIndex=-1;changed();render();};
}
