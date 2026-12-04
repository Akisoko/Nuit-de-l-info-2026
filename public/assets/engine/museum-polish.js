import {findPath,walkable} from './geometry.js';
import {Runtime,el,button} from './runtime.js';
import {asset,get,clamp} from './model.js';

const mpChallenges={
 'restore-ips':{type:'quiz',title:'Réinventer la cellule (2006)',prompt:'Retrouvez l’année où Takahashi et Yamanaka ont obtenu les premières cellules iPS chez la souris :',options:['2006','2014','2021'],answer:0,hint:'Tout juste 20 ans avant la 20e Nuit de l’Info.'},
 'restore-higgs':{type:'scratch',title:'La particule manquante (2012)',prompt:'Balayez le brouillard temporel avec votre curseur pour stabiliser le souvenir du boson de Higgs.',badge:'⚛ Boson de Higgs · CERN 2012'},
 'restore-paris':{type:'quiz',title:'Un accord pour la Terre (2015)',prompt:'Quel seuil de réchauffement l’Accord de Paris cherche-t-il à ne pas dépasser ?',options:['Bien en dessous de 2 °C (effort vers 1,5 °C)','+4,5 °C d’ici 2050','+0 °C dès 2016'],answer:0,hint:'Adopté lors de la COP21 à Paris.'},
 'restore-ligo':{type:'quiz',title:'Écouter l’espace-temps (2016)',prompt:'Quel phénomène LIGO et Virgo ont-ils capté pour la première fois ?',options:['Les ondes gravitationnelles de deux trous noirs','Les anneaux magnétiques de Mars','Les éruptions de la Lune'],answer:0,hint:'Une nouvelle astronomie fondée sur les vibrations de l’espace-temps.'},
 'restore-mrna':{type:'scratch',title:'Le message qui protège (2020)',prompt:'Effacez le voile de l’oubli pour raviver l’archive des vaccins à ARN messager.',badge:'🧬 ARN messager · 2020'},
 'restore-malaria':{type:'quiz',title:'Une protection de plus (2021)',prompt:'Quelle avancée majeure l’OMS a-t-elle recommandée en octobre 2021 ?',options:['Le premier vaccin contre le paludisme (RTS,S)','Un traitement contre le rhume saisonnier','La suppression des moustiquaires'],answer:0,hint:'Un outil collectif pour protéger les enfants.'},
 'restore-webb':{type:'scratch',title:'Remonter à l’aube (2022)',prompt:'Polissez le miroir doré de l’archive pour dévoiler les premières images infrarouges de Webb.',badge:'🔭 Télescope James Webb · 2022'},
 'restore-water':{type:'scratch',title:'Chaque goutte compte (2031)',prompt:'Dissipez la brume pour restaurer ce futur d’économie circulaire de l’eau.',badge:'💧 Eau mutuelle · 2031'},
 'restore-library':{type:'quiz',title:'La bibliothèque sans frontières (2035)',prompt:'Comment ces bibliothèques du futur garantissent-elles l’accès au savoir partout ?',options:['Des savoirs libres accessibles même hors ligne et adaptés aux handicaps','Un abonnement payant réservé aux métropoles','La suppression des livres traduits'],answer:0,hint:'Un savoir accessible sans barrière de connexion.'},
 'restore-microgrid':{type:'scratch',title:'L’énergie en commun (2038)',prompt:'Frottez l’écran pour reconnecter les micro-réseaux solaires citoyens de 2038.',badge:'☀️ Micro-réseaux · 2038'},
 'restore-care':{type:'scratch',title:'Le soin à portée de main (2042)',prompt:'Révélez les plans des cliniques itinérantes solidaires de 2042.',badge:'❤️ Soin de proximité · 2042'},
 'restore-repair':{type:'quiz',title:'Le droit de faire durer (2046)',prompt:'Sur quoi repose le « Droit de faire durer » imaginé pour 2046 ?',options:['Notices ouvertes, pièces disponibles et ateliers de réparation','Appareils scellés et jetables','Remplacement automatique tous les 6 mois'],answer:0,hint:'Réparer plutôt que jeter.'}
};

function mpSfx(rt,kind='tap'){
 if(rt.mpMuted||rt.closed)return;
 try{
  const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;
  if(!rt.mpCtx)rt.mpCtx=new AC();
  if(rt.mpCtx.state==='suspended')rt.mpCtx.resume().catch(()=>{});
  const ctx=rt.mpCtx,t=ctx.currentTime;
  const tone=(f1,f2,dur,type='sine',vol=0.04,delay=0)=>{
   const o=ctx.createOscillator(),g=ctx.createGain();
   o.type=type;o.frequency.setValueAtTime(f1,t+delay);
   if(f2&&f2!==f1)o.frequency.exponentialRampToValueAtTime(f2,t+delay+dur);
   g.gain.setValueAtTime(0.0001,t+delay);g.gain.linearRampToValueAtTime(vol,t+delay+0.015);
   g.gain.exponentialRampToValueAtTime(0.0001,t+delay+dur);
   o.connect(g);g.connect(ctx.destination);o.start(t+delay);o.stop(t+delay+dur+0.02);
  };
  if(kind==='step')tone(150,95,0.05,'triangle',0.025);
  else if(kind==='open')tone(410,540,0.11,'sine',0.035);
  else if(kind==='gain'){tone(523,523,0.13,'sine',0.05,0);tone(659,784,0.22,'sine',0.06,0.08);tone(1046,1046,0.24,'sine',0.04,0.16);}
  else if(kind==='combo'){tone(440,440,0.12,'triangle',0.05,0);tone(554,554,0.12,'triangle',0.05,0.08);tone(659,880,0.26,'sine',0.065,0.16);}
  else if(kind==='glitch'){tone(700,210,0.16,'sawtooth',0.028,0);tone(320,880,0.18,'square',0.022,0.1);}
  else if(kind==='error')tone(190,130,0.15,'triangle',0.045);
  else if(kind==='end'){tone(392,392,0.22,'sine',0.05,0);tone(494,494,0.22,'sine',0.05,0.12);tone(587,587,0.25,'sine',0.05,0.24);tone(784,784,0.45,'sine',0.07,0.36);}
  else tone(490,560,0.06,'sine',0.028);
 }catch{}
}

function mpSpeak(text){
 try{
  if(!window.speechSynthesis)return;
  window.speechSynthesis.cancel();
  const clean=String(text||'').replace(/[\u{1F300}-\u{1FAFF}✓◆▶⚛🧬🔭💧☀️❤️]/gu,' ').replace(/\s+/g,' ').trim();
  if(!clean)return;
  const u=new SpeechSynthesisUtterance(clean);u.lang='fr-FR';u.rate=1.02;
  window.speechSynthesis.speak(u);
 }catch{}
}

async function mpPostCapsule(text,fragments){
 if(!text)return;
 try{
  const list=JSON.parse(localStorage.getItem('horizon-capsules')||'[]');
  list.unshift({title:'✨ Capsule 2046',text,fragments,date:new Date().toISOString().slice(0,10)});
  localStorage.setItem('horizon-capsules',JSON.stringify(list.slice(0,30)));
 }catch{}
 try{
  await fetch(new URL('capsules.php',document.baseURI),{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({title:'✨ Capsule 2046',text,fragments})});
 }catch{}
}

function mpDownloadPostcard(rt){
 const c=document.createElement('canvas');c.width=960;c.height=540;
 const ctx=c.getContext('2d');
 const g=ctx.createLinearGradient(0,0,960,540);g.addColorStop(0,'#17151a');g.addColorStop(1,'#28221b');
 ctx.fillStyle=g;ctx.fillRect(0,0,960,540);
 ctx.strokeStyle='#e0a96d';ctx.lineWidth=3;ctx.strokeRect(20,20,920,500);
 ctx.lineWidth=1;ctx.strokeRect(30,30,900,480);
 ctx.fillStyle='#e0a96d';ctx.font='bold 18px monospace';ctx.fillText('HORIZON 2046 · CARTE POSTALE DU MUSÉE',56,74);
 ctx.fillStyle='#f5ebd4';ctx.font='italic 22px Georgia, serif';ctx.fillText('Message déposé pour les générations futures :',56,142);
 ctx.font='28px Georgia, serif';
 const words=String(rt.state.vars.capsule||'Construisons ensemble un futur vivant et solidaire.').split(/\s+/);
 let line='',y=205;
 for(const w of words){const test=line?line+' '+w:w;if(ctx.measureText(test).width>780){ctx.fillText(line,56,y);line=w;y+=40;if(y>380)break;}else line=test;}
 if(line&&y<=400)ctx.fillText(line,56,y);
 ctx.fillStyle='#9fc995';ctx.font='bold 18px monospace';
 ctx.fillText(`Souvenirs restaurés : ${rt.state.vars.fragments??0} / 12   ·   Score mémoire : ${rt.state.vars.score??0} / 5`,56,472);
 const a=document.createElement('a');a.href=c.toDataURL('image/png');a.download='carte-postale-horizon-2046.png';a.click();
}

function mpSpawnDust(stage){
 const wrap=el('div',{class:'mp-dust','aria-hidden':'true'});
 for(let i=0;i<14;i++){
  wrap.append(el('i',{style:{left:(8+Math.random()*84)+'%',top:(12+Math.random()*70)+'%',animationDelay:(Math.random()*6).toFixed(2)+'s',animationDuration:(6+Math.random()*5).toFixed(2)+'s'}}));
 }
 stage.append(wrap);
}

function mpRipple(rt,x,y){
 if(!rt.stage)return;
 const r=el('span',{class:'mp-ripple',style:{left:x/rt.p.width*100+'%',top:y/rt.p.height*100+'%'}});
 rt.stage.append(r);
 setTimeout(()=>r.remove(),480);
}

function mpLaunchMiniGame(rt,eventId){
 const ch=mpChallenges[eventId];
 if(!ch||rt.state.done[eventId])return Promise.resolve(true);
 return new Promise(resolve=>{
  const box=el('div',{class:'mp-minigame'});
  const badge=el('span',{class:'mp-badge'},'SOUVENIR EFFACÉ — DÉFI');
  const title=el('h3',{style:{margin:'2px 0 0'}},ch.title);
  const prompt=el('p',{style:{margin:'2px 0 6px'}},ch.prompt);
  box.append(badge,title,prompt);

  const done=ok=>{rt.modal.hidden=true;rt.resolvePrompt=null;resolve(ok);};
  rt.resolvePrompt=done;

  if(ch.type==='scratch'){
   const wrap=el('div',{class:'mp-scratch-wrap'});
   const reveal=el('div',{class:'mp-scratch-reveal'},el('strong',{},ch.badge),el('span',{},'Mémoire stabilisée !'));
   const canvas=el('canvas',{class:'mp-scratch-canvas'});
   const prog=el('small',{class:'muted'},'Balayez le brouillard avec la souris ou le doigt (0 %)');
   wrap.append(reveal,canvas);box.append(wrap,prog);
   requestAnimationFrame(()=>{
    canvas.width=wrap.clientWidth||520;canvas.height=wrap.clientHeight||190;
    const ctx=canvas.getContext('2d');
    ctx.fillStyle='#1f1c18';ctx.fillRect(0,0,canvas.width,canvas.height);
    ctx.fillStyle='rgba(224,169,109,0.28)';
    for(let i=0;i<70;i++)ctx.fillRect(Math.random()*canvas.width,Math.random()*canvas.height,4,2);
    ctx.fillStyle='#f5ebd4';ctx.font='600 15px system-ui,sans-serif';ctx.textAlign='center';
    ctx.fillText('✨ Frottez ici pour raviver le souvenir ✨',canvas.width/2,canvas.height/2);
    let draw=false,ticks=0,finished=false;
    const erase=e=>{
     if(finished)return;
     const r=canvas.getBoundingClientRect();
     const x=((e.clientX-r.left)/r.width)*canvas.width,y=((e.clientY-r.top)/r.height)*canvas.height;
     ctx.globalCompositeOperation='destination-out';
     ctx.beginPath();ctx.arc(x,y,28,0,Math.PI*2);ctx.fill();
     if(++ticks%5===0){
      const d=ctx.getImageData(0,0,canvas.width,canvas.height).data;let clr=0;
      for(let i=3;i<d.length;i+=64)if(d[i]===0)clr++;
      const pct=Math.min(100,Math.round((clr/(d.length/64))*100));
      prog.textContent=`Brouillard dissipé : ${pct} %`;
      if(pct>=45){finished=true;mpSfx(rt,'gain');setTimeout(()=>done(true),200);}
     }
    };
    canvas.onpointerdown=e=>{draw=true;canvas.setPointerCapture(e.pointerId);erase(e);};
    canvas.onpointermove=e=>{if(draw)erase(e);};
    canvas.onpointerup=()=>{draw=false;};
   });
  }else{
   const hint=el('p',{class:'muted',style:{margin:'2px 0'}},'Indice : '+(ch.hint||''));
   const opts=el('div',{class:'dialogue-choices'});
   ch.options.forEach((txt,idx)=>{
    opts.append(button(txt,()=>{
     if(idx===ch.answer){mpSfx(rt,'gain');done(true);}
     else{mpSfx(rt,'error');hint.textContent='Pas tout à fait — '+(ch.hint||'réessayez !');}
    }));
   });
   box.append(opts,hint);
  }

  rt.panel.replaceChildren(
   el('div',{class:'dialogue-body'},
    box,
    el('div',{class:'dialogue-choices'},
     button('Passer (mode lecture directe)',()=>done(true)),
     button('Annuler',()=>done(false))
    )
   )
  );
  rt.modal.hidden=false;
 });
}

function mpWalkRaf(rt,segments){
 const s=rt.scene(),t=++rt.token,actor=get(rt.p,'actors',rt.p.player),img=rt.actor?.firstChild;
 let segIdx=0,segStart=performance.now();
 let cur={x:rt.state.x??s.spawnX,y:rt.state.y??s.spawnY??s.ground};
 rt.actor?.classList.add('is-walking');
 return new Promise(resolve=>{
  const step=now=>{
   if(rt.closed||t!==rt.token){
    rt.actor?.classList.remove('is-walking');
    if(img&&actor&&t===rt.token)img.src=asset(rt.p,actor.sprite);
    resolve(false);return;
   }
   while(segIdx<segments.length){
    const q=segments[segIdx];
    const dist=Math.hypot(q.x-cur.x,q.y-cur.y);
    const dur=Math.max(16,dist/Math.max(1,rt.p.speed)*1000);
    const f=Math.min(1,(now-segStart)/dur);
    rt.state.x=cur.x+(q.x-cur.x)*f;
    rt.state.y=cur.y+(q.y-cur.y)*f;
    if(rt.actor){
     rt.actor.style.transition='none';
     rt.actor.style.left=rt.state.x/rt.p.width*100+'%';
     rt.actor.style.top=rt.state.y/rt.p.height*100+'%';
     rt.actor.style.height=rt.actorScale(s,rt.state.y)*s.actorHeight/rt.p.height*100+'%';
     if(img){
      if(Math.abs(q.x-cur.x)>0.5)img.style.transform=`scaleX(${q.x>=cur.x?1:-1})`;
      if(actor?.frames?.length)img.src=asset(rt.p,actor.frames[Math.floor(now/1000*(actor.fps||8))%actor.frames.length]);
     }
    }
    rt.mpUpdateNearest?.();
    if(f>=1){cur=q;segIdx++;segStart=now;}else break;
   }
   if(segIdx>=segments.length){
    rt.actor?.classList.remove('is-walking');
    if(img&&actor&&t===rt.token)img.src=asset(rt.p,actor.sprite);
    resolve(true);return;
   }
   requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
 });
}

const mpBuildOrig=Runtime.prototype.build;
const mpRenderOrig=Runtime.prototype.render;
const mpEnterOrig=Runtime.prototype.enter;
const mpInteractOrig=Runtime.prototype.interact;
const mpRunEventOrig=Runtime.prototype.runEvent;
const mpCommandOrig=Runtime.prototype.command;
const mpPromptOrig=Runtime.prototype.prompt;
const mpDestroyOrig=Runtime.prototype.destroy;
const mpSelectItemOrig=Runtime.prototype.selectItem;
const mpRenderItemsOrig=Runtime.prototype.renderItems;

Runtime.prototype.build=function(){
 this.mpMuted=localStorage.getItem('horizon-mp-muted')==='1';
 this.state.visited??={[this.p.start]:true};
 mpBuildOrig.call(this);
 this.root.classList.add('mp-museum');

 // Crisp short brand in the museum topbar
 if(this.p.title?.includes('Horizon'))this.title.textContent='HORIZON 2046';

 const top=this.root.querySelector('.game-top');
 if(top){
  this.mpMissionPill=el('span',{class:'mp-mission-pill'},'✨ 0 / 12');
  this.mpMuteBtn=button(this.mpMuted?'🔇':'🔊',()=>{this.mpMuted=!this.mpMuted;localStorage.setItem('horizon-mp-muted',this.mpMuted?'1':'0');this.audio.muted=this.mpMuted;this.mpMuteBtn.textContent=this.mpMuted?'🔇':'🔊';mpSfx(this);},'mp-icon-btn');
  this.mpMuteBtn.title='Son';
  top.replaceChildren(
   el('div',{class:'mp-brand-wrap'},this.title,this.location,this.mpMissionPill),
   el('div',{class:'mp-actions'},
    button('🗺 Plan',()=>this.mpOpenMap(),'mp-pill'),
    button('💡 Guide',()=>this.mpOpenGuide(),'mp-pill'),
    button('📖 Carnet',()=>this.mpOpenJournal(),'mp-pill'),
    this.mpMuteBtn,
    button('⚙',()=>this.mpOpenMenu(),'mp-icon-btn'),
    this.published?null:button(this.test?'Retour Studio':'Studio',()=>this.onExit(),'mp-pill mp-studio-btn')
   )
  );
 }

 const view=this.root.querySelector('.game-view');
 this.mpProx=el('div',{class:'mp-prox',hidden:true});
 view?.append(this.mpProx);

 this.mpKeys=new Set();
 this.mpOnKeyDown=e=>{
  if(e.key==='Escape'&&!this.modal.hidden&&this.resolvePrompt){
   const btns=this.panel.querySelectorAll('.dialogue-choices button');
   (btns[btns.length-1]||btns[0])?.click();
   return;
  }
  if(/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)||this.mpTitleOpen)return;
  const k=e.key.toLowerCase();
  if(['arrowleft','arrowright','arrowup','arrowdown','q','d','z','s','a','w'].includes(k)){
   this.mpKeys.add(k);
   if(['arrowleft','arrowright','arrowup','arrowdown'].includes(k))e.preventDefault();
  }
  if((k==='e'||k===' ')&&!this.busy&&this.modal.hidden&&this.mpNearest){
   e.preventDefault();
   this.interact(this.mpNearest);
  }
 };
 this.mpOnKeyUp=e=>{this.mpKeys.delete(e.key.toLowerCase());};
 window.addEventListener('keydown',this.mpOnKeyDown);
 window.addEventListener('keyup',this.mpOnKeyUp);

 let lastT=performance.now();
 this.mpLoop=requestAnimationFrame(function tick(now){
  if(this.closed)return;
  const dt=Math.min(0.05,(now-lastT)/1000);lastT=now;
  this.mpTickKeys(dt);
  this.mpLoop=requestAnimationFrame(tick.bind(this));
 }.bind(this));

 if(!this.test&&!this.mpTitleShown&&this.p.title?.includes('Horizon')){
  this.mpTitleShown=true;
  this.mpShowTitle();
 }
};

Runtime.prototype.walk=function(x,y){
 const s=this.scene();
 if(s.walkMesh?.outer?.length>=3)return this.walkPolygon(x,y);
 mpRipple(this,x,s.ground);
 mpSfx(this,'step');
 const tx=clamp(x,s.walkMin??0,s.walkMax??this.p.width);
 return mpWalkRaf(this,[{x:tx,y:s.ground}]);
};

Runtime.prototype.walkPolygon=function(x,y){
 const s=this.scene(),mesh=s.walkMesh,from={x:this.state.x??s.spawnX,y:this.state.y??s.spawnY??s.ground};
 const goal={x,y:y??s.ground};
 const path=findPath(from,goal,mesh,mesh.spacing);
 if(!path.length){mpSfx(this,'error');this.setNotice('Ce chemin est inaccessible.');return Promise.resolve(false);}
 mpRipple(this,goal.x,goal.y);
 mpSfx(this,'step');
 return mpWalkRaf(this,path);
};

Runtime.prototype.mpTickKeys=function(dt){
 if(this.busy||!this.modal.hidden||this.mpTitleOpen||!this.mpKeys?.size)return;
 const s=this.scene();if(!s)return;
 let dx=0,dy=0;
 if(this.mpKeys.has('arrowleft')||this.mpKeys.has('q')||this.mpKeys.has('a'))dx-=1;
 if(this.mpKeys.has('arrowright')||this.mpKeys.has('d'))dx+=1;
 if(this.mpKeys.has('arrowup')||this.mpKeys.has('z')||this.mpKeys.has('w'))dy-=1;
 if(this.mpKeys.has('arrowdown')||this.mpKeys.has('s'))dy+=1;
 if(!dx&&!dy){this.actor?.classList.remove('is-walking');return;}
 const len=Math.hypot(dx,dy);dx/=len;dy/=len;
 const spd=(this.p.speed||350)*dt;
 const curX=this.state.x??s.spawnX,curY=this.state.y??s.ground;
 const nx=clamp(curX+dx*spd,s.walkMin??40,s.walkMax??this.p.width-40);
 const ny=s.walkMesh?.outer?.length>=3?curY+dy*spd*0.65:curY;
 if(!s.walkMesh?.outer?.length||walkable({x:nx,y:ny},s.walkMesh)){this.state.x=nx;this.state.y=ny;}
 else if(s.walkMesh?.outer?.length>=3&&walkable({x:nx,y:curY},s.walkMesh)){this.state.x=nx;}
 else if(s.walkMesh?.outer?.length>=3&&walkable({x:curX,y:ny},s.walkMesh)){this.state.y=ny;}
 if(this.actor){
  this.actor.classList.add('is-walking');
  this.actor.style.transition='none';
  this.actor.style.left=this.state.x/this.p.width*100+'%';
  this.actor.style.top=this.state.y/this.p.height*100+'%';
  this.actor.style.height=this.actorScale(s,this.state.y)*s.actorHeight/this.p.height*100+'%';
  const img=this.actor.firstChild;
  if(img){
   if(dx!==0)img.style.transform=`scaleX(${dx>0?1:-1})`;
   const a=get(this.p,'actors',this.p.player);
   if(a?.frames?.length)img.src=asset(this.p,a.frames[Math.floor(performance.now()/1000*(a.fps||8))%a.frames.length]);
  }
 }
 this.mpUpdateNearest();
};

Runtime.prototype.mpUpdateNearest=function(){
 const s=this.scene();if(!s||!this.mpProx)return;
 const x=this.state.x??s.spawnX,y=this.state.y??s.ground;
 const list=[...s.layers,...s.spots].filter(z=>!this.state.hidden[s.id+'/'+z.id]&&this.allowed(z.conditions)&&(z.event||z.look||z.use?.length)&&z.id!=='spot-banner-20');
 let best=null,bestD=135;
 for(const z of list){
  const cx=z.walkX??(z.x+z.w/2),cy=z.walkY??s.ground;
  const d=Math.hypot(cx-x,cy-y);
  if(d<bestD){bestD=d;best=z;}
 }
 this.mpNearest=best;
 if(best&&!this.busy&&this.modal.hidden){
  this.mpProx.hidden=false;
  this.mpProx.textContent=`[E] ${best.name}`;
 }else{
  this.mpProx.hidden=true;
 }
};

Runtime.prototype.renderItems=function(){
 if(!this.p.title?.includes('Horizon')){mpRenderItemsOrig.call(this);return;}
 this.inventory.replaceChildren();
 const usable=this.p.items.filter(i=>!i.id.startsWith('fragment-')&&(this.state.items[i.id]||0)>0);
 const fr=this.state.vars.fragments??0;
 const fragPill=button(`✨ ${fr} / 12 souvenirs`,()=>this.mpOpenJournal(),'mp-frag-chip');
 fragPill.title='Ouvrir le Carnet de voyage';
 this.inventory.append(fragPill);
 if(usable.length){
  this.inventory.append(el('span',{class:'inventory-title'},'OBJETS'));
  for(const i of usable){
   const b=button('',()=>this.selectItem(i.id),this.selected===i.id?'chosen':'');
   if(asset(this.p,i.icon))b.append(el('img',{src:asset(this.p,i.icon),alt:''}));
   b.append(i.name);
   b.title=i.description;
   this.inventory.append(b);
  }
  if(this.selected)this.inventory.append(button('Annuler',()=>{this.selected='';this.renderItems();}));
 }
};

Runtime.prototype.render=function(){
 mpRenderOrig.call(this);
 const s=this.scene();if(!s||this.closed)return;
 for(const z of s.layers){
  const node=[...this.stage.querySelectorAll('[data-runtime-layer]')].find(n=>n.dataset.runtimeLayer===z.id);
  if(!node)continue;
  const faded=!!(z.fadeUntil&&!this.state.done[z.fadeUntil]);
  const done=!!((z.fadeUntil&&this.state.done[z.fadeUntil])||(z.event&&get(this.p,'events',z.event)?.once&&this.state.done[z.event]));
  node.classList.toggle('memory-faded',faded);
  node.classList.toggle('is-done',done);
  if(faded)node.style.opacity='0.54';
  const lbl=node.querySelector('.layer-label');
  if(lbl)lbl.textContent=done?`✓ ${z.name}`:z.name;
 }
 // Keep top banner spot clean without dangling text label
 const bannerSpot=this.stage.querySelector('[aria-label="Fronton 2006–2046"]');
 if(bannerSpot)bannerSpot.textContent='';

 if(this.actor&&!this.actor.querySelector('.mp-shadow'))this.actor.append(el('span',{class:'mp-shadow','aria-hidden':'true'}));
 if(!this.stage.querySelector('.mp-dust'))mpSpawnDust(this.stage);
 if(this.mpMissionPill){
  const fr=this.state.vars.fragments;
  this.mpMissionPill.textContent=fr!==undefined?`✨ ${fr} / 12`:s.name;
 }
 this.mpUpdateNearest();
};

Runtime.prototype.enter=function(id,run=true){
 (this.state.visited??={})[id]=true;
 if(this.stage){this.stage.classList.remove('mp-scene-fade');void this.stage.offsetWidth;this.stage.classList.add('mp-scene-fade');}
 mpSfx(this,'step');
 return mpEnterOrig.call(this,id,run);
};

Runtime.prototype.selectItem=function(id){
 const had=this.selected;
 mpSelectItemOrig.call(this,id);
 if(had&&had!==id)mpSfx(this,'combo');else mpSfx(this,'tap');
};

Runtime.prototype.interact=function(z,look=false){
 mpSfx(this,'tap');
 return mpInteractOrig.call(this,z,look);
};

Runtime.prototype.runEvent=async function(id,depth=0){
 if(id?.startsWith('restore-')&&!this.state.done[id]&&mpChallenges[id]){
  const ok=await mpLaunchMiniGame(this,id);
  if(!ok){this.setNotice('Restauration annulée.');return;}
 }
 return mpRunEventOrig.call(this,id,depth);
};

Runtime.prototype.command=async function(c,depth){
 if(c.op==='give')mpSfx(this,'gain');
 else if(c.op==='timeline')mpSfx(this,'glitch');
 else if(c.op==='end')mpSfx(this,'end');
 const res=await mpCommandOrig.call(this,c,depth);
 if(c.op==='input'&&c.target==='capsule'&&this.state.vars.capsule){
  mpPostCapsule(this.state.vars.capsule,Number(this.state.vars.fragments)||0);
 }
 return res;
};

Runtime.prototype.prompt=function(text,choices,opts={}){
 mpSfx(this,'open');
 const pr=mpPromptOrig.call(this,text,choices,opts);
 const body=this.panel.querySelector('.dialogue-body');
 if(body&&text){
  const h3=body.querySelector('h3');
  const listen=button('🔊 Écouter',()=>mpSpeak((opts.speaker?opts.speaker+'. ':'')+text),'mp-tts-btn');
  const head=el('div',{class:'mp-dlg-header'},h3||el('span'),listen);
  body.prepend(head);
 }
 return pr;
};

Runtime.prototype.mpShowTitle=function(){
 this.mpTitleOpen=true;
 const view=this.root.querySelector('.game-view');if(!view)return;
 const inp=el('input',{type:'text',maxlength:100,placeholder:'Tapez n’importe quoi… (ex : des villes solaires volantes)'});
 const enterMuseum=()=>{
  const val=inp.value.trim()||'n’importe quoi';
  this.state.vars.prompt_ia=val;
  this.state.journal.push(`Prompt saisi dans l’obscure IA : « ${val} » — Saut en 2046.`);
  mpSfx(this,'glitch');
  ov.classList.add('is-leaving');
  setTimeout(()=>{ov.remove();this.mpTitleOpen=false;this.playTimeline?.('intro-fade');this.setNotice(`Saut temporel depuis « ${val} » — Explorez les galeries et restaurez les 12 souvenirs !`);},340);
 };
 const chips=[['🌊 Océans propres','des océans nettoyés par bio-filtration'],['🔧 Ville réparable','une ville où tout se répare librement'],['🌙 20e Nuit de l’Info','coder toute une nuit pour changer 2046']];
 const ov=el('div',{class:'mp-title-overlay'},
  el('div',{class:'mp-title-card'},
   el('span',{class:'mp-badge'},'LA NUIT DE L’INFO 2026 · 20e ÉDITION'),
   el('h1',{},'HORIZON ',el('span',{},'2046')),
   el('p',{class:'mp-title-lead'},'En saisissant n’importe quoi dans une obscure IA, vous avez entrevu 2046. Revenu en 2026 dans ce musée 2D, vos souvenirs s’effacent déjà : explorez les salles, restaurez les 12 tableaux voilés et résolvez l’énigme du Prototype.'),
   el('div',{class:'mp-ia-box'},
    el('label',{},el('span',{},'TERMINAL OBSCURE-IA // 2026'),inp),
    el('div',{class:'mp-chips'},...chips.map(([lbl,val])=>button(lbl,()=>{inp.value=val;mpSfx(this);})))
   ),
   el('div',{class:'mp-title-actions'},
    button('⚡ Projeter 2046 & Entrer',enterMuseum,'mp-start-btn'),
    button('Passer l’intro',()=>{ov.remove();this.mpTitleOpen=false;})
   ),
   el('small',{class:'muted'},'Contrôles : Clic sur le sol / œuvres, ou Clavier (ZQSD / Flèches + E pour interagir).')
  )
 );
 inp.addEventListener('keydown',e=>{if(e.key==='Enter')enterMuseum();});
 view.append(ov);
 inp.focus();
};

Runtime.prototype.mpOpenMap=async function(){
 if(this.busy)return;this.busy=true;
 const grid=el('div',{class:'mp-map-grid'},...this.p.scenes.map(sc=>{
  const cur=sc.id===this.state.scene,seen=!!this.state.visited?.[sc.id];
  const todo=sc.layers.filter(l=>l.fadeUntil&&!this.state.done[l.fadeUntil]).length;
  const total=sc.layers.filter(l=>l.fadeUntil).length;
  const bg=asset(this.p,sc.background);
  return el('button',{type:'button',class:'mp-map-card'+(cur?' is-current':''),onclick:()=>{this.resolvePrompt?.(sc.id);}},
   el('div',{class:'mp-map-thumb',style:{backgroundImage:bg?`url("${bg}")`:'none'}}),
   el('strong',{},sc.name),
   el('small',{},(cur?'Position actuelle':seen?'Explorée ✓':'À découvrir')+(total?` · ${total-todo}/${total}`:''))
  );
 }));
 const target=await this.prompt('Cliquez sur une salle pour vous y déplacer directement.',[['Fermer',null]],{speaker:'PLAN DU MUSÉE',extra:grid});
 this.busy=false;
 if(target&&target!==this.state.scene)this.enter(target);
};

Runtime.prototype.mpOpenGuide=async function(){
 if(this.busy)return;this.busy=true;
 const fr=Number(this.state.vars.fragments)||0;
 const pending=this.p.scenes.map(sc=>{
  const todo=sc.layers.filter(l=>l.fadeUntil&&!this.state.done[l.fadeUntil]).map(l=>l.name);
  return todo.length?`${sc.name} : ${todo.join(', ')}`:null;
 }).filter(Boolean);
 let text='🎯 COMMENT JOUER :\nExplorez les 4 galeries et restaurez les 12 tableaux voilés (via un mini-défi rapide), puis rendez-vous à l’Atelier !\n\n';
 if(pending.length)text+=`Il reste ${12-Math.min(12,fr)} souvenir(s) à restaurer :\n• ${pending.join('\n• ')}`;
 else if(!this.state.done['unlock-proto'])text+='Bravo, les 12 souvenirs sont restaurés !\nÉnigme bonus : ramassez la Lentille (Comprendre) et la Cellule solaire (Préserver), combinez-les dans l’inventaire, puis utilisez le Projecteur sur le Prototype scellé du Cabinet Éphémère (porte centrale de l’Atelier).';
 else if(!this.state.vars.capsule)text+='Dernière étape : passez le Quiz et écrivez votre Capsule temporelle dans l’Atelier, puis parlez à l’Archiviste dans le Vestibule !';
 else text+='Tout est complet ! Parlez à l’Archiviste dans le Vestibule pour voir la conclusion.';
 await this.prompt(text,[['Compris !',null]],{speaker:'GUIDE & OBJECTIF',portrait:asset(this.p,'curator-portrait')});
 this.busy=false;
};

Runtime.prototype.mpOpenJournal=async function(){
 if(this.busy)return;this.busy=true;
 const box=el('div',{class:'mp-journal'});
 box.append(el('div',{class:'mp-stats'},
  el('span',{class:'mp-stat'},`Souvenirs : ${this.state.vars.fragments??0} / 12`),
  el('span',{class:'mp-stat'},`Quiz : ${this.state.vars.score??0} / 5`),
  el('span',{class:'mp-stat'},`Salles : ${Object.keys(this.state.visited||{}).length} / ${this.p.scenes.length}`)
 ));
 if(this.state.vars.capsule){
  box.append(el('div',{class:'mp-postcard'},
   el('strong',{},'Capsule temporelle 2046'),
   el('p',{},`« ${this.state.vars.capsule} »`),
   button('🖼 Télécharger la carte postale (PNG)',()=>mpDownloadPostcard(this))
  ));
 }
 const wallBtn=button('🌍 Mur des capsules visiteurs',async()=>{
  let rows=[];
  try{const r=await fetch(new URL('capsules.php',document.baseURI),{cache:'no-store'});if(r.ok){const d=await r.json();if(Array.isArray(d.capsules))rows=d.capsules;}}catch{}
  if(!rows.length){try{rows=JSON.parse(localStorage.getItem('horizon-capsules')||'[]');}catch{}}
  const w=rows.length?el('div',{class:'mp-wall'},...rows.map(c=>el('div',{class:'mp-wall-item'},el('p',{},`« ${c.text} »`),el('small',{},`${c.date||'2026'} · ${c.fragments??0}/12 souvenirs`)))):el('p',{class:'muted'},'Aucune capsule déposée pour l’instant. Écrivez la vôtre dans l’Atelier !');
  box.replaceWith(w);
 });
 box.append(wallBtn);
 if(this.state.journal.length)box.append(el('ul',{class:'mp-journal-list'},...this.state.journal.map(x=>el('li',{},x))));
 else box.append(el('p',{class:'muted'},'Aucune note encore. Examinez un tableau pour commencer !'));
 await this.prompt('',[['Fermer',null]],{speaker:'CARNET DE VOYAGE',extra:box});
 this.busy=false;
};

Runtime.prototype.mpOpenMenu=async function(){
 if(this.busy)return;this.busy=true;
 const box=el('div',{class:'mp-menu-grid'},
  button(`🏷 Étiquettes : ${this.labels?'ON':'OFF'}`,()=>{this.labels=!this.labels;this.resolvePrompt?.('labels');}),
  button('♿ Accessibilité & Voix',()=>{this.resolvePrompt?.('a11y');}),
  button('💾 Sauvegarder',()=>{this.resolvePrompt?.('save');}),
  button('📂 Charger',()=>{this.resolvePrompt?.('load');}),
  button('⛶ Plein écran',()=>{this.resolvePrompt?.('fs');}),
  button('🔄 Recommencer',()=>{this.resolvePrompt?.('reset');},'danger')
 );
 const act=await this.prompt('Paramètres et options du musée.',[['Fermer',null]],{speaker:'OPTIONS',extra:box});
 this.busy=false;
 if(act==='labels')this.render();
 else if(act==='a11y')this.access12?.();
 else if(act==='save')this.slots(false);
 else if(act==='load')this.slots(true);
 else if(act==='fs'){if(document.fullscreenElement)document.exitFullscreen();else this.root.requestFullscreen?.().catch(()=>{});}
 else if(act==='reset'&&confirm('Recommencer la visite depuis le début ?'))this.reset();
};

Runtime.prototype.destroy=function(){
 cancelAnimationFrame(this.mpLoop);
 window.removeEventListener('keydown',this.mpOnKeyDown);
 window.removeEventListener('keyup',this.mpOnKeyUp);
 window.speechSynthesis?.cancel?.();
 this.mpCtx?.close?.().catch(()=>{});
 mpDestroyOrig.call(this);
};
