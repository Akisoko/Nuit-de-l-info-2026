// Versioned scene format. Coordinates use a fixed 1200 × 680 stage.
export const STAGE = {w:1200,h:680};
export const resolveAsset = path => window.HORIZON_INLINE_ASSETS?.[path] || path;
export const copy = value => JSON.parse(JSON.stringify(value));
const types = ['door','archive','npc','activity','dialogue'];
const text = (v,max=3000) => typeof v==='string' && v.length<=max;
const range = (v,min,max) => Number.isFinite(v) && v>=min && v<=max;
const asset = v => typeof v==='string' && (/^assets\/scenes\/[a-zA-Z0-9_-]+\.svg$/.test(v) || /^data:image\/(png|jpeg|webp);base64,[A-Za-z0-9+/=]+$/.test(v));
export function readDefaultProject() {
    return {version:1,scenes:[...document.querySelectorAll('.museum-scene[data-scene]')].map(el=>({
        id:el.dataset.scene,name:el.dataset.name,number:el.dataset.number,description:el.dataset.description,
        background:el.querySelector('.stage-art').dataset.originalSrc || el.querySelector('.stage-art').getAttribute('src'),spawn:el.dataset.scene==='hall'?45:12,ground:86,actorHeight:36,
        narration:'',spots:[...el.querySelectorAll('[data-spot]')].map(b=>({type:b.dataset.spot,target:b.dataset.target,label:b.dataset.label,
            x:Math.round(parseFloat(b.style.getPropertyValue('--x'))*12),y:Math.round(parseFloat(b.style.getPropertyValue('--y'))*6.8),w:Math.round(parseFloat(b.style.getPropertyValue('--w'))*12),h:Math.round(parseFloat(b.style.getPropertyValue('--h'))*6.8),line:'',speaker:'narrator'}))
    }))};
}
export function validateProject(p, archiveIds) {
    if (!p || p.version!==1 || !Array.isArray(p.scenes) || !p.scenes.length || p.scenes.length>50) throw Error('Format de projet incompatible (version 1, 1 à 50 scènes).');
    const ids=new Set(p.scenes.map(s=>s?.id));
    if(ids.size!==p.scenes.length || !ids.has('hall') || !ids.has('atelier')) throw Error('Les identifiants doivent être uniques ; hall et atelier sont obligatoires.');
    for(const s of p.scenes) {
        if(!s || !/^[a-z][a-z0-9-]{0,40}$/.test(s.id) || !text(s.name,120) || !s.name.trim() || !text(s.number,12) || !text(s.description) || !text(s.narration) || !asset(s.background) || !range(s.spawn,5,95) || !range(s.ground,40,100) || !range(s.actorHeight,10,60) || !Array.isArray(s.spots) || s.spots.length>100) throw Error('Scène invalide : '+(s?.id??'?'));
        for(const z of s.spots) {
            if(!z || !types.includes(z.type) || !text(z.target,120) || !text(z.label,160) || !z.label.trim() || !text(z.line) || !['narrator','traveler','curator'].includes(z.speaker) || !range(z.x,0,1180) || !range(z.y,0,660) || !range(z.w,20,1200-z.x) || !range(z.h,20,680-z.y)) throw Error('Zone invalide dans '+s.name+'.');
            if(z.type==='door' && !ids.has(z.target)) throw Error('Porte sans destination : '+z.label);
            if(z.type==='archive' && !archiveIds.includes(z.target)) throw Error('Archive inconnue : '+z.label);
            if(z.type==='activity' && !['quiz','capsule'].includes(z.target)) throw Error('Activité inconnue : '+z.label);
            if(z.type==='npc' && z.target!=='curator') throw Error('Personnage inconnu : '+z.label);
            if(z.type==='dialogue' && !z.line.trim()) throw Error('Dialogue vide : '+z.label);
        }
    }
    return p;
}
export function makeSpot(z) {
    const b=document.createElement('button'); b.type='button'; b.className='hotspot hotspot-'+z.type;
    Object.assign(b.dataset,{spot:z.type,target:z.target,label:z.label,line:z.line,speaker:z.speaker});
    b.setAttribute('aria-label',z.label);
    for(const [k,v] of Object.entries({x:z.x/12,y:z.y/6.8,w:z.w/12,h:z.h/6.8})) b.style.setProperty('--'+k,v+'%');
    const label=document.createElement('span'); label.className='spot-label';
    const t=document.createElement('span');t.textContent=z.label;label.append(t);
    if(z.type==='archive'){const state=document.createElement('span');state.className='spot-state';state.textContent='+';state.setAttribute('aria-hidden','true');label.append(state);}
    b.append(label);return b;
}
export function renderProject(p) {
    const frame=document.getElementById('sceneFrame');
    const actorTemplate=frame.querySelector('.actor').cloneNode(true);
    frame.replaceChildren();
    for(const s of p.scenes){
        const el=document.createElement('div');el.className='museum-scene';el.hidden=true;
        Object.assign(el.dataset,{scene:s.id,name:s.name,number:s.number,description:s.description,narration:s.narration,spawn:s.spawn});
        el.style.setProperty('--ground',s.ground+'%');el.style.setProperty('--actor-height',s.actorHeight+'%');
        const img=document.createElement('img');img.className='stage-art';img.src=resolveAsset(s.background);img.alt='';img.draggable=false;
        const ground=document.createElement('button');ground.className='walk-ground';ground.type='button';ground.tabIndex=-1;ground.setAttribute('aria-label','Marcher dans la salle');
        el.append(img,ground,...s.spots.map(makeSpot),actorTemplate.cloneNode(true));frame.append(el);
    }
    const map=document.querySelector('.floorplan');map.replaceChildren();
    for(const s of p.scenes){const b=document.createElement('button');b.type='button';b.dataset.map=s.id;b.className='map-room map-'+s.id;const n=document.createElement('span');n.className='map-number';n.textContent=s.number;const title=document.createElement('strong');title.textContent=s.name;const info=document.createElement('small');b.append(n,title,info);map.append(b);}
}
