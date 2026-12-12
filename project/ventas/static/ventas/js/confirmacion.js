document.addEventListener('DOMContentLoaded', () => {
    const formulario = document.getElementById('form-confirmacion')
    if (!formulario) return

    const acepto = document.getElementById('id_acepto_terminos')
    const error = document.getElementById('acepto_terminos-error')
    const boton = document.getElementById('btn-submit')
    const spinner = document.getElementById('btn-spinner')
    const texto = document.getElementById('btn-text')

    function mostrarError() {
        if (acepto) acepto.classList.add('is-invalid')
        if (error) error.classList.remove('invisible')
        if (acepto) acepto.focus()
    }

    function limpiarError() {
        if (acepto) acepto.classList.remove('is-invalid')
        if (error) error.classList.add('invisible')
    }

    formulario.addEventListener('submit', (event) => {
        if (acepto && !acepto.checked) {
            event.preventDefault()
            mostrarError()
            return
        }

        if (boton) boton.disabled = true
        if (spinner) spinner.classList.remove('d-none')
        if (texto) texto.textContent = 'Confirmando...'
    })

    if (acepto) {
        acepto.addEventListener('change', () => {
            if (acepto.checked) limpiarError()
        })
    }
})
