import { $, load, save } from './storage.js';
import { renderProject } from './project.js';

export function initGame(museum, project) {
    renderProject(project);
    let scenes = new Map([...document.querySelectorAll('[data-scene]')].map(el => [el.dataset.scene, el]));
    const archives = [...document.querySelectorAll('[data-archive]')];
    const map = $('mapDialog');
    const history = [];
    let current = 'hall';
    let restored = new Set(museum.restored());
    let lastInteraction = null;
    let position = 50;
    let walkTimer = null;
    let walkToken = 0;
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
    const actor = () => scenes.get(current).querySelector('.actor');
    function stopWalking() {
        walkToken++; clearTimeout(walkTimer); walkTimer = null;
        actor().classList.remove('walking');
    }
    function walkTo(x, then = () => {}) {
        const a = actor();
        // Sample current interpolated position so a new click can interrupt a walk.
        const sceneBox = scenes.get(current).getBoundingClientRect();
        const actorBox = a.getBoundingClientRect();
        const actual = sceneBox.width ? (actorBox.left + actorBox.width/2 - sceneBox.left)/sceneBox.width*100 : position;
        stopWalking();
        x = Math.max(5, Math.min(95, x));
        const ms = reduced.matches ? 0 : Math.min(1250, Math.round(Math.abs(x-actual)*18));
        a.style.setProperty('--walk-time', '0ms');
        a.style.setProperty('--actor-x', `${actual}%`);
        a.getBoundingClientRect();
        a.style.setProperty('--walk-time', `${ms}ms`);
        a.style.setProperty('--facing', x >= actual ? '1' : '-1');
        a.style.setProperty('--actor-x', `${x}%`);
        position = x;
        const token = walkToken;
        if (ms > 70) a.classList.add('walking');
        walkTimer = setTimeout(() => {
            if (token !== walkToken) return;
            a.classList.remove('walking'); walkTimer=null; then();
        }, ms);
    }
    function dialogue(speaker, line, choices = []) {
        $('storySpeaker').textContent = speaker === 'curator' ? 'L’ARCHIVISTE' : speaker === 'narrator' ? 'LA VOIX' : 'VOUS';
        $('storyPortrait').className = 'portrait '+speaker;
        $('storyLine').textContent = line;
        const list = $('storyChoices'); list.replaceChildren();
        for (const [label, action] of choices) {
            const b=document.createElement('button'); b.type='button'; b.textContent=label;
            b.addEventListener('click',action); list.append(b);
        }
    }
    const idleLines = {
        hall:'Ce musée n’a pas encore ouvert. Ou peut-être a-t-il déjà fermé, dans vingt ans.',
        science:'Des traces sur du papier. De minuscules traces, et tout un univers derrière elles.',
        health:'Je me souviens de ces objets. Pas de tous les gens qui leur doivent la vie.',
        planet:'La Terre ne nous a jamais appartenu. Nous avions seulement oublié de le remarquer.',
        people:'Des livres, des inventions, des mains tendues. Rien de cela n’a été construit seul.',
        atelier:'Une dernière page blanche. Cette fois, c’est à moi de choisir quoi y écrire.'
    };
    const idle = () => dialogue('narrator', scenes.get(current).dataset.narration || idleLines[current] || scenes.get(current).dataset.description || 'Une nouvelle salle s’ouvre devant vous.');
    function curatorTalk() {
        dialogue('curator', restored.size === archives.length ? 'Vous avez retrouvé toutes les archives. Le futur est à nouveau lisible. Que ferez-vous de ce souvenir ?' : 'Vous voilà enfin. Ce musée contient ce que vous avez vu en 2046. Mais douze souvenirs se sont égarés.', [
            ['Pourquoi moi ?', () => dialogue('curator','Vous êtes le seul visiteur à être revenu de 2046. Il faut distinguer les réussites qui existent déjà de celles que nous pouvons encore construire.', [['Je comprends.',curatorTalk]])],
            ['Comment récupérer les souvenirs ?', () => dialogue('curator','Approchez-vous des tableaux, examinez les fiches et restaurez les fragments. Les dates futures sont des possibilités, pas des certitudes.', [['Où sont les salles ?',()=>{$('gameMap').click();idle();}],['Merci.',idle]])],
            ['Je préfère explorer seul.',idle]
        ]);
    }
    const spots = () => [...scenes.get(current).querySelectorAll('[data-spot]')];
    const roomArchives = id => [...new Set([...scenes.get(id).querySelectorAll('[data-spot=archive]')].map(a=>a.dataset.target))];
    const complete = id => restored.has(id);
    const announce = text => { $('sceneFeedback').textContent = text; };

    function setView(view) {
        document.body.classList.toggle('play-mode', view === 'game');
        document.body.classList.toggle('workshop-mode', view === 'workshop');
        $('exploration').hidden = view !== 'game';
        $('gameGuide').open = false;
        $('catalogView').hidden = view !== 'catalog';
        $('workshopView').hidden = view !== 'workshop';
        $('navExplore').setAttribute('aria-current', view === 'game' ? 'page' : 'false');
        $('navCatalog').setAttribute('aria-current', view === 'catalog' ? 'page' : 'false');
        $('navWorkshop').setAttribute('aria-current', view === 'workshop' || (view === 'game' && current === 'atelier') ? 'page' : 'false');
    }
    function updateProgress() {
        $('gameProgress').textContent = `${restored.size} / ${archives.length}`;
        document.querySelectorAll('[data-memory]').forEach(el => el.classList.toggle('collected', complete(el.dataset.memory)));
        document.querySelectorAll('[data-spot="archive"]').forEach(el => {
            const done = complete(el.dataset.target);
            el.classList.toggle('is-restored', done);
            el.querySelector('.spot-state').textContent = done ? '✓' : '+';
            el.setAttribute('aria-label', `Examiner : ${el.dataset.label}${done ? ', fragment restauré' : ''}`);
        });
        document.querySelectorAll('[data-map]').forEach(el => {
            const id = el.dataset.map;
            const ids = roomArchives(id);
            el.querySelector('small').textContent = ids.length ? `${ids.filter(complete).length}/${ids.length} fragments` : id === 'hall' ? 'Entrée' : id === 'atelier' ? 'Quiz et capsule' : 'Exploration';
            el.classList.toggle('current', id === current);
            if (id === current) el.setAttribute('aria-current', 'location'); else el.removeAttribute('aria-current');
        });
        $('missionText').textContent = restored.size === archives.length
            ? 'Mémoire reconstituée ! Rendez-vous à l’atelier pour transmettre votre vision de 2046.'
            : `Il vous reste ${archives.length - restored.size} fragments à restaurer.`;
        renderInteractions();
    }
    function renderInteractions() {
        const list = $('interactionList');
        list.replaceChildren();
        for (const spot of spots()) {
            const li = document.createElement('li');
            const b = document.createElement('button');
            b.type = 'button';
            const type = document.createElement('span');
            type.className = 'interaction-type';
            type.textContent = spot.dataset.spot === 'door' ? 'PORTE' : spot.dataset.spot === 'archive' ? (complete(spot.dataset.target) ? 'RESTAURÉ' : 'OBJET') : spot.dataset.spot === 'npc' || spot.dataset.spot === 'dialogue' ? 'PARLER' : 'ATELIER';
            const label = document.createElement('span');
            label.textContent = spot.dataset.label;
            b.append(type, label);
            b.addEventListener('click', () => activate(spot));
            li.append(b); list.append(li);
        }
    }
    function enter(id, { remember = true, focus = true } = {}) {
        if (!scenes.has(id)) return;
        if (remember && current !== id) history.push(current);
        stopWalking();
        current = id;
        scenes.forEach((el, key) => { el.hidden = key !== id; el.querySelectorAll('.is-hinted').forEach(b => b.classList.remove('is-hinted')); });
        const scene = scenes.get(id);
        position = Number(scene.dataset.spawn || (id === 'hall' ? 45 : 12));
        actor().style.setProperty('--walk-time','0ms'); actor().style.setProperty('--actor-x',`${position}%`);
        actor().style.setProperty('--facing','1');
        idle();
        if (id === 'hall' && !scene.dataset.narration && spots().some(b=>b.dataset.spot==='npc') && !load('story-intro', false)) { dialogue('traveler','Il y avait une lumière blanche. Puis le silence. Où suis-je ?', [['Parler à la personne au fond de la salle.',()=>activate(spots().find(b=>b.dataset.spot==='npc'))],['Explorer le musée.',()=>{save('story-intro',true);idle();}]]); }
        $('locationTitle').textContent = scene.dataset.name;
        $('locationDescription').textContent = scene.dataset.description;
        $('sceneRef').textContent = `PLAN ${scene.dataset.number} / ${String(scenes.size-1).padStart(2,'0')}`;
        $('roomCounter').textContent = `${scene.dataset.number} / ${String(scenes.size-1).padStart(2,'0')}`;
        $('gameBack').disabled = history.length === 0;
        save('game-room', id);
        setView('game'); updateProgress();
        announce(id === 'hall' ? 'Choisissez une porte.' : id === 'atelier' ? 'Approchez-vous d’un poste de travail.' : 'Examinez les objets de la galerie.');
        if (focus) {
            $('locationTitle').focus({preventScroll:true});
            const top = $('exploration').getBoundingClientRect().top;
            if (top < 0 || top > window.innerHeight / 2) $('exploration').scrollIntoView({block:'start'});
        }
    }
    function openWorkshop(activity) {
        if (current !== 'atelier') enter('atelier');
        setView('workshop');
        const feature = activity === 'capsule' ? document.querySelector('#atelier .capsule') : document.querySelector('#atelier .feature');
        document.querySelectorAll('#atelier .feature').forEach(el => { el.hidden = el !== feature; });
        feature.scrollIntoView({block:'start'});
        feature.querySelector('button,textarea')?.focus({preventScroll:true});
        announce('Poste de travail ouvert.');
    }
    function activate(spot) {
        if (!spot) return;
        const { spot: type, target, label, line, speaker } = spot.dataset;
        const x = parseFloat(spot.style.getPropertyValue('--x')) + parseFloat(spot.style.getPropertyValue('--w'))/2;
        dialogue('traveler', type === 'door' ? 'Voyons ce qui se trouve de l’autre côté.' : type === 'npc' ? 'Elle semble m’attendre.' : 'Qu’avons-nous ici ?');
        walkTo(x, () => {
            if (type === 'dialogue') { dialogue(speaker || 'narrator', line, [['Continuer la visite.', idle]]); announce(label); }
            else if (type === 'door') { enter(target); if(line) dialogue(speaker || 'narrator',line,[['Continuer la visite.',idle]]); }
            else if (type === 'npc') { save('story-intro',true); if(line) dialogue(speaker || 'curator',line,[['Continuer la visite.',idle]]); else curatorTalk(); }
            else if (type === 'archive') {
                lastInteraction = spot;
                const ids = spots().filter(b => b.dataset.spot === 'archive').map(b => b.dataset.target);
                dialogue(line ? speaker : 'narrator', line || `« ${label} ». ${complete(target) ? 'Ce souvenir est déjà revenu.' : 'Quelque chose vous revient. Il faut regarder de plus près.'}`, [
                    ['Examiner le tableau.', () => museum.open(target, ids)],
                    ['Continuer la visite.', idle]
                ]);
                announce(`Inspection : ${label}`);
            } else {
                dialogue(line ? speaker : 'narrator', line || (target === 'quiz' ? 'Les questions sont là pour éprouver ce dont vous vous souvenez.' : 'Un message peut traverser le temps, si quelqu’un prend la peine de l’écrire.'), [
                    [target === 'quiz' ? 'Commencer le quiz.' : 'Écrire un message.', () => openWorkshop(target)], ['Continuer la visite.', idle]
                ]);
            }
        });
    }
    $('sceneFrame').addEventListener('click', event => { const spot=event.target.closest('[data-spot]'); if(spot){activate(spot);return;} const el=event.target.closest('.walk-ground'); if(el&&event.detail){const r=el.getBoundingClientRect();idle();walkTo((event.clientX-r.left)/r.width*100);} });
    map.addEventListener('click', event => { const el=event.target.closest('[data-map]');if(el){map.close();enter(el.dataset.map);} });
    $('gameJournal').addEventListener('click',()=>{$('gameGuide').open=!$('gameGuide').open;});
    const setLabels = v=>{ $('exploration').classList.toggle('show-labels',v);$('gameLabels').setAttribute('aria-pressed',String(v));save('game-labels',v);};
    setLabels(load('game-labels',true));$('gameLabels').addEventListener('click',()=>setLabels($('gameLabels').getAttribute('aria-pressed')!=='true'));
    $('gameBack').addEventListener('click', () => { if (history.length) enter(history.pop(), {remember:false}); });
    $('gameMap').addEventListener('click', () => map.showModal());
    $('closeMap').addEventListener('click', () => map.close());
    $('navExplore').addEventListener('click', () => enter(current));
    $('navCatalog').addEventListener('click', () => { stopWalking(); setView('catalog'); $('archives').scrollIntoView(); $('search').focus({preventScroll:true}); });
    $('navWorkshop').addEventListener('click', () => enter('atelier'));
    $('homeLink').addEventListener('click', event => { event.preventDefault(); enter('hall'); });
    $('gameHint').addEventListener('click', () => {
        spots().forEach(b => b.classList.remove('is-hinted'));
        const missing = spots().find(b => b.dataset.spot === 'archive' && !complete(b.dataset.target));
        if (missing) { missing.classList.add('is-hinted'); announce(`Indice : examinez « ${missing.dataset.label} ».`); return; }
        const next = archives.find(a => !complete(a.dataset.archive));
        if (next) {
            const dest = [...scenes.keys()].find(id=>roomArchives(id).includes(next.dataset.archive));
            if(!dest){announce('Cette archive est accessible depuis l’inventaire.');return;}
            const door = spots().find(b => b.dataset.target === dest) || spots().find(b => b.dataset.target === 'hall');
            door?.classList.add('is-hinted');
            announce(`Un fragment vous attend dans la salle « ${scenes.get(dest).dataset.name} ». Utilisez le plan ou le vestibule.`);
        } else announce('Tous les fragments sont restaurés. Explorez l’atelier !');
    });
    const fullscreen = $('gameFullscreen');
    if (!document.fullscreenEnabled) fullscreen.hidden = true;
    fullscreen.addEventListener('click', async () => {
        try { if (document.fullscreenElement) await document.exitFullscreen(); else await document.documentElement.requestFullscreen(); }
        catch { announce('Le plein écran est indisponible sur ce navigateur.'); }
    });
    document.addEventListener('fullscreenchange', () => { fullscreen.textContent = document.fullscreenElement ? 'Quitter le plein écran' : 'Plein écran'; });
    document.addEventListener('museum:progress', event => { restored = new Set(event.detail); updateProgress(); if (restored.size === archives.length) dialogue('narrator','Les douze fragments sont réunis. L’avenir n’est pas écrit. Il est à vous.', [['Aller à l’atelier.',()=>enter('atelier')]]); });
    document.addEventListener('museum:workshop', () => enter('atelier'));
    $('detail').addEventListener('close', () => { if (lastInteraction && !lastInteraction.closest('[hidden]')) lastInteraction.focus(); lastInteraction = null; });
    const previous = load('game-room', 'hall');
    enter(scenes.has(previous) ? previous : 'hall', {remember:false,focus:false});
    return { current:()=>current, applyProject(p){stopWalking();renderProject(p);scenes=new Map([...document.querySelectorAll('[data-scene]')].map(el=>[el.dataset.scene,el]));history.length=0;lastInteraction=null;current=scenes.has(current)?current:'hall';enter(current,{remember:false,focus:false});}, reset() { history.length = 0; save('story-intro',false); enter('hall', {remember:false}); } };
}
