document.addEventListener('DOMContentLoaded', () => {
    const escritorio = window.matchMedia('(min-width: 992px)')

    document.querySelectorAll('.fila-categorias').forEach((fila) => {
        const botones = [...document.querySelectorAll(`[data-fila="${fila.id}"]`)]
        if (!botones.length) return

        const paso = () => {
            const primera = fila.firstElementChild
            if (!primera) return 0
            const gap = parseFloat(getComputedStyle(fila).columnGap) || 0
            return primera.offsetWidth + gap
        }

        const maxScroll = () => fila.scrollWidth - fila.clientWidth

        const actualizarEstado = () => {
            const limite = maxScroll()
            const alInicio = fila.scrollLeft <= 1
            const alFinal = fila.scrollLeft >= limite - 1
            botones.forEach((boton) => {
                const direccion = Number(boton.dataset.direccion)
                boton.hidden = direccion < 0 ? alInicio : alFinal
            })
        }

        let frame = 0
        const programarEstado = () => {
            if (frame) return
            frame = requestAnimationFrame(() => {
                frame = 0
                actualizarEstado()
            })
        }

        botones.forEach((boton) => {
            boton.addEventListener('click', () => {
                if (!escritorio.matches) return
                const indiceActual = Math.round(fila.scrollLeft / paso())
                const indiceDestino = indiceActual + (Number(boton.dataset.direccion) || 1)
                const destino = Math.max(0, Math.min(indiceDestino * paso(), maxScroll()))
                fila.scrollTo({ left: destino, behavior: 'smooth' })
            })
        })

        fila.addEventListener('scroll', programarEstado, { passive: true })

        window.addEventListener('resize', () => {
            if (escritorio.matches) {
                const indice = Math.round(fila.scrollLeft / paso())
                fila.scrollLeft = Math.max(0, Math.min(indice * paso(), maxScroll()))
            }
            programarEstado()
        }, { passive: true })

        actualizarEstado()
    })

    const btnCategorias = document.getElementById('btn-ver-categorias')
    const grillaCategorias = document.getElementById('categorias-index')

    if (btnCategorias && grillaCategorias) {
        const animaciones = window.gsap
        const ocultas = grillaCategorias.querySelectorAll('.categoria-oculta')
        let animando = false

        const actualizarBoton = (expandido) => {
            btnCategorias.setAttribute('aria-expanded', String(expandido))
            btnCategorias.textContent = expandido
                ? 'Ver menos'
                : 'Ver todas las categorías'
        }

        const limpiarGrilla = () => {
            grillaCategorias.style.height = ''
            grillaCategorias.style.overflow = ''
            grillaCategorias.style.willChange = ''
        }

        const medirAltura = (expandido) => {
            grillaCategorias.style.height = 'auto'
            grillaCategorias.classList.toggle('is-expanded', expandido)
            const altura = grillaCategorias.offsetHeight
            grillaCategorias.classList.toggle('is-expanded', !expandido)
            return altura
        }

        btnCategorias.addEventListener('click', () => {
            if (animando) return

            const expandido = !grillaCategorias.classList.contains('is-expanded')
            const alturaInicial = grillaCategorias.offsetHeight

            if (!animaciones || !ocultas.length) {
                grillaCategorias.classList.toggle('is-expanded', expandido)
                actualizarBoton(expandido)
                return
            }

            animando = true
            actualizarBoton(expandido)
            grillaCategorias.style.overflow = 'hidden'
            grillaCategorias.style.willChange = 'height'

            if (expandido) {
                const alturaFinal = medirAltura(true)
                grillaCategorias.style.height = `${alturaInicial}px`
                grillaCategorias.classList.add('is-expanded')

                animaciones.fromTo(ocultas,
                    { opacity: 0, y: 18 },
                    {
                        opacity: 1,
                        y: 0,
                        duration: 0.4,
                        stagger: 0.04,
                        ease: 'power2.out',
                        clearProps: 'transform,opacity',
                    })

                animaciones.to(grillaCategorias, {
                    height: alturaFinal,
                    duration: 0.45,
                    ease: 'power2.out',
                    onComplete: () => {
                        limpiarGrilla()
                        animando = false
                    },
                })
                return
            }

            const alturaFinal = medirAltura(false)
            grillaCategorias.style.height = `${alturaInicial}px`

            animaciones.to(ocultas, {
                opacity: 0,
                y: 12,
                duration: 0.2,
                ease: 'power2.in',
            })

            animaciones.to(grillaCategorias, {
                height: alturaFinal,
                duration: 0.4,
                ease: 'power2.inOut',
                onComplete: () => {
                    grillaCategorias.classList.remove('is-expanded')
                    animaciones.set(ocultas, { clearProps: 'transform,opacity' })
                    limpiarGrilla()
                    animando = false
                },
            })
        })
    }
})
