# Changelog
---

## [v0.24.0] - 2026-12-14
### Rama: feature/r2-storage
#### Features
- Configuro Cloudflare R2 con django-storages y boto3 para almacenar las imágenes de productos, con media local como fallback cuando no hay credenciales
- Comprimo las imágenes de producto a WebP con tamaño máximo configurable y elimino los archivos huérfanos al reemplazarlas o borrarlas
- Reemplazo los selects nativos por desplegables modernos con mejora progresiva, navegación por teclado y atributos ARIA, manteniendo el select original para formularios y eventos
- Agrego el contador de productos del carrito en el header con badge animado y actualización en vivo
- Modernizo el index con la sección de Categorías en orden alfabético y grilla expandible, el panel de Contacto con WhatsApp y "Cómo llegar", el banner de confianza reubicado y las secciones condicionales de Destacados, Ofertas y Última unidad
- Agrego el panel de filtros de productos con secciones, chips y estados activos, y el filtro de precios con barra doble
- Expongo SITE_WHATSAPP_URL y SITE_LOCAL (ciudad, dirección, horario y mapa) desde el context processor de seo y normalizo las URLs de Google Maps Embed a links de direcciones reales
- Incrusto el logo de Practicasa por CID en los emails de consulta, factura y reembolso; el reset de contraseña usa SITE_URL
- Uso precios de transferencia en las ventas sin Mercado Pago, con migración de datos que recalcula el subtotal y el total de las ventas existentes
- Fijo el header y lo oculto al bajar y lo muestro al subir, para dejar más espacio al contenido
- Animo la aparición de la primera imagen del hero con un fade y animo el cambio de pantalla del panel admin y el link activo de la navegación lateral
#### Fixes
- Corrijo la imagen del JSON-LD y las metatags Open Graph y Twitter de producto para que usen la URL absoluta del storage (R2) mediante el filtro absolute_url
- Completo el JSON-LD de Store con dirección, horario y mapa desde SITE_LOCAL y agrego areaServed
- Completo llms.txt con dirección, horario y las URLs completas de las redes sociales
- Corrijo los selects flotantes del admin: label arriba a la izquierda en negro y borde rojo de validación solo en el select
- Unifico las validaciones de los formularios de creación de categoría, color, medida y subcategoría en validarCampos
- Limito el stock a 0-1000, amplío los slugs de producto a 200 caracteres y los de categoría y subcategoría a 100, y los teléfonos de consulta a 25
- Muestro siempre las descripciones de envío y pago en el detalle de venta, sin ocultarlas en mobile
- Corrijo el toast de SweetAlert forzando display flex y reduciendo el padding
- Corrijo las animaciones de GSAP: limpio transform y opacity al terminar, desactivo pointer-events durante la entrada, evito el estiramiento de las categorías fijas y recalculo los ScrollTrigger al cargar
- Evito desbordes en las cards de categoría del index limitando el título a dos líneas
- Ajusto el alto del panel de filtros a su contenido
- Quito el overlay y el texto del hero, dejo el título como visually-hidden y acoto el carrusel a 980 px en desktop con las imágenes reales del hero
#### Style
- Unifico la escala tipográfica responsive y normalizo títulos, párrafos y controles
- Agrando los iconos del carrito y del menú en pantallas chicas
- Mejoro el espaciado, el stepper y las tipografías del carrito en mobile
- Rediseño el panel de filtros y las cards de producto con chips y estados activos
- Centro la barra de búsqueda con un ancho máximo de 600 px en desktop, uno el panel de resultados a la barra con animación de apertura y cierre y lo cierro al perder el foco o hacer clic afuera
- Reservo el espacio de la barra de scroll con scrollbar-gutter: stable para evitar saltos de layout
#### Performance
- Difiero las imágenes de productos y logos con loading="lazy" y decoding="async", y priorizo la primera imagen del hero con fetchpriority="high"
- Activo ignoreMobileResize en ScrollTrigger y agrupo los listeners de scroll y resize con requestAnimationFrame y passive
#### Tests
- Agrego tests de categorías ordenadas, producto repetible entre secciones y render condicional del index
- Agrego tests de los datos de contacto y de la normalización del link de Google Maps
- Agrego tests de compresión WebP, limpieza de archivos huérfanos, storage R2 y filtros de productos
- Agrego tests del contador del carrito y del cálculo de precios según medio de pago
- Agrego tests del JSON-LD, Open Graph y llms.txt con SITE_LOCAL y URLs absolutas
- Aíslo la media y los estáticos de los tests en un directorio temporal y en el storage local, para que no escriban en R2 ni en media/ y no dependan de collectstatic
#### Docs
- Actualizo CHANGELOG.md con v0.24.0
---
## [v0.23.0] - 2026-12-11
### Rama: chore/legales
#### Features
- Agrego el "Botón de arrepentimiento" en Mis compras, visible solo con compras confirmadas, con modal y formulario para registrar la solicitud
- Agrego el modelo SolicitudArrepentimientoModel (migración 0014) con código de constancia ARR-XXXXXX, venta, usuario, datos de contacto, fecha de recepción, motivo, estado y timestamps, limitando a una solicitud pendiente por venta
- Agrego el servicio crear_solicitud_arrepentimiento_service con generación de código y envío de emails al comercio y al cliente (template email_arrepentimiento.html)
- Agrego el acceso "Derecho de arrepentimiento" en el footer: sin sesión o sin compras confirmadas redirige a legales (#arrepentimiento); con sesión y compras confirmadas redirige a Mis compras y resalta el botón
- Agrego un calendario propio para la fecha de recepción, con navegación mensual, días futuros deshabilitados, "hoy" marcado y cierre con Escape, clic afuera o scroll
- Agrego la sección de arrepentimientos en /panel-admin/ con filtro por estado, orden por fecha, tabla completa y cambio de estado por fila
- Agrego los estados pendiente, devuelto y cancelado (migración 0015) y el registro de la solicitud en el Django admin
#### Fixes
- Muestro los errores del formulario de arrepentimiento por campo, tanto en cliente como desde el servidor, y dejo SweetAlert solo para errores generales o de red
- Reemplazo el globo nativo del checkbox de términos en confirmación por un mensaje personalizado que reserva su espacio y no mueve el layout
- Hago que el resaltado del botón de arrepentimiento pulse y vuelva a su estado original a los pocos segundos o al abrir el modal
- Corrijo el cambio de estado en el panel de arrepentimientos: el FormData se construye antes de deshabilitar el select, que llegaba vacío y devolvía "Estado de solicitud inválido"
- LEGAL_VERSION en settings para no romper la confirmación de compra ni la evidencia de aceptación
- Quito "(art. 34, Ley N.º 24.240)" de la descripción del formulario de arrepentimiento
#### Style
- Agrego el pulso y los estilos del calendario en mis_compras.css
- Ajusto el mensaje de términos de confirmación para que ocupe su espacio desde el inicio
#### Refactor
- Acepto la fecha de recepción en formato dd/mm/aaaa y también ISO en el backend para mantener compatibilidad
- Mantengo la lógica de negocio en services.py (crear_solicitud_arrepentimiento_service) y las vistas solo orquestan
#### Tests
- Agrego tests del flujo de arrepentimiento: creación, email, código, rechazo de ventas de otro usuario, fecha futura, declaración obligatoria, duplicados y formato dd/mm/aaaa
- Agrego tests del footer y sus redirecciones según sesión y compras confirmadas
- Agrego tests del panel de arrepentimientos: listado, filtros, cambio de estado válido/inválido y permisos
- Agrego tests del resaltado del botón con y sin el parámetro destacar
- Suite completa: 548 passed
#### Docs
- Actualizo el texto legal 2.5 de cambios y devoluciones para mencionar el botón de arrepentimiento
- Actualizo CHANGELOG.md con v0.23.0
---
## [v0.22.0] - 2026-11-24
### Rama: feature/mis-compras
#### Features
- Agrego la página "Mis compras" con acceso desde el header para usuarios autenticados y los pedidos agrupados por estado (Pendientes, Confirmados y Cancelados), mostrando solo las secciones con pedidos
- Hago cada pedido un desplegable que arranca cerrado, con encabezado clickeable (número de pedido, resumen del primer producto, fecha y total) y productos y acciones dentro
- Muestro el precio unitario aplicado según el medio de pago: precio de transferencia con transferencia y precio normal con efectivo o Mercado Pago, con el original tachado cuando hay promoción
- Unifico el botón "Ver pedido" y su destino según el medio de pago (pago para Mercado Pago, pago_local para efectivo y transferencia)
#### Fixes
- Limito la solicitud de cancelación por WhatsApp a pedidos pendientes que no sean de Mercado Pago, ocultándola en pedidos confirmados y cancelados
- Quito el prefetch de pagos en Mis compras porque no se usa en esta pantalla
- Elimino la miniatura de portada de la cabecera del pedido y limpio el service/CSS asociados
#### Style
- Convierto cada pedido en una card con hover elevado, borde marrón suave y flecha animada al desplegar, y uso el badge rojo de cancelado consistente con el panel
- Reemplazo las líneas internas entre productos por espaciado y fondo suave, dejando solo el separador entre el encabezado y el contenido desplegable
#### Refactor
- Muevo los estilos propios de Mis compras a mis_compras.css y renombro las clases a mis-compras-* para no afectar los estilos compartidos del flujo de compra
#### Tests
- Agrego tests del servicio y de la vista de mis compras: agrupamiento, desplegables, precios por medio de pago y matriz de cancelación, y actualizo asserts tras las correcciones de la cabecera
#### Docs
- Actualizo CHANGELOG.md con v0.22.0
---
## [v0.21.0] - 2026-11-16
### Rama: feature/db
#### Features
- Configuro la conexión a Neon PostgreSQL vía DATABASE_URL con dj_database_url: conn_max_age configurable (60 s), conn_health_checks, ssl_require obligatorio por defecto y connect_timeout de 10 s
- Agrego DB_POOLED para desactivar los cursores del lado del servidor cuando se usa el pooler de Neon (PgBouncer en modo transacción), evitando el error de cursor inexistente en .iterator()
- Parametrizo DB_CONN_MAX_AGE para ajustar el reuso de conexiones desde el entorno sin tocar código
#### Fixes
- Corrijo el reuso de conexiones en producción: conn_max_age pasa de 600 s a 60 s, por debajo del scale-to-zero de Neon (300 s), para no reciclar conexiones que el compute ya cerró
- Ejecuto migrate con DATABASE_URL_DIRECT (rol owner y conexión directa) en el entrypoint, porque el rol de la aplicación no tiene permisos de DDL y el pooler no soporta el estado de sesión que requieren las migraciones
- Desactivo el SSL obligatorio en el Postgres local de CI (DB_SSL_REQUIRE=False): el default ssl_require=True agregaba sslmode=require a la conexión de CI, que no tiene TLS, y rompía el setup de toda la suite
#### Docs
- Documento DATABASE_URL, DATABASE_URL_DIRECT, DB_SSL_REQUIRE, DB_POOLED y DB_CONN_MAX_AGE en .env.example, aclarando que las dos primeras quedan vacías en local
- Actualizo CHANGELOG.md con v0.21.0
---
## [v0.20.0] - 2026-11-13
### Rama: feature/seo-geo
#### Features
- Agrego la app seo con /robots.txt (Disallow de rutas internas), /llms.txt para buscadores basados en IA (GEO) y /sitemap.xml con las URL estáticas, categorías, subcategorías y productos
- Agrego middleware de noindex que aplica X-Robots-Tag: noindex a admin, panel admin, carrito, ventas, usuarios y resultados de búsqueda
- Agrego metadatos reutilizables en base.html para todas las páginas: meta description, robots, canonical (sin query string), Open Graph y Twitter Card con defaults y blocks por página
- Agrego JSON-LD global (WebSite con SearchAction y Organization con las redes sociales) y por página: Store en la home, Product con BreadcrumbList en el detalle, CollectionPage/ItemList en el listado y FAQPage en las FAQs
- Mantengo un único H1 en la home en el primer slide del hero ("Tu hogar, nuestra misión") sin bloques de texto extra bajo el hero
- Dejo un solo H1 por página: quito el H1 del logo del header (texto-logo), convierto el título del detalle de producto a H1 y agrego H1 al listado de productos, FAQs y contacto
- Agrego alt descriptivos a las imágenes del hero
- Agrego tests del app seo (robots, llms, sitemap, noindex de páginas internas y JSON-LD de la home)
#### Fixes
- Agrego SITE_URL a settings y corrijo el AttributeError del context processor de SEO que rompía el render de todas las páginas
- Corrijo el TypeError del sitemap estático (items() devolvía dict_keys)
- Quito los blocks anidados duplicados de título y descripción en los metadatos de Open Graph y Twitter
- Corrijo el teléfono del JSON-LD y de llms.txt para que salga de DATOS_LOCAL y coincida con el WhatsApp del sitio
- Alineo el meta robots de las páginas internas con el header X-Robots-Tag (noindex, nofollow)
- Quito la card de presentación de la home y su CSS (card-seo-home, kicker-seo-home, borde cónico animado)
- Paso los textos de la home, llms.txt y del listado de productos a "envíos a todo el país", dejando Nogoyá solo como retiro local y dirección del JSON-LD con areaServed AR
- Actualizo el default de SITE_URL al dominio final practicasashop.com.ar
#### Docs
- Actualizo .env.example con la variable SITE_URL
- Actualizo CHANGELOG.md
---
## [v0.19.0] - 2026-11-12
### Rama: feature/mercado-pago
#### Features
- Agrego el modelo PagoModel con su migración (0006) y su registro en el admin Django (1 venta -> N pagos, sin duplicar el detalle de la venta)
- Habilito Mercado Pago en la página de método de pago y al confirmar creo la venta + el pago pendiente + la preferencia en MP, redirigiendo al init_point
- Agrego la página "Pago" con el estado del pago, "Volver a pagar" (límite de reintentos configurable) y expiración por TTL que cancela la venta y repone el stock automáticamente (lazy-check al cargar la página y desde el panel)
- Agrego el webhook /ventas/mp-webhook/ idempotente: verificación de firma HMAC, consulta del estado real del pago a la API y validación del monto; al aprobarse confirma la venta y envía las facturas al cliente y al comercio
- Parametrizo el secreto de firma del webhook (MP_WEBHOOK_SECRET, con fallback al access token) y agrego el badge "Pago duplicado" en el detalle de venta del panel cuando hay más de un pago aprobado
- Corrijo el parseo del header X-Signature (formato ts;v1 separado por ';' que envía Mercado Pago, parse_qs no lo dividía)
- Agrego la sección "Pagos" (id MP, estado con badge, monto y fecha) en el detalle de venta del panel admin
- Agrego la modalidad Transferencia (migración 0008) con precios de transferencia, datos bancarios configurables y confirmación del pedido en estado Pendiente hasta recibir el comprobante por WhatsApp
- Agrego la página de pago local con los datos bancarios del comercio (alias, CVU, nombre, banco y CUIL) parametrizados desde settings
- Guardo snapshot de los precios originales y de transferencia en cada ítem de la venta (migración 0009) para que el detalle y la factura no cambien si el producto se modifica después
- Agrego cuotas, método de pago MP y últimos dígitos de la tarjeta al PagoModel (migración 0012), y los muestro en el detalle del pago y en la factura
- Agrego el estado Reembolsado al PagoModel (migración 0011) y el reembolso manual desde el panel: cancela la venta, repone el stock y envía el email de reembolso al cliente y al comercio
- Limito los pedidos pendientes por usuario a MAX_PEDIDOS_PENDIENTES (2) en las últimas PEDIDO_TTL_HORAS (4 h), para todos los medios de pago
- Muestro en el carrito los pedidos pendientes de Mercado Pago para que el usuario pueda terminarlos o esperar su vencimiento
- Valido provincia y ciudad contra static/data/localidades_ar.json, con autocompletado y mensajes específicos ("Provincia inválida. Seleccioná una opción válida." / "Ciudad inválida. Seleccioná una opción válida.")
- Agrego el toggle de contraseña en login, registro, reset y cambio de contraseña, con ícono accesible y estilos propios
- Agrego rate limit de 5 POST por IP por minuto en los logins de cliente y admin de tienda, con respuesta 429 JSON para AJAX y error de formulario para HTML
- Parametrizo datos del local (nombre, ciudad, dirección, horario, WhatsApp y mapa), datos bancarios, email del comercio, productos por página y días del tag "Nuevo"
- Completo el resumen del pedido con promociones, cantidad que se paga, precios originales tachados, ahorro y precio de transferencia según el medio de pago
- Agrego el detalle del pago en la factura por email: tarjeta, cuotas, monto por cuota, total pagado e intereses
- Muestro la etiqueta "Última unidad" solo cuando el stock es 1 y calculo "Sin stock" directo del stock del producto, sin depender de un tag
- Agrego el estado "Ya agregaste todo el stock" en las tarjetas cuando el usuario ya tiene todas las unidades disponibles en el carrito
- Permito que mp_preference_id sea nulo (migración 0007) para pagos pendientes creados sin preferencia
- Completo los gráficos pendientes del dashboard con las ventas confirmadas: mínimo KPI "Total recaudado (último mes)" con sparkline y variación, "Productos más vendidos" por unidades y "Ventas histórico" por monto mensual
- Trunco el nombre del producto en el resumen del pedido del flujo de compra (una línea con elipsis)
#### Fixes
- Corrijo el cálculo de stock del carrito cuando hay varios ítems del mismo producto: ahora se reparte el stock disponible entre todos y se marca cada ítem sin stock por separado
- Corrijo el conteo de cantidad de ítems del carrito para que no incluya productos sin stock
- Corrijo la UI de stock en home, listado, detalle y carrito: badge "Sin Stock", tarjeta deshabilitada y botón "Ya agregaste todo el stock" según corresponda
- Corrijo el rate limit del checkout: block=False y respuesta 429 JSON/HTML con mensaje claro, en lugar del 403 HTML crudo que rompía el fetch
- Evito crear una nueva preferencia de pago cuando la venta ya tiene un pago reembolsado, aunque el estado de la venta haya quedado inconsistente
- Corrijo la sincronización del webhook: no reactiva pagos reembolsados, valida que el pago pertenezca a la venta y registra en logs los rechazos por firma, pago inexistente o venta inexistente
- Corrijo la sincronización de la venta al marcar un pago como reembolsado: cancela solo si no queda otro pago aprobado y repone el stock a través de las señales
- Corrijo la validación del código postal: 4 dígitos exactos y solo números
- Corrijo el mensaje y la lógica de envío a domicilio/sucursal de Correo Argentino
- Deshabilito Mercado Pago en la UI cuando falta MP_ACCESS_TOKEN y muestro "No disponible por el momento"
- Bloqueo la modificación y eliminación de ventas con un pago de Mercado Pago en curso, con mensaje claro en el panel
- Manejo ProtectedError al eliminar ventas con registros asociados y devuelvo un JSON de error en lugar de un 500
- Unifico el email público a practicasa_nogoya@outlook.com en footer, términos y emails del sistema
- Corrijo el número de WhatsApp público en el botón flotante
- Corrijo el padding del toggle de contraseña en los formularios de auth para que no se superponga con el input ni con el mensaje de error
- Corrijo el render de errores generales del checkout en el camino sin JavaScript (#non-field-errors)
#### Refactor
- Elimino _es_ajax y dejo la comparación del header X-Requested-With inline en _respuesta_sin_carrito
- Renombro MP_PEDIDO_TTL_HORAS a PEDIDO_TTL_HORAS porque el TTL también aplica a transferencia y al límite de pedidos pendientes
- Centralizo el contexto del resumen de venta en get_venta_context_service para reutilizarlo en pago, pago local y factura
- Muevo el cálculo de precios y ahorros de los ítems de venta a calcular_precios_venta_item_service
- Cacheo la carga de localidades_ar.json con lru_cache para no leer el archivo en cada validación
- Agrego actualizar_tags_stock_service para recalcular los tags automáticos después de cambios de stock
- Cambio la FK de PagoModel.venta a CASCADE (migración 0010) para que los pagos se eliminen junto con la venta
- Unifico el contexto y los includes del resumen del pedido entre checkout, envío, método de pago, confirmación, pago y pago local
- Reemplazo la tabla de detalle duplicada de pago.html por el include _resumen_pedido.html
- Paso los estilos del flujo de compra a ventas.css y elimino estilos duplicados en las plantillas
#### Tests
- Agrego una fixture autouse en project/conftest.py que fija EMAIL_BACKEND locmem, DEFAULT_FROM_EMAIL y EMAIL_COMERCIO para toda la suite, así los tests de emails no dependen del .env ni de las variables de CI y nunca envían emails reales
- Corrijo los 9 tests de emails que fallaban en CI con EMAIL_COMERCIO vacío (reembolso, transferencia y webhooks de Mercado Pago)
#### Docs
- Completo .env.example con todas las variables: Django, PostgreSQL, SMTP, Mercado Pago, seguridad HTTPS, datos del local, datos bancarios y reglas de negocio
- Agrego las variables de Mercado Pago a .env.example y documento el pago online y el webhook en el README
- Actualizo docs/DER.png con el esquema real: pagos por venta (1:N), snapshot de precios originales y de transferencia, estados de pago y variantes de color/medida como texto
- Elimino docs/manejo-de-stock-futuro.md para no duplicar la documentación de stock con contenido desactualizado
- Actualizo CHANGELOG.md con v0.19.0

---
## [v0.18.0] - 2026-09-17
### Rama: feature/proceso-compra
#### Features
- Agrego la página "Método de pago" entre envío y confirmación (Efectivo seleccionable, Mercado Pago visible pero deshabilitado) y muevo la selección de pago fuera de confirmación
- Muestro los precios según la forma de pago (precio de transferencia para efectivo) en el resumen final, el comprobante y el email de factura
- Agrego la columna "Promoción" en el detalle de venta del panel admin
- Reescribo el breadcrumb con estados actual/pasado/futuro y agrego el paso "Método de pago" (6 pasos)
#### Fixes
- Permito el ajuste de línea del nombre del producto en el resumen del pedido (quito el nowrap)
- Ajusto el ancho y abrevio el encabezado de la columna de precio de transferencia en el listado de productos del panel
- Formateo los precios que faltaban en el listado de ventas del panel y en las tarjetas de producto de la home (format_price en ambas plantillas)
---
## [v0.17.0] - 2026-09-15
### Rama: feature/proceso-compra
#### Features
- Valido el stock al confirmar la compra (raise si el stock no alcanza) y descuento el stock dentro de la misma transacción que crea la venta
- Hago snapshot del nombre del producto en cada ítem de la venta (migración 0004)
- Agrego ratelimit 5/m (por IP, POST, block) a checkout, envío y confirmación, igual que en contacto
- Agrego db_index a VentaModel.created_at (migración 0005)
- Muestro todos los ítems del resumen del pedido con scroll interno en checkout, envío y confirmación (sin el límite de 3 ni el "+ N más")
#### Fixes
- Reescribo el checkout con el patrón global de formularios (grid responsive, invalid-feedback, módulo ES) y validación AJAX con respuestas JSON, en reemplazo del checkout.js
- Alineo los max_length de dirección (100), número (6) y código postal (4) con sus validators
- Integro el radio de pago dentro del form de confirmación (fuente única, sin hidden) y unifico el contexto que se repetía en 3 ramas
- Corrijo el test engañoso de carrito vacío en checkout: ahora valida el redirect real a ver_carrito
- Quito el CP de Nogoyá y el número de WhatsApp hardcodeados en las templates (servicios permite_envio_domicilio_service y whatsapp_link_service)
- Alineo los JS del panel de ventas al patrón de alertas: confirm al modificar, contador y mensaje de vacío al eliminar, y guard defensivo en el filtro
- Elimino el CSS duplicado de los fields del checkout
#### Refactor
- Saco Mercado Pago del flujo de compra: solo efectivo para las 3 modalidades de envío (bloqueo server-side)
- Elimino el módulo "Pagos" placeholder del panel admin (view, url, template, link y test)
- Elimino el servicio muerto enviar_factura_venta_pagada_service
- Cambio la FK a producto a on_delete=PROTECT y hago que eliminar_venta_service revierta el stock (descargo la decisión al admin)
- Muevo la lógica de CP/WhatsApp a services y fuerzo módulos ES en los JS
#### Docs
- Actualizo README (módulo Checkout y Ventas sin Mercado Pago) y docs/manejo-de-stock-futuro.md (stock descontado al confirmar y revertido al cancelar; PENDIENTE como reserva sin expiración)
- Actualizo CHANGELOG.md
---
## [v0.16.0] - 2026-09-05
### Rama: feature/proceso-compra
#### Features
- Agrego campo "Número" a los datos de facturación del checkout, lo muestro en confirmación, detalle de venta y comprobante, y lo persisto con la migración 0002
- Agrego validaciones al checkout: número (solo dígitos, 1-6), código postal (4 dígitos), dirección (letras/dígitos/símbolos, 2-100), ciudad y provincia (solo letras y espacios, 2-100)
- Agrego el método de envío "Coordinar entrega" solo para CPs cercanos al local (3156, 3158, 3164 y 3100): en envío y confirmación muestra la localidad del CP y solo se puede combinar con Mercado Pago
- Agrego botón de WhatsApp en la página de pago en efectivo para coordinar horarios de retiro (reemplaza el número de teléfono por un botón verde con logo)
- Agrego ayuda desplegable "¿Para qué pedimos estos datos?" junto al título del checkout, que explica el uso de cada campo (email, teléfono, dirección, ciudad/CP y notas)
- Agrego envío de comprobante del pedido por email al cliente y a practicasaok@gmail.com al confirmar la compra (template email_factura.html, reutilizando enviar_email), dejando preparado el envío para cuando se integre la API de Mercado Pago
---
## [v0.15.0] - 2026-09-04
### Rama: feature/proceso-compra
#### Features
- Agrego app de ventas completa: modelos VentaModel y VentaItemModel (estados pendiente/confirmada/cancelada, métodos de envío y pago, snapshot de color/medida por item), migración inicial y registro en Django admin
- Agrego services de ventas: crear_venta_confirmada_service (transaccional: crea la venta con sus items, descuenta stock y vacía el carrito), get_order_context_service, gestión de datos de venta en sesión y DATOS_LOCAL
- Agrego flujo de compra de 3 pasos con formularios y servicios: checkout (datos de contacto y envío), envío (retiro local o domicilio) y confirmación (revisión + forma de pago), con redirecciones de guarda (carrito vacío o sesión incompleta)
- Agrego páginas pos-compra: pago (Mercado Pago) y pago_local (efectivo con retiro en el local), con confirmación del pedido pendiente y datos del local
- Agrego breadcrumb circular de 5 pasos (sin Inicio) y resumen lateral del pedido (sidebar sticky con línea punteada, máximo 3 productos y "+ N más") reutilizado en checkout, envío y confirmación
- Agrego botones del flujo: Continuar/Volver (checkout), Confirmar compra/Volver (confirmación) y Volver al carrito
- Preselecciono Mercado Pago en envío a domicilio y efectivo en retiro local, con subtítulos de la forma de pago actualizados por JS según la selección (checkout.js)
- Integro el carrito al flujo: breadcrumb, header con título y botón Vaciar Carrito, botones Ir a Checkout (habilitado) y Volver (gris) fuera del resumen, y card de resumen con scroll propio alineada con la primera card
- Agrego gestión de ventas al panel admin: link en el sidebar, listado con filtros y orden (ventasLista.js), detalle, modificación de estado y eliminación con confirmación, con sus JS de alertas
- Repongo el stock al cancelar una venta: señal post_save en VentaModel que revierte stock al pasar a cancelada (cubre panel-admin y Django admin) y VentaAdmin.delete_model/delete_queryset que revierten antes de borrar
- Agrego tests de ventas (servicios, vistas y señales) y del panel de ventas (restauración de stock al cancelar/eliminar)
- Agrego mapa embebido de Google Maps en pago_local (compra por efectivo)
- Quito la preselección del método de envío: el usuario elige retiro local o envío a domicilio y el botón "Continuar" queda deshabilitado hasta que lo haga, igual que la forma de pago
#### Fixes
- Corrijo el mensaje de eliminación de venta que mostraba "Venta #None eliminada." (el id se leía después del delete)
- Evito reponer stock dos veces: no se sumariza si la venta ya estaba cancelada al eliminarla
- Corrijo el scroll de la card de resumen del carrito (ya no tapa los botones) y la alineo con la primera card en desktop
- Corrijo el radio del método de envío que se deformaba en móvil: tamaño fijo (1em) y flex-shrink en las opciones de envío y pago
- Corrijo el salto de la card de forma de pago al seleccionar: la ayuda reserva siempre su espacio y muestra un texto por defecto ("Seleccioná una forma de pago.") que cambia al elegir el método, sin dejar huecos en blanco ni mover la card
#### Style
- Ajusto el espaciado de la trust bar en la home (my-5 → mt-5)
- Hago los mini-dots del breadcrumb responsivos: 3 por tramo en desktop, 2 en tablet y ninguno en móvil, compactando los círculos de las secciones en pantallas chicas
- En móvil y tablet la descripción del método de envío se muestra solo al seleccionar la opción, reservando el espacio (fade con visibility/opacity) para que la card no cambie de tamaño; en desktop siempre visible
- Compacto el campo "Notas o referencias" del checkout: una línea en móvil y dos en tablet, sobreescribiendo el alto global de textareas
- Alineo la tipografía y el posicionamiento de la card de resumen del carrito con las secciones del proceso de compra: subtotales, total y total con transferencia con las mismas clases y espaciados que el resumen de checkout/envío/confirmación
#### Refactor
- Rebalanceo la estructura HTML del carrito (botones en d-grid fuera del resumen) y la reindento igualando checkout/envío/confirmación
- Reemplazo ventas/tests.py por el paquete ventas/tests/ con __init__.py
#### Docs
- Actualizo el email de contacto del footer a practicasaok@gmail.com
- Actualizo CHANGELOG.md
---
## [v0.14.0] - 2026-08-13
### Rama: feature/panel-admin
#### Features
- Agrego módulo de administración de la tienda (app panel_admin): base.html con sidebar responsive (offcanvas en móviles), header con logout y gestión de productos (lista, detalle, creación, modificación y eliminación), consultas, referencias y pagos
- Agrego formulario de productos con imágenes en el panel (carga múltiple de imágenes, colores, medidas y tags) y sus tests
- Agrego columna Precio Transferencia en la tabla de productos del panel
- Agrego logout de panel-admin
- Agrego campo estado al modelo Consulta (pendiente/resuelta)
- Agrego consultas al panel admin: listado con filtro por estado y orden por fecha, detalle, modificación y eliminación con confirmación, con tests
- Agrego sección de referencias al panel admin (colores, medidas, categorías y subcategorías) con listados y formularios, con tests
- Agrego filtros y ordenamiento en tiempo real a las listas del panel admin (búsqueda por nombre, filtro por stock/estado/promoción y orden A-Z/Z-A)
- Agrego filtro "Con promoción" y badge de promoción en la lista de productos del panel
- Rediseño el dashboard del panel admin: KPIs (productos activos, stock bajo, consultas y placeholder de ventas), gráficos Chart.js (consultas por estado, productos por categoría y tags, promociones activas), tabla de productos con menos stock y sparklines
- Agrego scroll al primer error en los formularios de producto del panel
- Agrego alerta de éxito con redirección al cerrar
- Formateo de precios en tienda y panel: separador de miles con punto y decimal con coma (1.234.567,89) en lista y detalle de productos, carrito (incluidas las actualizaciones AJAX) y tabla/detalle del panel
- Agrego test de regresión: el tag nuevo persiste al editar un producto
#### Fixes
- Elimino del carrito los productos desactivados por el admin
- Ajusto el carrito al stock real: limito la cantidad al stock disponible por variante y elimino los items sin stock
- Elimino automáticamente las promociones 2x1/3x2 cuando el stock no alcanza para aplicarlas y notifico al admin al asignarlas sin stock suficiente
- Hago el login del panel silencioso: solo usuarios admin y sin flujo de recuperación de contraseña
- Re-habilito el botón de eliminar tras un error de red en el panel admin
- Evito desbordes por nombres largos en la card del carrito, en detalle/lista/breadcrumb de productos y del path del archivo en el formulario (FileInput)
- Corrijo bugs de selector en los estilos de formularios globales
- Corrijo el desacople visual del ícono del menú hamburguesa en celulares
- Corrijo el desborde horizontal de las tablas del panel en pantallas chicas: scroll interno en el eje X (min-width: 0 en el layout)
#### Style
- Ajusto el diseño del logout de panel admin
#### Refactor
- Organizo el código de views del panel y lo divido en decorators y services
- Elimino redirect innecesario en producto_eliminar
- Elimino 3 tests redundantes en carrito y productos: test duplicado de la señal del carrito, test tautológico del related_name y test de búsqueda sin search sin aporte de cobertura (318 tests)
---
## [v0.13.0] - 2026-08-12
### Rama: feature/home-ui
#### Features
- Agrego trust bar en la home sobre el footer con ítems de confianza (Envíos a todo el país, Pagos seguros, Atención al cliente), íconos Material Symbols en color terciario y separadores finos en desktop (responsive: en mobile se apilan)
- Agrego carrusel de productos por tag de a 4 en desktop con desplazamiento de a 1 card por click y flechas dinámicas que se ocultan al llegar a los extremos; en mobile/tablet swipe libre con el dedo y flechas ocultas
- Reemplazo las flechas del carrusel hero por indicadores cuadrados (manteniendo el auto-play)
- Centro los títulos de las secciones Destacados, Última unidad y Ofertas
- Agrego animaciones GSAP en la home con ScrollTrigger: las cards y los enlaces "Ver más" de las filas (Destacados, Última unidad, Ofertas) entran con fade + subida en cascada (stagger 0.08s, power3.out) cuando la fila entra en pantalla
- Agrego animación de entrada para los títulos de sección y el trust bar (en cascada) al hacer scroll
- Agrego efecto Ken Burns en las imágenes del hero: zoom continuo (scale 1.05 → 1.2 en 3s) que se reinicia en cada cambio de slide (`slid.bs.carousel`)
- Agrego micro-interacciones GSAP en el botón "Agregar al carrito": pulse al enviar (scale 0.96 → 1 con back.out) y pop de confirmación al éxito (scale 1.08 con yoyo repeat:1)
- Migro el botón "Subir" (btnSubir) a animación GSAP (autoAlpha + scale) dentro del ScrollTrigger existente, reemplazando el toggle de clase CSS
#### Style
- Oculto la barra de scroll horizontal de las filas de productos del index
- Aplico a las cards del index el mismo tamaño que las de la página de productos (imagen 250px, ancho 230px)
- Agrego aire vertical (py-2) a las filas para que el hover de las cards no se recorte
- Igualo el hover de las flechas al de "Ver más" (fondo terciario + ícono blanco)
- Agrego hover sutil a los indicadores del carrusel
- Hago el hero 16:9 responsivo: reemplazo `height: 600px` fijo por `aspect-ratio: 16/9` con `width: 100%` y `height: auto` para que respete el formato paisaje en todos los tamaños y no se alargue en el eje Y en móviles
- Hago el hero full-width en móviles (<768px): rompe el container y el padding de main (`width: 100vw` + `margin-left: calc(50% - 50vw)`) y quito las esquinas redondeadas; desktop sin cambios
- Quito la `transition` CSS del `.btn-subir` para que la animación quede 100% controlada por GSAP
#### Refactor
- Muevo estilos del index a utilidades de Bootstrap en los templates (position-relative, object-fit-cover, overlay del slogan, text-white, rounded-circle/bg-white en flechas, rounded-3 y fs-2 en "Ver más"), dejando el CSS solo con lo puntual
- Fusiono las dos media queries `min-width: 992px` de index.css en un solo bloque (fila-categorias y flechas `[hidden]`)
- Reemplazo la media query que ocultaba las flechas de las filas en mobile/tablet por utilidades de Bootstrap `d-none d-lg-flex` en los botones
#### Fixes
- Corrijo el overlay del slogan del carrusel que desaparecía al moverlo a utilities: inset-0 no existe en Bootstrap 5.3.0, se usa top-0 start-0 bottom-0 end-0
- Corrijo el recorte y aplanado de cards al aparecer/ocultarse las flechas: ahora reservan espacio con visibility:hidden y hay tolerancia de sub-pixel en los límites del scroll
- Corrijo el hover de las flechas que no pintaba el fondo (la clase bg-white con !important de Bootstrap lo bloqueaba)
- Corrijo el estado de stock en la home: al recargar el index, un producto agotado por el carrito volvía a mostrarse habilitado; ahora usa stock_restante (service set_stock_restante_productos) igual que en la página de productos
- Unifico la altura de las imágenes de productos del index a 250px en las tres secciones (Destacados usaba 225px)
---
## [v0.12.0] - 2026-08-09
### Rama: feature/home
#### Features
- Agrego base/services.py con obtener_productos_destacados, obtener_productos_en_oferta y obtener_productos_ultima_unidad para la home, cada sección limitada por la constante CANTIDAD_MOSTRAR (15)
- Agrego view index en base/views.py que renderiza la home con las secciones destacados, oferta y última unidad usando los servicios de base/services
#### Refactor
- La auto-asignación del tag "Última unidad" ahora aplica a productos con stock <= 2 (antes solo stock == 1)
---
## [v0.11.0] - 2026-08-05
### Rama: feature/carrito-model
#### Features
- Agrego campos precio_final y precio_transferencia_final a ProductoModel
- Actualizo servicios y filtros para usar precio_transferencia_final
- Actualizo vistas y templates para usar precios finales y ordenar productos sin stock al fondo
- Agrego modelos CarritoModel y CarritoItemModel (OneToOne a usuario, snapshot de color/medida, unique_together, cantidad positiva) y migración inicial
- Agrego señal post_save que crea el carrito automáticamente al registrar un usuario
- Agrego services.py del carrito: get_o_crear_carrito_service, agregar_item_service, actualizar_cantidad_service, eliminar_item_service, vaciar_carrito_service, calcular_precios_item_service (2x1, 3x2, % OFF) y get_carrito_context_service
- Agrego views del carrito con respuestas JSON: ver_carrito, agregar_al_carrito, actualizar_cantidad, eliminar_item y vaciar_carrito
- Agrego urls.py de carrito y enrutado en urls del proyecto
- Agrego template carrito.html responsive con resumen, promociones y controles de cantidad
- Agrego estáticos del carrito: carrito.js (fetch con CSRF, spinners, actualización en el lugar) y carrito.css
- Agrego tests con pytest para carrito (57 tests): modelos, señal, servicios y vistas
- Integro carrito en frontend: forms de lista/detalle apuntan a /carrito/agregar/ con color y medida, icono de carrito siempre visible en header, alerta infoLoginAlertRedirect para no autenticados
- Agrego login case-insensitive: get_by_natural_key normaliza email a minúsculas
- Agrego redirect con ?next en login para volver a la página de origen
- Agrego mensaje genérico de email duplicado en registro (evita enumeración de cuentas)
- Agrego superuser solo local con variable CREATE_SUPERUSER en entrypoint.sh
- Agrego validación de cantidad inválida en el carrito (400 sin filtrar errores de Python)
- Agrego SRI (integrity + crossorigin) a los scripts CDN en base.html
- Corrijo XSS en buscador reemplazando innerHTML por textContent
#### Style
- Aumento padding de secciones de páginas legales (p-2 a p-3)
#### Fixes
- Arreglo errores de sintaxis en buscador.js (punto y coma y llave faltante)
- Actualizo tests para usar Decimal y get_or_create en cálculos de precios finales
- Arreglo warnings de GSAP por targets ausentes
- Elimino ruta y vista duplicada cambios_y_devoluciones en app base
- Agrego año dinámico en footer con {% now %} y abro links de redes sociales en nueva pestaña (target=_blank)
- Valido stock global por producto sumando todas las variantes al agregar o actualizar items del carrito
- Muestro stock restante (stock - carrito del usuario) en lista y detalle de productos, con botón deshabilitado cuando no queda
- Bloqueo el botón de aumentar del carrito según el stock disponible por item (stock - otras variantes) y recalculo los botones de todas las variantes al actualizar o eliminar un item
- Actualizo el botón a "Sin stock" en lista y detalle al agregar al carrito sin necesidad de recargar la página
#### Chore
- Limpio .gitattributes para solo manejar archivos .sh
#### Docs
- Agrego docs/manejo-de-stock-futuro.md con diseño a futuro para app ventas (modelo tipo MercadoLibre)
---
## [v0.10.0] - 2026-06-29
### Rama: feature/views-productos
#### Features
- Agrego modelos ProductoModel y ProductoImagenModel con auto-asignación de tags (sin_stock, destacado, oferta, ultima_unidad, nuevo)
- Agrego services.py con get_productos_activos, aplicar_filtros (categoria, color, precio, orden), get_producto_por_slug y get_contexto_filtros
- Agrego vistas de lista con paginación y detalle de producto
- Agrego urls.py con rutas para lista, detalle, filtros por categoría y subcategoría
- Agrego enrutado de urls de productos en urls del proyecto
- Agrego templates lista.html (221 líneas) y detalle.html (114 líneas) con Bootstrap 5
- Agrego estáticos: productos.css (59 líneas), detalle.js, filtros.js, lista.js (44 líneas total), logo_default img
- Agrego migraciones para campo destacado y precio_transferencia
- Agrego tests con pytest (39 tests): 17 modelos, 11 servicios, 10 vistas, 1 context processor
- Agrego 7 tests para vistas de búsqueda (resultados_busqueda y buscar_productos_json)
- Agrego 5 tests para vistas del footer en base (faqs, terminos_y_condiciones, politicas_de_privacidad, cambios_y_devoluciones, nuestra_historia)
- Agrego conftest.py con fixtures reutilizables para categoria, subcategoria, color, medida, tag y producto
- Registro modelos en admin.py
- Agrego constante PRODUCTOS_POR_PAGINA para paginator
- Actualizo enlaces de productos en header.html dinámicamente
- Actualizo número de teléfono de botón flotante WhatsApp
- Agrego funciones successToast y errorToast en alertas.js
- Agrego estilos para form-check con color terciario en globalStyles.css
- Agrego botón agregar al carrito con spinner en listado y detalle de productos
- Agrego visualización de promociones (porcentaje OFF, precio tachado) en listado y detalle
- Agrego script agregarCarritoForm.js para manejo del formulario del carrito
- Agrego vistas de búsqueda: endpoint JSON con top 4 resultados y página de resultados paginada
- Agrego barra de búsqueda con autocompletado: JS debounce 300ms, dropdown con imagen y precio, navegación por teclado
#### Style
- Oculto spiners numéricos en inputs
#### Fixes
- Corrijo fixture subcategoria_data para crear SubcategoriaModel en DB (evita IntegrityError en 26 tests)
- Corrijo producto_data_completa para usar subcategoria_data como FK directo
- Corrijo FakeRequest en test_services.py: uso QueryDict en vez de dict (soporta .getlist())
- Corrijo URLs con namespace 'productos:' inexistente en detalle.html
- Corrijo test de orden inválido usando .update() para sortear auto_now_add
- Corrijo visibilidad de la barra de búsqueda en páginas de productos: reemplazo namespace por nombres de vista
- Corrijo ancho del dropdown de búsqueda en pantallas LG+: envuelvo input-group en contenedor position-relative
- Limpio imports no usados en conftest.py (timedelta, timezone, ProductoImagenModel)
#### Chore
- Reemplazo productos/tests.py por paquete productos/tests/ con __init__.py
--- 

## [v0.9.0] - 2026-06-29
### Rama: feature/legales-e-historia
#### Features
- Creación de páginas Cambios y Devoluciones, Políticas de privacidad, Términos y Condiciones y nuestra historia
- Estilos personalizados para los templates
- Vinculación de enlace en el footer a la vista correspondiente
---

## [v0.8.0] - 2026-06-18
### Rama: feature/faqs-locales
#### Features
- Creación de página de FAQs con acordeón de preguntas organizadas por categorías (Envíos, Pago, Devoluciones)
- Estilos personalizados para el acordeón de FAQs (faqs.css)
- Vinculación del enlace "FAQs" en el footer a la vista correspondiente
---

## [v0.7.0] - 2026-06-18
### Rama: feature/modelos-productos
#### Features
- Agrego modelos para app Productos, migracion y registro de modelos en Admin
- Agrego configuracion de Media en settings y urls del proyecto
- Agrego Pillow para las imagenes
- Agrego .gitattributes para forzar LF en archivos .sh
- Agrego boton flotante de WhatsApp
- Agrego boton para scrollear al inicio
- Agrego email en footer
- Agrego context processor para categorias en el menu
- Agrego menu dinamico de categorias, barra de busqueda condicional y bullets en subcategorias
---

## [v0.6.0] - 2026-06-17
### Rama: feature/usuarios
#### Features
- Agrego modelo UsuarioModel con UsuarioManager y save() para normalizar email
- Creo migracion inicial de UsuarioModel
- Registro UsuarioModel en admin.py
- Agrego formularios de autenticacion: RegistroForm, LoginForm, LoginAdminTiendaForm, CustomPasswordResetForm, CustomSetPasswordForm
- Agrego vistas de autenticacion con respuestas JSON para AJAX
- Agrego URLs de autenticacion (/login/, /registro/, /login-admin-tienda/, /logout/, /password-reset/)
- Agrego templates de autenticacion (login, registro, login_admin_tienda, password_reset y derivados)
- Agrego estilos y scripts de autenticacion (auth.css, authForms.js, validacionesAuth.js)
- Agrego templates de email para password reset
- Configuro AUTH_USER_MODEL, LOGIN_* / LOGOUT_* y EmailBackend en settings
- Integro URLs de usuarios en project/urls.py
- Agrego SweetAlert2 global en base.html
- Agrego login/logout con POST en header.html
- Agrego estilos globales .btn-enviar para button y a en globalStyles.css
- Agrego tests con pytest para app usuarios (modelos, formularios, vistas - 38 tests)
- Agrego script create_superuser.py para entrypoint
- Registro ConsultaModel (app base) en admin.py
#### Fixes
- Muevo alertas.js de base/static/base/js/ a static/js/ (ruta compartida)
- Corrijo selector CSRF y limpio estilos en contacto
#### Chore
- Actualizo .env.example y docker-compose.yml
---

## [v0.5.0] - 2026-06-14
### Rama: feature/contacto
#### Features
- Agrego formulario de Consulta
- Agrego modelo Consulta y migraciones
- Agrego estilos de contacto
- Agrego alertas.js (SweetAlert2)
- Agrego envio de formulario, manejo de errores y validaciones de contacto
- Agrego template, view y url para Contacto
- Agrego Test con Pytest para app base (Iniciales)
- Agrego pipeline de CI con GitHub Actions para ejecutar Test y Template de PR
- Agrego django-ratelimit al proyecto
- Agrego configuraciones de email en settings.py
- Agrego template email_consulta
- Agrego variables de ejemplo para email y pgadmin (docker-compose)
- Agrego servicio enviar_email con logs
- Agrego ratelimit de 5 post por minuto y envio de email en view contacto
- Agrego test de ratelimit, servicio enviar_email y actualizo test_flujo_contacto_valido
- Agrego estilos generales de inputs, estilos de footer/header y enlace activo en globalStyles.css
- Modifico animaciones con ScrollTrigger y nuevas transiciones en animaciones.js
- Agrego import de GSAP (ScrollTrigger) y actualizo etiqueta main con estilos Bootstrap
- Agrego enlace activo en enlaces de footer
- Agrego resize de barra de busqueda y enlace activo en header
- Agrego servicio pgAdmin a docker-compose
#### Fixes
- Arreglo bug de urls de apps no utilizadas en urls.py del proyecto
- Actualizo servicio pgadmin en docker-compose.yml
- Arreglo bug de btn-enviar disabled en css y js en Contacto
- Arreglo bug de credenciales email para test en CI
- Arreglo bug de credencial Email_Port para test en CI
#### Style
- Cambio de color spinner de boton disabled en contacto
#### Docs
- Actualizo error de nomenclatura en Changelog.md
---

## [v0.4.0] - 2026-06-11
### Rama: feature/setup-apps
#### Features
- Agregado de aplicaciones: base, usuarios, productos, carrito, ventas
- Configuración de apps en settings.py y enrutado en urls.py general
- Agregado de templates base: base.html, header.html, footer.html
- Agregado de estilos globales (globalStyles.css)
- Agregado de animaciones iniciales (animaciones.js)
- Agregado de imágenes para Header, Footer y favicon
#### Fixes
- Arreglado de paleta de colores y globalStyles.css
---

## [v0.3.0] - 2026-06-09
### Rama: develop
#### Features
- Agregado de conexión a base de datos PostgreSQL
- Actualización de requirements.txt
- Agregado de requirements.txt
- Agregado de variables de entorno de ejemplo (PostgreSQL)
- Agregado de AGENTS.md y skills personales para el proyecto
- Agregado de README.md con instrucciones de instalación y uso
- Agregado de directorio docs/ con DER
#### Fixes
- Arreglo de bug de CMD y actualización de versión de Python en Dockerfile
- Arreglo de bugs en docker-compose

#### Refactor
- Actualización de AGENTS.md
---

## [v0.2.0] - 2026-06-03
### Rama: feature/setup
#### Features
- Agregado de CHANGELOG vacío
- Agregado de docker-compose file
- Agregado de proyecto Django inicializado
- Agregado de Dockerfile para producción
- Agregado de .env.example

#### Docs
- Actualización de .gitignore

#### Refactor
- Actualización de ubicación de Dockerfile
---

## [v0.1.0] - 2026-06-03
### Rama: main
#### Features
- Agregado de README.md
- Agregado de .gitignore
---
