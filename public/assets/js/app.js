import { $, load } from './storage.js';
import { initMuseum } from './museum.js';
import { initQuiz } from './quiz.js';
import { initCapsules } from './capsules.js';
import { initGame } from './game.js';
import { initSettings } from './settings.js';

import { readDefaultProject, validateProject } from './project.js';
import { initEditor } from './editor.js';

initSettings();
const museum = initMuseum();
const quiz = initQuiz();
initCapsules();
const archiveInfo = [...document.querySelectorAll('[data-archive]')].map(el=>({id:el.dataset.archive,label:el.querySelector('[data-id]').dataset.label}));
const archiveIds=archiveInfo.map(a=>a.id);
let defaults=readDefaultProject();
try {const shared=$('editorDialog').dataset.sharedProject;if(shared)defaults=validateProject(JSON.parse(shared),archiveIds);} catch(e){console.warn('Projet serveur ignoré :',e.message);}
let initial=defaults;
try {const local=load('editor-project-v1',null);if(local)initial=validateProject(local,archiveIds);} catch(e){console.warn('Projet local ignoré :',e.message);}
const game = initGame(museum,initial);
initEditor(game,defaults,initial,archiveInfo);

$('reset').addEventListener('click', () => {
    if (confirm('Réinitialiser les archives restaurées et le quiz ? Vos capsules seront conservées.')) {
        museum.reset();
        quiz.reset();
        game.reset();
    }
});
