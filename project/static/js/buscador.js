const form = document.querySelector('form[role="search"]');
const input = form?.querySelector('input[name="search"]');

if (!form || !input) {
    const observer = new MutationObserver(() => {
        const f = document.querySelector('form[role="search"]')
        if (f) {
            observer.disconnect()
            inicializar(f)
        }
    })
    observer.observe(document.body, { childList: true, subtree: true })
} else {
    inicializar(form)
}

function inicializar(form) {
    const input = form.querySelector('input[name="search"]')
    const dropdown = document.createElement('div')
    dropdown.className = 'dropdown-search position-absolute start-0 w-100 bg-white border shadow-lg overflow-hidden z-3 d-none'
    const wrapper = form.querySelector('.position-relative');
    const grupo = form.querySelector('.input-group');
    (wrapper || form).appendChild(dropdown)

    let timeoutId = null
    let cierreTimeout = null
    let selectedIndex = -1
    let resultados = []

    function ajustarOffset() {
        if (!grupo) return
        const mitad = grupo.offsetHeight / 2
        dropdown.style.top = `calc(100% - ${mitad}px)`
        dropdown.style.paddingTop = `${mitad + 1}px`
    }

    function abrirDropdown() {
        clearTimeout(cierreTimeout)
        if (!form.matches(':focus-within')) return
        ajustarOffset()
        const estabaOculto = dropdown.classList.contains('d-none')
        dropdown.classList.remove('d-none', 'dropdown-search-oculto')
        if (estabaOculto || !dropdown.classList.contains('dropdown-search-visible')) {
            dropdown.classList.add('dropdown-search-visible')
        }
    }

    function cerrarDropdown() {
        if (dropdown.classList.contains('d-none')) return
        clearTimeout(cierreTimeout)
        dropdown.classList.remove('dropdown-search-visible')
        dropdown.classList.add('dropdown-search-oculto')
        cierreTimeout = setTimeout(() => {
            dropdown.classList.add('d-none')
            dropdown.classList.remove('dropdown-search-oculto')
        }, 180)
    }

    input.addEventListener('input', () => {
        clearTimeout(timeoutId)
        const q = input.value.trim()
        if (q.length < 2) {
            cerrarDropdown()
            selectedIndex = -1
            return
        }
        timeoutId = setTimeout(() => fetchResultados(q), 300)
    })

    input.addEventListener('keydown', (e) => {
        if (e.key === 'ArrowDown') {
            e.preventDefault()
            selectedIndex = Math.min(selectedIndex + 1, resultados.length - 1)
            resaltar()
        } else if (e.key === 'ArrowUp') {
            e.preventDefault()
            selectedIndex = Math.max(selectedIndex - 1, -1)
            resaltar()
        } else if (e.key === 'Enter') {
            if (selectedIndex >= 0 && resultados[selectedIndex]) {
                e.preventDefault()
                const r = resultados[selectedIndex]
                window.location.href = `/productos/${r.url}/${r.url_subcategoria}/${r.slug}/`
            }
        } else if (e.key === 'Escape') {
            cerrarDropdown()
            input.blur()
        }
    })

    document.addEventListener('pointerdown', (e) => {
        if (!form.contains(e.target)) {
            cerrarDropdown()
        }
    })

    document.addEventListener('click', (e) => {
        if (!form.contains(e.target)) {
            cerrarDropdown()
        }
    })

    form.addEventListener('focusout', () => {
        setTimeout(() => {
            if (!form.matches(':focus-within')) {
                clearTimeout(timeoutId)
                cerrarDropdown()
            }
        }, 0)
    })

    window.addEventListener('resize', () => {
        if (!dropdown.classList.contains('d-none')) {
            ajustarOffset()
        }
    })

    async function fetchResultados(q) {
        try {
            const res = await fetch(`/productos/search/json/?search=${encodeURIComponent(q)}`)
            resultados = await res.json()
            renderDropdown(resultados)
        } catch {
            cerrarDropdown()
        }
    }

    function renderDropdown(items){
        dropdown.innerHTML = ''
        selectedIndex = -1

        if (items.length === 0) {
            cerrarDropdown()
            return
        }

        const list = document.createElement('div')
        items.forEach((item, i) => {
            const a = document.createElement('a')
            a.href = `/productos/${item.url}/${item.url_subcategoria}/${item.slug}/`
            a.className = 'd-flex align-items-center gap-3 px-3 py-2 text-decoration-none text-dark dropdown-item-search border-bottom'
            a.style.cursor = 'pointer'

            const img = document.createElement('img')
            img.src = item.imagen_url || '/static/productos/img/logo_default_practicasa.webp'
            img.alt = item.nombre
            img.style.width = '45px'
            img.style.height = '45px'
            img.style.objectFit = 'cover'
            img.className = 'rounded'
            img.loading = 'lazy'

            const info = document.createElement('div')
            info.className = 'd-flex flex-column'

            const nombre = document.createElement('span')
            nombre.className = 'fw-semibold small'
            nombre.textContent = item.nombre

            const precio = document.createElement('span')
            precio.className = 'text-success fw-bold small'
            precio.textContent = `$${item.precio_transferencia}`

            info.appendChild(nombre)
            info.appendChild(precio)

            a.appendChild(img)
            a.appendChild(info)

            a.addEventListener('mouseenter', () => {
                selectedIndex = i
                resaltar()
            })

            a.addEventListener('click', () => {
                cerrarDropdown()
            })

            list.appendChild(a)
        })

        dropdown.appendChild(list);
        abrirDropdown()
    }

    function resaltar() {
        const items = dropdown.querySelectorAll('.dropdown-item-search')
        items.forEach((el, i) => {
            el.classList.toggle('bg-light', i === selectedIndex)
        })
        if (selectedIndex >= 0 && items[selectedIndex]) {
            items[selectedIndex].scrollIntoView({ block: 'nearest' })
        }
    }
}
