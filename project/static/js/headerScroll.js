const header = document.querySelector('header')

const UMBRAL = 8

if (header) {
    let ultimoScroll = window.scrollY
    let pendiente = false

    const actualizar = () => {
        pendiente = false
        const scrollActual = window.scrollY
        const diferencia = scrollActual - ultimoScroll

        if (scrollActual <= 0) {
            header.classList.remove('header-oculto')
            ultimoScroll = scrollActual
            return
        }

        if (Math.abs(diferencia) < UMBRAL) return

        if (diferencia > 0 && scrollActual > header.offsetHeight) {
            header.classList.add('header-oculto')
        } else if (diferencia < 0) {
            header.classList.remove('header-oculto')
        }

        ultimoScroll = scrollActual
    }

    window.addEventListener('scroll', () => {
        if (pendiente) return
        pendiente = true
        requestAnimationFrame(actualizar)
    }, { passive: true })

    document.addEventListener('show.bs.offcanvas', () => {
        header.classList.remove('header-oculto')
        header.classList.add('header-sin-transform')
    })

    document.addEventListener('hidden.bs.offcanvas', () => {
        header.classList.remove('header-sin-transform')
    })
}
