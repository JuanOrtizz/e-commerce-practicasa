const reducirMovimiento = window.matchMedia('(prefers-reduced-motion: reduce)')

if (!reducirMovimiento.matches) {
    let navegando = false

    const obtenerDestino = (enlace) => {
        if (enlace.target && enlace.target !== '_self') return null
        if (enlace.hasAttribute('download')) return null
        if (enlace.dataset.sinTransicion !== undefined) return null

        const href = enlace.getAttribute('href')
        if (!href || href.startsWith('#')) return null
        if (/^(mailto:|tel:|javascript:)/i.test(href)) return null

        const url = new URL(enlace.href, window.location.href)
        if (url.origin !== window.location.origin) return null
        if (url.pathname === window.location.pathname && url.search === window.location.search) return null

        return url
    }

    document.addEventListener('click', (evento) => {
        if (navegando || evento.defaultPrevented) return
        if (evento.button !== 0 || evento.metaKey || evento.ctrlKey || evento.shiftKey || evento.altKey) return

        const enlace = evento.target.closest('a[href]')
        if (!enlace) return

        const destino = obtenerDestino(enlace)
        if (!destino) return

        navegando = true
        evento.preventDefault()
        document.body.classList.add('panel-saliendo')

        if (enlace.classList.contains('panel-nav-link')) {
            document.querySelectorAll('.panel-nav-link').forEach((link) => link.classList.remove('panel-nav-animando'))
            document.querySelectorAll('.panel-nav-link.active').forEach((activo) => activo.classList.remove('active'))
            enlace.classList.add('active', 'panel-nav-animando')
        }

        setTimeout(() => {
            window.location.assign(destino.href)
        }, 160)
    })
}
