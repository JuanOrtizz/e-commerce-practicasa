const DEFAULT_IMG = '/static/productos/img/logo_default_practicasa.webp'

document.addEventListener('error', (e) => {
    if (e.target.tagName === 'IMG' && e.target.closest('.card')) {
        e.target.src = DEFAULT_IMG
    }
}, true)
