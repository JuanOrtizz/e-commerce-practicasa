const form = document.getElementById('form-filtros')

form.addEventListener('change', (e) => {
    if (e.target.matches('input[type=radio], input[type=checkbox], select')) {
        form.submit()
    }
})

const rango = form.querySelector('.filtro-rango')

if (rango) {
    inicializarRango(rango)
}

function inicializarRango(contenedor) {
    const entradaMin = contenedor.querySelector('[data-rango="min"]')
    const entradaMax = contenedor.querySelector('[data-rango="max"]')
    const ocultoMin = contenedor.querySelector('input[name="precio_min"]')
    const ocultoMax = contenedor.querySelector('input[name="precio_max"]')
    const etiquetaMin = contenedor.querySelector('[data-rango-valor="min"]')
    const etiquetaMax = contenedor.querySelector('[data-rango-valor="max"]')
    const relleno = contenedor.querySelector('[data-rango-relleno]')

    const minimo = Number(contenedor.dataset.min)
    const maximo = Number(contenedor.dataset.max)
    const formato = new Intl.NumberFormat('es-AR')
    let temporizador

    function pintar() {
        const desde = Number(entradaMin.value)
        const hasta = Number(entradaMax.value)
        const total = maximo - minimo || 1
        etiquetaMin.textContent = `$${formato.format(desde)}`
        etiquetaMax.textContent = `$${formato.format(hasta)}`
        relleno.style.left = `${((desde - minimo) / total) * 100}%`
        relleno.style.width = `${((hasta - desde) / total) * 100}%`
        entradaMin.style.zIndex = desde > (minimo + maximo) / 2 ? 5 : 4
    }

    function ajustar(origen) {
        if (Number(entradaMin.value) > Number(entradaMax.value)) {
            if (origen === 'min') {
                entradaMax.value = entradaMin.value
            } else {
                entradaMin.value = entradaMax.value
            }
        }
        ocultoMin.value = Number(entradaMin.value) > minimo ? entradaMin.value : ''
        ocultoMax.value = Number(entradaMax.value) < maximo ? entradaMax.value : ''
        pintar()
    }

    function programarFiltrado() {
        clearTimeout(temporizador)
        temporizador = setTimeout(() => form.submit(), 300)
    }

    ;[
        [entradaMin, 'min'],
        [entradaMax, 'max'],
    ].forEach(([entrada, origen]) => {
        entrada.addEventListener('input', () => ajustar(origen))
        entrada.addEventListener('change', () => {
            ajustar(origen)
            if (maximo > minimo) programarFiltrado()
        })
    })

    pintar()
}
