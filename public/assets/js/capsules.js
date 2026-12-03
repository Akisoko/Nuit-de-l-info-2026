import { $, load, save } from './storage.js';

export function initCapsules() {
    const stored = load('capsules', []);
    const capsules = Array.isArray(stored) ? stored.filter(value => typeof value === 'string') : [];

    function render() {
        $('capsules').replaceChildren();
        capsules.forEach((capsule, i) => {
            const li = document.createElement('li');
            const text = document.createElement('span');
            const remove = document.createElement('button');
            text.textContent = capsule;
            remove.textContent = 'Supprimer';
            remove.setAttribute('aria-label', `Supprimer la capsule ${i + 1}`);
            remove.addEventListener('click', () => {
                capsules.splice(i, 1);
                save('capsules', capsules);
                render();
            });
            li.append(text, remove);
            $('capsules').append(li);
        });
    }

    $('capsuleForm').addEventListener('submit', event => {
        event.preventDefault();
        const text = $('message').value.trim();
        if (!text) return;
        capsules.push(text);
        const ok = save('capsules', capsules);
        $('message').value = '';
        $('capsuleFeedback').textContent = ok
            ? 'Votre capsule a été scellée sur cet appareil.'
            : 'Capsule ajoutée pour cette session seulement : stockage indisponible.';
        render();
    });
    $('exportCapsules').addEventListener('click', () => {
        if (!capsules.length) {
            $('capsuleFeedback').textContent = 'Ajoutez une capsule avant de l’exporter.';
            return;
        }
        const blob = new Blob(['HORIZON 2046 — Mes capsules\n\n' + capsules.map((c, i) => `${i + 1}. ${c}`).join('\n\n')], {type: 'text/plain;charset=utf-8'});
        const url = URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url;
        link.download = 'capsules-2046.txt';
        link.click();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
    });
    render();
}
