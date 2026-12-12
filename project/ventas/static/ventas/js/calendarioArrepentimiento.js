const MESES = [
    'enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio',
    'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre',
]
const DIAS_SEMANA = ['Lu', 'Ma', 'Mi', 'Ju', 'Vi', 'Sá', 'Do']

function dosDigitos(numero) {
    return String(numero).padStart(2, '0')
}

function formatear(fecha) {
    return `${dosDigitos(fecha.getDate())}/${dosDigitos(fecha.getMonth() + 1)}/${fecha.getFullYear()}`
}

function parsear(valor) {
    const coincidencia = /^(\d{2})\/(\d{2})\/(\d{4})$/.exec(valor.trim())
    if (!coincidencia) return null
    const dia = Number(coincidencia[1])
    const mes = Number(coincidencia[2]) - 1
    const anio = Number(coincidencia[3])
    const fecha = new Date(anio, mes, dia)
    if (
        fecha.getFullYear() !== anio
        || fecha.getMonth() !== mes
        || fecha.getDate() !== dia
    ) {
        return null
    }
    return fecha
}

function inicioDelDia(fecha) {
    return new Date(fecha.getFullYear(), fecha.getMonth(), fecha.getDate())
}

function crearCalendario(input) {
    const popup = document.createElement('div')
    popup.className = 'calendario-popup d-none'
    popup.setAttribute('role', 'dialog')
    popup.setAttribute('aria-label', 'Seleccionar fecha de recepción')

    const hoy = inicioDelDia(new Date())
    let seleccionada = parsear(input.value)
    let vista = seleccionada
        ? new Date(seleccionada.getFullYear(), seleccionada.getMonth(), 1)
        : new Date(hoy.getFullYear(), hoy.getMonth(), 1)

    const encabezado = document.createElement('div')
    encabezado.className = 'calendario-header'

    const botonAnterior = document.createElement('button')
    botonAnterior.type = 'button'
    botonAnterior.className = 'calendario-nav'
    botonAnterior.setAttribute('aria-label', 'Mes anterior')
    botonAnterior.textContent = '‹'

    const titulo = document.createElement('span')
    titulo.className = 'calendario-titulo'

    const botonSiguiente = document.createElement('button')
    botonSiguiente.type = 'button'
    botonSiguiente.className = 'calendario-nav'
    botonSiguiente.setAttribute('aria-label', 'Mes siguiente')
    botonSiguiente.textContent = '›'

    encabezado.append(botonAnterior, titulo, botonSiguiente)

    const grilla = document.createElement('div')
    grilla.className = 'calendario-grilla'

    popup.append(encabezado, grilla)
    document.body.appendChild(popup)

    function posicionar() {
        const rect = input.getBoundingClientRect()
        const ancho = popup.offsetWidth || 280
        const alto = popup.offsetHeight || 320
        const margen = 8
        let izquierda = Math.min(rect.left, window.innerWidth - ancho - margen)
        izquierda = Math.max(margen, izquierda)
        let arriba = rect.bottom + 6
        if (arriba + alto > window.innerHeight - margen) {
            arriba = Math.max(margen, rect.top - alto - 6)
        }
        popup.style.left = `${izquierda}px`
        popup.style.top = `${arriba}px`
    }

    function seleccionar(fecha) {
        seleccionada = inicioDelDia(fecha)
        input.value = formatear(seleccionada)
        input.dispatchEvent(new Event('input', {bubbles: true}))
        input.dispatchEvent(new Event('change', {bubbles: true}))
        cerrar()
        input.focus()
    }

    function renderizar() {
        titulo.textContent = `${MESES[vista.getMonth()]} ${vista.getFullYear()}`
        grilla.textContent = ''

        const primerDia = new Date(vista.getFullYear(), vista.getMonth(), 1)
        const diasDelMes = new Date(vista.getFullYear(), vista.getMonth() + 1, 0).getDate()
        const desplazamiento = (primerDia.getDay() + 6) % 7
        const siguienteMes = new Date(vista.getFullYear(), vista.getMonth() + 1, 1)

        botonSiguiente.disabled = siguienteMes > hoy

        DIAS_SEMANA.forEach((dia) => {
            const celda = document.createElement('span')
            celda.className = 'calendario-dia-semana'
            celda.textContent = dia
            grilla.appendChild(celda)
        })

        for (let i = 0; i < desplazamiento; i += 1) {
            grilla.appendChild(document.createElement('span'))
        }

        for (let dia = 1; dia <= diasDelMes; dia += 1) {
            const fecha = new Date(vista.getFullYear(), vista.getMonth(), dia)
            const boton = document.createElement('button')
            boton.type = 'button'
            boton.className = 'calendario-dia'
            boton.textContent = String(dia)
            boton.disabled = fecha > hoy
            if (fecha.getTime() === hoy.getTime()) boton.classList.add('hoy')
            if (seleccionada && fecha.getTime() === seleccionada.getTime()) {
                boton.classList.add('seleccionado')
                boton.setAttribute('aria-current', 'date')
            }
            boton.addEventListener('click', () => seleccionar(fecha))
            grilla.appendChild(boton)
        }
    }

    function abrir() {
        renderizar()
        popup.classList.remove('d-none')
        posicionar()
    }

    function cerrar() {
        popup.classList.add('d-none')
    }

    function alternar() {
        if (popup.classList.contains('d-none')) {
            abrir()
        } else {
            cerrar()
        }
    }

    botonAnterior.addEventListener('click', () => {
        vista = new Date(vista.getFullYear(), vista.getMonth() - 1, 1)
        renderizar()
        posicionar()
    })

    botonSiguiente.addEventListener('click', () => {
        vista = new Date(vista.getFullYear(), vista.getMonth() + 1, 1)
        renderizar()
        posicionar()
    })

    input.addEventListener('click', alternar)
    input.addEventListener('keydown', (event) => {
        if (event.key === 'Enter' || event.key === ' ') {
            event.preventDefault()
            alternar()
        }
    })

    document.addEventListener('click', (event) => {
        if (popup.classList.contains('d-none')) return
        if (popup.contains(event.target) || event.target === input) return
        cerrar()
    })

    document.addEventListener('keydown', (event) => {
        if (event.key !== 'Escape' || popup.classList.contains('d-none')) return
        cerrar()
        input.focus()
    })

    window.addEventListener('resize', cerrar)
    window.addEventListener('scroll', cerrar, true)

    return {abrir, cerrar}
}

document.addEventListener('DOMContentLoaded', () => {
    const input = document.querySelector('[data-calendario="arrepentimiento"]')
    if (!input) return
    crearCalendario(input)
})
