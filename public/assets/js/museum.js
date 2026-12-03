import { $, load, save } from './storage.js';

const normalize = text => text.toLocaleLowerCase('fr').normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '').trim();

export function initMuseum() {
    const archives = [...document.querySelectorAll('[data-archive]')];
    const ids = archives.map(row => row.dataset.archive);
    const details = new Map([...document.querySelectorAll('template[data-detail]')]
        .map(template => [template.dataset.detail, template]));
    const saved = load('restored', []);
    const restored = new Set(Array.isArray(saved) ? saved.filter(id => ids.includes(id)) : []);
    let era = 'all';
    let onlyUnseen = false;
    let filtered = [...ids];
    let active = 0;
    let tour = [...ids];
    let guided = false;

    function render() {
        const q = normalize($('search').value);
        const room = $('roomFilter').value;
        filtered = [];

        for (const row of archives) {
            const id = row.dataset.archive;
            const seen = restored.has(id);
            const matches = (room === 'all' || row.dataset.room === room)
                && (era === 'all' || row.dataset.eraType === era)
                && (!onlyUnseen || !seen)
                && normalize(row.dataset.search).includes(q);
            row.hidden = !matches;
            if (matches) filtered.push(id);
            row.querySelector('[data-restored-label]').textContent = seen ? '✓ Restaurée' : 'Fragment à découvrir';
            const button = row.querySelector('[data-id]');
            button.setAttribute('aria-label', button.dataset.label + (seen ? ', restaurée' : ''));
        }

        $('emptyArchives').hidden = filtered.length !== 0;
        const plural = filtered.length !== 1 ? 's' : '';
        $('count').textContent = `${filtered.length} archive${plural} affichée${plural}`;
        $('progress').value = restored.size;
        $('progressText').textContent = `${restored.size}/${ids.length} archives`;
        document.dispatchEvent(new CustomEvent('museum:progress', {detail: [...restored]}));
    }

    function setEra(value) {
        era = value;
        document.querySelectorAll('[data-era]').forEach(button => {
            button.setAttribute('aria-pressed', String(button.dataset.era === era));
        });
    }

    function showArchive() {
        const id = tour[active];
        const template = details.get(id);
        if (!template) return;
        $('detailLabel').textContent = `${guided ? 'Visite guidée · ' : ''}${active + 1}/${tour.length} · ${template.dataset.roomName} · ${template.dataset.year}`;
        $('detailBody').replaceChildren(template.content.cloneNode(true));
        const seen = restored.has(id);
        $('restore').textContent = seen ? '✓ Fragment restauré' : 'Restaurer ce fragment';
        $('restore').setAttribute('aria-pressed', String(seen));
        $('prev').disabled = active === 0;
        $('next').textContent = active === tour.length - 1 ? 'Terminer la visite' : 'Suivant →';
        $('detail').scrollTop = 0;
    }

    function openArchive(id, list, isGuided = false) {
        if (!details.has(id)) return;
        guided = isGuided;
        tour = list;
        active = Math.max(0, list.indexOf(id));
        showArchive();
        if (!$('detail').open) $('detail').showModal();
        $('closeDetail').focus();
    }

    document.querySelectorAll('[data-era]').forEach(button => {
        button.addEventListener('click', () => { setEra(button.dataset.era); render(); });
    });
    $('search').addEventListener('input', render);
    $('roomFilter').addEventListener('change', render);
    $('unseen').addEventListener('click', () => {
        onlyUnseen = !onlyUnseen;
        $('unseen').setAttribute('aria-pressed', String(onlyUnseen));
        render();
    });
    $('grid').addEventListener('click', event => {
        const button = event.target.closest('[data-id]');
        if (button) openArchive(button.dataset.id, [...filtered]);
    });
    $('startTour').addEventListener('click', () => openArchive(ids[0], [...ids], true));
    $('closeDetail').addEventListener('click', () => $('detail').close());
    $('prev').addEventListener('click', () => {
        if (active > 0) { active--; showArchive(); }
    });
    $('next').addEventListener('click', () => {
        if (active < tour.length - 1) { active++; showArchive(); }
        else {
            $('detail').close();
            if (guided) document.dispatchEvent(new Event('museum:workshop')); 
        }
    });
    $('restore').addEventListener('click', () => {
        restored.add(tour[active]);
        save('restored', [...restored]);
        showArchive();
        render();
    });

    render();
    return {
        open(id, list = [id]) { openArchive(id, list); },
        restored() { return [...restored]; },
        reset() {
            restored.clear();
            save('restored', []);
            render();
        },
    };
}
