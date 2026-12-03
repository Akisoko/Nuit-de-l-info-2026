// Keep the V2 storage keys so existing visits can be reused on the same origin.
export const $ = id => document.getElementById(id);

export function load(key, fallback) {
    try {
        return JSON.parse(localStorage.getItem('horizon-' + key)) ?? fallback;
    } catch {
        return fallback;
    }
}

export function save(key, value) {
    try {
        localStorage.setItem('horizon-' + key, JSON.stringify(value));
        return true;
    } catch {
        return false;
    }
}
