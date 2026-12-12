import {errorAlert, successToast} from '/static/js/alertas.js'

const COLORES = {
    pendiente: 'text-bg-warning',
    devuelto: 'text-bg-success',
    cancelado: 'text-bg-danger',
}

document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.arrepentimiento-estado-form').forEach((form) => {
        const select = form.querySelector('select[name="estado"]')
        if (!select) return
        select.dataset.anterior = select.value
        select.addEventListener('change', () => enviar(form, select))
        form.addEventListener('submit', (event) => event.preventDefault())
    })
})

async function enviar(form, select) {
    const anterior = select.dataset.anterior
    const fila = form.closest('.arrepentimiento-item')
    const badge = form.querySelector('.badge')
    const cuerpo = new FormData(form)
    select.disabled = true

    try {
        const respuesta = await fetch(form.action, {
            method: 'POST',
            headers: {'X-CSRFToken': form.querySelector('[name=csrfmiddlewaretoken]').value},
            body: cuerpo,
        })
        const datos = await respuesta.json()

        if (!datos.success) {
            select.value = anterior
            errorAlert(datos.message || 'No se pudo actualizar el estado.')
            return
        }

        select.dataset.anterior = datos.estado
        if (fila) fila.dataset.estado = datos.estado
        if (badge) {
            badge.textContent = datos.estado_display
            badge.className = `badge ${COLORES[datos.estado] || 'text-bg-secondary'}`
        }
        await successToast(datos.message)

        const filtro = document.getElementById('filtro-arrepentimientos')
        if (filtro) filtro.dispatchEvent(new Event('change'))
    } catch (error) {
        select.value = anterior
        errorAlert('Ocurrió un error inesperado.')
    } finally {
        select.disabled = false
    }
}
