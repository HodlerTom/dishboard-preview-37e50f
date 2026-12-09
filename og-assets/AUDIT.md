# Auditoría de OG images · mydishboard.com · 09/12/2026

Fuente: sitemap.xml (54 URLs) + rutas extra del repo (/demo-punto-y-aparte, /r/demo, /reporte/pedir, /reporte/V5lNNT). En total, 58 rutas que responden 200. Las imágenes bajadas están en `img/` y todas las miniaturas en `contact-sheet.png`. Los datos crudos de cada ruta están en `pages.json`.
Repo: origin/main cf99fa36 (06/12). Sistema actual: `src/lib/seo/og-pages.ts` + `src/components/seo/og-card.tsx` + `scripts/generate-og.mjs` → PNG estáticos en `public/og/`. La default sale de `socialMetadata()` en `src/app/layout.tsx`, que apunta a un PNG en el bucket de Supabase `onBoardingEmailImages/opengraph.png`, fuera del repo.

Responden 404 aunque se buscaron: /alternativas, /datos (índice), /precios, /en/guides y /reporte/demo. Esta última existe en el repo pero en vivo da 404 y no está en el sitemap.

Medidas: las 18 imágenes miden 1200×630 y pesan entre 45 y 100 KB. La excepción es la default, que pesa 212 KB y es PNG con canal alfa. Las que tienen imagen declaran og:image:width/height 1200×630.

Logo: todas usan el logo actual (plato + "dishboard"). Si se aprueba el logo B (#1F2422), hay que regenerar todas. Las de `public/og` se rehacen juntas con el script. /reporte/* y /r/demo dibujan el logo aparte.

## Urgentes

| Ruta | Cómo se genera | Estado | Motivo |
|---|---|---|---|
| / y /en | default (Supabase, layout) | cambiar | La home se comparte con "Que una reseña injusta no te cueste clientes": no tiene nada de plata ni de tiempo, lleva "¿TE SUENA?" y repite la imagen de la guía de reseñas injustas |
| /diagnostico-maps | default | cambiar · **ya en curso** | Usa la default de reseña injusta y no tiene nada que ver con el diagnóstico |
| /datos/resenas-sin-responder-caba, /datos/resenas-google-costa-atlantica-pretemporada-2026, /en/data/google-reviews-atlantic-coast-preseason-2026, /datos/estadisticas-resenas-online-2026 | default | cambiar | Son las páginas pensadas para prensa y para compartir, y salen con la default. Desperdician el dato fuerte de cada una (93% sin respuesta, más de la mitad en temporada) |
| /marketing-gastronomico, /mar-del-plata, /pinamar-carilo, /villa-gesell | default | cambiar | Las landings por ciudad salen con la default y no muestran la ciudad |
| 22 guías sin imagen: /guias/pedir-resenas-google-clientes, cuantas-resenas-necesita-restaurante-ia-google, menu-google-maps-restaurante, responder-resenas-con-ia, posicionar-restaurante-google-maps, horarios-google-maps-restaurante, cambiar-nombre-negocio-google-maps, fotos-google-maps-restaurante, agregar-restaurante-google-maps, verificar-ficha-google-restaurante, ficha-google-suspendida-restaurante, resenas-google-desaparecen, dar-acceso-ficha-google-restaurante, publicaciones-google-restaurante, estadisticas-ficha-google-restaurante, link-resenas-google-restaurante, restaurante-no-aparece-google-maps, cambiar-direccion-restaurante-google-maps, tarjeta-nfc-resenas-google, comprar-resenas-google-riesgos, eliminar-ficha-duplicada-google-maps, reservas-google-maps-restaurante | ninguna (el `openGraph` de la página pisa al del layout y no trae `images`; twitter `summary`) | falta | Al compartirlas en WhatsApp o X aparece una tarjeta chica, sin foto. La de NFC, cuando se haga, conviene apuntarla a QR |
| /guias/elegir-herramienta-resenas-restaurantes, /guias/cuanto-vale-media-estrella-google, /en/guides/what-half-a-star-is-worth-on-google | default | cambiar | Son guías con la default de reseña injusta y el texto no coincide con la página |
| /gestion-resenas-restaurantes | estático `public/og/gestion-resenas.png` | cambiar | Dice "gestioná todo desde un panel" y "1 panel", pero Dishboard ya no tiene panel. Además pone juntos "clientes satisfechos → reputación" y "detectá malas experiencias", que roza el gating |
| /qr-resenas-google-restaurantes | estático `qr-resenas.png` | cambiar | "Pedí feedback… enterate en privado cuando algo salió mal" junto al QR de reseñas no es copy neutral. Tampoco habla de plata ni de tiempo |
| /responder-resenas-google-restaurantes | default | cambiar | Es una landing de servicio y sale con la default. Su texto ("Dishboard aprende… respondé manualmente") además es de la etapa con plataforma |

## Conviene

| Ruta | Cómo se genera | Estado | Motivo |
|---|---|---|---|
| /casos/mit-google-maps | estático `caso-mit-google-maps.png` | cambiar | El dato 15→101 está bien, pero "convirtió clientes satisfechos en reputación" choca con el copy neutral y no habla de plata (salón lleno, cubiertos) |
| /sobre-dishboard | estático `sobre-dishboard.png` | cambiar | "Tecnología gastronómica" va contra la idea de servicio hecho por nosotros. El resto está bien |
| /prensa | estático `prensa.png` | cambiar | El dato gigante "Prensa" repite el título y no aporta. Mejor el logo del Río Negro o una cita |
| /contacto, /reporte/pedir | default | cambiar | Les alcanza con la nueva default (cuando se cambie la default ya quedan bien) |
| /reporte/[shortCode] (ej. V5lNNT) | dinámica (JPEG en Storage, respaldo `opengraph-image/route.ts`) | ok · logo | Está bien: nombre del local, puntaje y podio. Solo cambia el logo si se aprueba el B |
| /r/demo | dinámica `r/[shortCode]/opengraph-image` | ok · logo | Está bien y es noindex. Solo el logo |
| /demo-punto-y-aparte | estático `demo-punto-y-aparte.png` | ok · logo | noindex. Solo el logo |

## Ok (solo regenerar si cambia el logo)

| Ruta | Cómo se genera | Estado | Motivo |
|---|---|---|---|
| /guias | estático `guias.png` | ok | Clara, coincide con la página |
| /guias/google-maps-resenas-restaurantes | estático | ok | Coincide |
| /guias/responder-resenas-google-restaurantes | estático | ok | Coincide |
| /guias/reglas-google-resenas-restaurantes | estático | ok | Coincide |
| /guias/checklist-google-business-profile-restaurantes | estático | ok | Coincide |
| /guias/google-maps-vs-instagram-restaurantes | estático | ok | Coincide |
| /guias/resenas-falsas-injustas-restaurantes | estático | ok | Coincide (hoy la default la duplica; se arregla al cambiar la default) |
| /metodologia | estático | ok | Coincide |
| /autores/matias-goya | estático | ok | Coincide |
| /privacy, /terms | default | ok | Les alcanza con la nueva default |

## Lectura en miniatura (WhatsApp, unos 360 px de ancho)
- Los títulos se leen en todas.
- Los subtítulos y el logo no se leen; el "dishboard" del header queda ilegible. Para la marca no alcanza con el logo chico arriba a la izquierda.
- Cuando WhatsApp muestra la vista cuadrada chica, recorta el centro y el título (que va a la izquierda) queda cortado. En las nuevas, el mensaje principal tiene que entrar en el centro.

## Propuesta
1. **Nueva default del sitio**, hecha a mano: plata y tiempo, más el logo B. Pasa a `public/og/` dentro del repo, ya no en el bucket de Supabase, y pesa menos de 150 KB. Con eso ya quedan bien /contacto, /reporte/pedir, /privacy y /terms.
2. **Un template único para guías con el título dinámico**, que sale del `ogTitle` de cada guía, más un helper de metadata compartido para que ninguna guía vuelva a salir sin imagen (agrega `images` + `summary_large_image`). Cubre las 22 sin imagen, las 3 con default, y de paso unifica las 6 que ya tienen.
3. **El mismo template en variante "dato" para /datos/*** (4 páginas, ES y EN), con la cifra principal de cada estudio, **y en variante ciudad para las 4 landings de costa**.
4. **A mano para las páginas clave:** home (ES y EN), /diagnostico-maps (ya en curso), /gestion-resenas-restaurantes, /qr-resenas-google-restaurantes y el caso de MIT Cariló, todas con el ángulo de plata y tiempo y copy neutral. Opcional: /responder-resenas-google-restaurantes y /sobre-dishboard.
5. **Cambio de logo:** cuando se apruebe el B, cambiarlo en `og-card.tsx` y correr `generate-og.mjs` una vez. Aparte hay que tocar el dibujo de /reporte/* y /r/demo.
