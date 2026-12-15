# Raíces y Surcos — v5 lista para vender/publicar

Versión vendible de la web de alquiler de trajes de Aguaytía.
Construida sobre la v4 (mismo diseño, catálogo y fotos); las versiones
anteriores en `Downloads/raices-y-surcos-web*` quedan intactas.

## Qué trae la v5 (respecto a la v4)

**Para vender y atraer publicidad**
- 6 espacios publicitarios vendibles con altura reservada (sin CLS):
  2 leaderboards (superior y cierre con foco en negocios locales) y
  4 in-feed en el catálogo (cada 15 productos). Detalle y activación
  en `PUBLICIDAD.md`.
- Metadatos sociales completos (Open Graph/Twitter), `theme-color`,
  favicon (`favicon.svg`) y datos estructurados JSON-LD de negocio
  local (Store, dirección Jr. Aguaytía 126, teléfono) para SEO.
- Textos alternativos descriptivos en las 4 tarjetas de categoría
  (antes vacíos).

**Calidad (misma estética, sin romper el diseño)**
- El filtro del catálogo ya no cuenta los anuncios como trajes y los
  oculta al filtrar por categoría (`main.js`).
- Versión de caché nueva (`?v=20261214`) en CSS/JS/imágenes.

El generador sigue siendo la fuente de verdad: editá
`tools/index.template.html` + `tools/build_page.py` y regenerá con
`python tools/build_page.py` (requiere Pillow y las fotos fuente en
`Downloads\pagina web\*.jpeg`, 174 archivos, como en la v4).

## Publicar (Hostinger/Apache)

1. Subí todo el contenido de esta carpeta a `public_html`.
2. ` .htaccess` ya está incluido (caché, gzip, MIME WebP, headers de
   seguridad). Con dominio y SSL activos, descomentá el bloque HTTPS.
3. Ajustá `og:image`/`twitter:image` a la URL absoluta final
   (hoy son rutas relativas, marcadas con comentario en el `<head>`).

## Personalizar

- **Número de WhatsApp:** constante `WA_NUMBER` en
  `tools/build_page.py` (genera los links del catálogo) y reemplazo
  global de `51995783959` en `tools/index.template.html` (links fijos
  de hero/contacto) y en `main.js` (valor por defecto del formulario).
  Después regenerá con el builder.
- **Precios:** el catálogo no muestra precios por diseño (se cotizan
  por WhatsApp según traje y fecha); no se inventó ninguno.
- **Análisis de visitas:** si se instala (Plausible/GA), pegar el
  snippet en el `<head>` de la plantilla y regenerar.

## Verificación realizada (esta máquina)

- Generador: 71 productos (20 alegóricos, 16 danzas, 14 patrióticos,
  21 infantiles), 75 WebP, 6 slots publicitarios en el HTML final.
- Chequeo determinístico de la skill `diseno-web`: PASS (lang, viewport,
  título, h1 único, sin alt vacíos, sin placeholders `%%` pendientes).
- Capturas reales (Chrome vía CDP, con espera a que terminen las
  animaciones) de hero, catálogo, mobile y **cada tipo de anuncio**
  (superior, in-feed ×2 tamaños, final), en `evidencia/`.
  Bug cazado y corregido en el proceso: el texto marcador de los
  slots no se veía por depender de `:empty`; pasó a texto real.
- Límite honesto: las capturas mobile son a 500px (mínimo del modo
  headless/emulación); el layout es fluido sin anchos fijos, pero la
  revisión en un teléfono real queda a cargo del comprador.
