import {errorAlert, successAlert} from '/static/js/alertas.js'

const formulario = document.getElementById('formArrepentimiento')
const botonDestacado = document.getElementById('btnArrepentimiento')

function limpiarErrores() {
    formulario.querySelectorAll('[data-error-para]').forEach((caja) => {
        caja.textContent = ''
        caja.classList.add('d-none')
    })
    formulario.querySelectorAll('.is-invalid').forEach((campo) => {
        campo.classList.remove('is-invalid')
    })
}

function mostrarErrorCampo(campo, mensaje) {
    const caja = formulario.querySelector(`[data-error-para="${campo}"]`)
    if (caja) {
        caja.textContent = mensaje
        caja.classList.remove('d-none')
    }
    const input = formulario.querySelector(`[name="${campo}"]`)
    if (input) {
        input.classList.add('is-invalid')
        input.focus()
    }
}

function fechaDesdeTexto(valor) {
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

function validar() {
    limpiarErrores()
    let valido = true

    const venta = formulario.querySelector('[name="venta"]')
    if (!venta || !venta.value) {
        mostrarErrorCampo('venta', 'Seleccioná un pedido.')
        valido = false
    }

    const fechaInput = formulario.querySelector('[name="fecha_recepcion"]')
    const fecha = fechaInput ? fechaDesdeTexto(fechaInput.value) : null
    if (!fechaInput || !fechaInput.value.trim()) {
        mostrarErrorCampo('fecha_recepcion', 'Indicá la fecha de recepción.')
        valido = false
    } else if (!fecha) {
        mostrarErrorCampo('fecha_recepcion', 'Ingresá una fecha válida.')
        valido = false
    } else {
        const hoy = new Date()
        hoy.setHours(0, 0, 0, 0)
        if (fecha > hoy) {
            mostrarErrorCampo('fecha_recepcion', 'La fecha de recepción no puede ser futura.')
            valido = false
        }
    }

    const declaracion = formulario.querySelector('[name="declaracion"]')
    if (!declaracion || !declaracion.checked) {
        mostrarErrorCampo(
            'declaracion',
            'Tenés que declarar que el producto está sin uso y conserva su embalaje original.'
        )
        valido = false
    }

    return valido
}

if (formulario) {
    formulario.querySelectorAll('select, input, textarea').forEach((campo) => {
        campo.addEventListener('input', () => {
            const caja = formulario.querySelector(`[data-error-para="${campo.name}"]`)
            if (caja && !caja.classList.contains('d-none')) {
                caja.textContent = ''
                caja.classList.add('d-none')
                campo.classList.remove('is-invalid')
            }
        })
    })

    formulario.addEventListener('submit', async (event) => {
        event.preventDefault()
        if (!validar()) return

        const boton = formulario.querySelector('button[type="submit"]')
        boton.disabled = true

        try {
            const respuesta = await fetch(formulario.action, {
                method: 'POST',
                headers: {'X-CSRFToken': formulario.querySelector('[name="csrfmiddlewaretoken"]').value},
                body: new FormData(formulario),
            })
            const datos = await respuesta.json()

            if (!datos.success) {
                const errores = datos.errors || {}
                const generales = []

                Object.entries(errores).forEach(([campo, lista]) => {
                    const mensajes = (lista || []).map((error) => error.message).filter(Boolean)
                    if (!mensajes.length) return
                    if (campo === '__all__' || !formulario.querySelector(`[data-error-para="${campo}"]`)) {
                        generales.push(...mensajes)
                        return
                    }
                    mostrarErrorCampo(campo, mensajes[0])
                })

                if (generales.length) errorAlert(generales.join(' '))
                return
            }

            bootstrap.Modal.getOrCreateInstance(document.getElementById('modalArrepentimiento')).hide()
            formulario.reset()
            limpiarErrores()
            successAlert(
                datos.creada ? 'Solicitud registrada' : 'Solicitud ya registrada',
                `${datos.message} Tu código de constancia es ${datos.codigo}.`
            )
        } catch (error) {
            errorAlert('No pudimos registrar la solicitud. Intentá nuevamente.')
        } finally {
            boton.disabled = false
        }
    })
}

function restaurarBoton() {
    if (!botonDestacado) return
    botonDestacado.classList.remove('btn-danger', 'arrepentimiento-destacado')
    botonDestacado.classList.add('btn-outline-danger')
}

if (botonDestacado) {
    const parametros = new URLSearchParams(window.location.search)
    if (parametros.get('destacar') === 'arrepentimiento') {
        parametros.delete('destacar')
        const consulta = parametros.toString()
        const url = `${window.location.pathname}${consulta ? `?${consulta}` : ''}${window.location.hash}`
        window.history.replaceState({}, '', url)
        window.setTimeout(restaurarBoton, 4000)
        document.getElementById('modalArrepentimiento')?.addEventListener('show.bs.modal', restaurarBoton)
    }
}
