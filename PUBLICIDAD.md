# Espacios publicitarios — Raíces y Surcos (v5)

La v5 trae **6 espacios publicitarios vendibles**, ya ubicados y con altura
reservada (no mueven el layout al cargar: sin CLS). Cada uno es un
`<div class="ad-body" data-ad-slot="...">` con un texto marcador: para
activarlo se reemplaza ese texto por el código del anuncio.

## Inventario

| # | `data-ad-slot` | Dónde va | Tamaño sugerido | Ideal para |
|---|---|---|---|---|
| 1 | `leaderboard-superior` | Tras el hero y el marquee, antes de «Nosotros» | 970×90 / 728×90 (responsive) | Anunciante general / AdSense |
| 2–5 | `catalogo-infeed-1` … `4` | Dentro del catálogo, cada 15 productos | 300×250 (responsive) | AdSense in-feed, promos propias |
| 6 | `leaderboard-final` | Cierre, antes del footer | 970×90 / 728×90 (responsive) | **Negocios locales de Aguaytía** («Tu negocio aquí») |

## Cómo activar un espacio

1. Abrí `index.html` (y `tools/index.template.html` para que sobreviva a
   una regeneración con `tools/build_page.py`).
2. Buscá el `data-ad-slot` que querés activar.
3. Reemplazá el texto interior del div por el código del anunciante, ej.:

```html
<div class="ad-body" data-ad-slot="leaderboard-final">
  <!-- código del anunciante / AdSense aquí -->
</div>
```

Para AdSense: el `<ins class="adsbygoogle">` que entrega la plataforma
debe ocupar el `.ad-body` (ya tiene `margin-inline:auto` vía CSS).
Para venta directa a un negocio local: una imagen enlazada de
970×90 (o 728×90) funciona tal cual, sin scripts de terceros.

## Reglas ya aplicadas (a mantener)

- **Etiquetados:** todos llevan el rótulo «PUBLICIDAD» visible.
- **Sin saltos de layout:** alturas mínimas reservadas en CSS
  (`.ad-leaderboard .ad-body { min-height: 90px }`,
  `.ad-card .ad-body { min-height: 250px }`).
- **Los in-feed no cuentan como productos:** el filtro del catálogo
  (`main.js`) solo cuenta tarjetas con `data-category` y oculta los
  anuncios cuando se filtra por categoría («Mostrando 71 trajes»
  sigue siendo exacto).
- **Sin popups ni sticky ads:** el único elemento fijo es el botón
  flotante de WhatsApp, que es conversión del negocio, no publicidad.
- **Regenerar no borra anuncios:** los in-feed los genera
  `tools/build_page.py` (cada 15 productos) y los fijos viven en la
  plantilla. Si editás `index.html` a mano, replicá el cambio en
  `tools/index.template.html`.

## Qué hace atractiva a la página para anunciantes

- 71 productos reales con foto, en 4 categorías buscadas (alegóricos,
  danzas, patrióticos, infantiles) — tráfico con intención de compra/alquiler.
- Posicionamiento local listo: SEO con datos del negocio (JSON-LD
  `Store`), Open Graph para compartir, y un espacio pensado para
  sponsors locales de Aguaytía/Padre Abad.
- Rendimiento cuidado: WebP con lazy-load y dimensiones reservadas
  (buen Core Web Vitals, mejor subasta publicitaria).

> Nota honesta: el volumen de visitas depende del hosting, el dominio
> y el SEO posterior; esta versión deja la página lista para monetizar,
> no garantiza tráfico por sí sola.
