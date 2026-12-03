import { $, load, save } from './storage.js';

export function initSettings() {
    const saved = load('settings', {});
    const settings = { light: saved?.light !== false, large: saved?.large === true };

    function apply() {
        document.documentElement.classList.toggle('dark', !settings.light);
        document.documentElement.classList.toggle('large', settings.large);
        $('light').setAttribute('aria-pressed', String(settings.light));
        $('large').setAttribute('aria-pressed', String(settings.large));
        save('settings', settings);
    }

    $('access').addEventListener('click', () => $('settings').showModal());
    $('closeSettings').addEventListener('click', () => $('settings').close());
    $('light').addEventListener('click', () => { settings.light = !settings.light; apply(); });
    $('large').addEventListener('click', () => { settings.large = !settings.large; apply(); });
    apply();
}
