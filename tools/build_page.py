#!/usr/bin/env python3
"""
Dev-time builder (NOT shipped at runtime logic): converts the selected
source photos to WebP, writes assets/credits.json and generates the
static index.html from tools/index.template.html with hardcoded cards.

Run:  python tools/build_page.py
Source photos (read-only): C:\\Users\\USER\\Downloads\\pagina web\\*.jpeg sorted by name.
"""
import html
import json
import pathlib
import urllib.parse

from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(r"C:\Users\USER\Downloads\pagina web")
IMG_DIR = ROOT / "assets" / "img"
WA_NUMBER = "51995783959"

CATEGORIES = {
    "alegoricos": "Alegóricos",
    "danzas": "Danzas y típicos",
    "patrioticos": "Patrióticos y uniformes",
    "infantiles": "Infantiles y personajes",
}

# (source_index_in_sorted_glob, slug, display_name, category_key)
CATALOG = [
    # --- Alegóricos de festival ---
    (57, "alegorico-plumas-rojas", "Traje alegórico de plumas rojas", "alegoricos"),
    (54, "alegorico-capa-ilustrada", "Traje alegórico con capa ilustrada", "alegoricos"),
    (55, "alegorico-rosa-fucsia", "Traje alegórico rosa y fucsia", "alegoricos"),
    (56, "alegorico-tigre-dorado", "Traje alegórico de tigre dorado", "alegoricos"),
    (59, "alegorico-penacho-verde", "Traje alegórico verde con penacho grande", "alegoricos"),
    (61, "alegorico-geometrico-escenario", "Traje alegórico geométrico de escenario", "alegoricos"),
    (62, "alegorico-tigre-escenario", "Traje alegórico de tigre en escenario", "alegoricos"),
    (66, "alegorico-capa-paisaje", "Traje alegórico con capa de paisaje", "alegoricos"),
    (69, "alegorico-capa-roja", "Traje alegórico con capa roja", "alegoricos"),
    (70, "alegorico-panel-rosa", "Traje alegórico rosado con panel", "alegoricos"),
    (72, "alegorico-pasarela-azul", "Traje alegórico azul de pasarela", "alegoricos"),
    (73, "alegorico-verde-amarillo", "Traje alegórico verde y amarillo", "alegoricos"),
    (74, "alegorico-panel-multicolor", "Panel alegórico multicolor", "alegoricos"),
    (77, "alegorico-azul-verde", "Traje alegórico azul y verde", "alegoricos"),
    (80, "alegorico-escudo-geometrico", "Traje alegórico con escudo geométrico", "alegoricos"),
    (82, "alegorico-alas-doradas", "Traje alegórico de alas doradas", "alegoricos"),
    (84, "alegorico-capa-roja-rio", "Traje alegórico con capa roja junto al río", "alegoricos"),
    (87, "alegorico-penacho-rojo", "Traje alegórico de penacho rojo junto al río", "alegoricos"),
    (40, "alegorico-cascada", "Traje alegórico rojo junto a la cascada", "alegoricos"),
    (43, "alegorico-dorado", "Traje alegórico dorado de presentación", "alegoricos"),
    # --- Danzas y típicos ---
    (7, "danza-penachos-plateados", "Danza con penachos plateados en grupo", "danzas"),
    (8, "danza-vestidos-rojos", "Vestidos rojos de danza en grupo", "danzas"),
    (9, "danza-naranja-negro", "Traje de danza naranja y negro en grupo", "danzas"),
    (10, "danza-grupo-colorido", "Grupo de danza con trajes coloridos", "danzas"),
    (12, "danza-blanco-rojo", "Traje blanco y rojo de danza en grupo", "danzas"),
    (13, "danza-dorada-grupo", "Traje dorado de danza en grupo", "danzas"),
    (15, "danza-verde-neon", "Traje verde neón de carnaval en grupo", "danzas"),
    (17, "danza-tribal-roja", "Traje tribal de danza en grupo", "danzas"),
    (18, "danza-fogata", "Danza junto a la fogata", "danzas"),
    (21, "danza-paja", "Traje de paja de danza en grupo", "danzas"),
    (47, "danza-verde-plaza", "Danza verde en la plaza", "danzas"),
    (49, "danza-verde-fiesta", "Danza verde en fiesta", "danzas"),
    (105, "vestido-turquesa-flores", "Vestido turquesa bordado de flores", "danzas"),
    (109, "traje-rojo-blanco", "Traje rojo y blanco de danza", "danzas"),
    (170, "pollera-rosada", "Pollera rosada con blusa floreada", "danzas"),
    (171, "traje-andino", "Traje andino en presentación nocturna", "danzas"),
    # --- Patrióticos y uniformes ---
    (20, "comando-militar", "Comando / militar infantil", "patrioticos"),
    (22, "policia-reflectivo", "Policía reflectivo infantil", "patrioticos"),
    (23, "virrey", "Virrey", "patrioticos"),
    (24, "bombero-reflectivo", "Bombero reflectivo infantil", "patrioticos"),
    (25, "fap", "FAP · Fuerza Aérea del Perú infantil", "patrioticos"),
    (26, "jose-san-martin", "José de San Martín infantil", "patrioticos"),
    (27, "marina", "Marina infantil", "patrioticos"),
    (28, "simon-bolivar", "Simón Bolívar infantil", "patrioticos"),
    (29, "policia", "Policía infantil", "patrioticos"),
    (30, "husares-junin", "Húsares de Junín infantil", "patrioticos"),
    (37, "usarina", "Usarina infantil", "patrioticos"),
    (38, "inka", "Inka infantil", "patrioticos"),
    (39, "madre-patria", "Madre Patria infantil", "patrioticos"),
    (41, "miguel-grau", "Miguel Grau infantil", "patrioticos"),
    # --- Infantiles y personajes ---
    (85, "spiderman-nino", "Spider-Man (niño)", "infantiles"),
    (86, "dinosaurio-nino", "Dinosaurio verde (niño)", "infantiles"),
    (88, "mono-nino", "Mono (niño)", "infantiles"),
    (90, "vaca-nino", "Vaca (niño)", "infantiles"),
    (93, "sonic-nino", "Sonic (niño)", "infantiles"),
    (94, "elsa-nina", "Vestido azul de Elsa (niña)", "infantiles"),
    (95, "hulk-nino", "Hulk (niño)", "infantiles"),
    (97, "batman-nino", "Batman (niño)", "infantiles"),
    (99, "capitan-america-nino", "Capitán América (niño)", "infantiles"),
    (107, "mujer-maravilla", "Mujer Maravilla", "infantiles"),
    (108, "princesa-sofia", "Vestido de princesa Sofía", "infantiles"),
    (110, "vestido-azul-elsa", "Vestido azul de Elsa", "infantiles"),
    (111, "princesa-rosa", "Vestido rosado de princesa", "infantiles"),
    (112, "tutu-lunares", "Tutú rosado de lunares", "infantiles"),
    (113, "enfermera", "Disfraz de enfermera", "infantiles"),
    (115, "vaca-bebe", "Enterizo de vaca", "infantiles"),
    (129, "uniforme-patrulla", "Uniforme de patrulla canina", "infantiles"),
    (153, "minnie", "Minnie Mouse", "infantiles"),
    (163, "jazmin", "Jazmín", "infantiles"),
    (165, "ladybug", "Ladybug", "infantiles"),
    (166, "vaca-lola", "Vaca Lola con tutú", "infantiles"),
]

# Extra (non-catalog) photos: (source_index, slug, alt)
EXTRA = [
    (58, "tienda-raices", "Tienda Raíces y Surcos en Jr. Aguaytía 126, Aguaytía"),
    (6, "diploma", "Diploma de reconocimiento a la Asociación Cultural Raíces y Surcos"),
    (2, "trofeo", "Trofeo por participación en la Velada Literaria de Aguaytía 2024"),
    (5, "grupo-aguaytia", "Niños con trajes verdes de danza en Aguaytía"),
]


def convert(src_path: pathlib.Path, slug: str, title: str, max_w: int = 900, quality: int = 80) -> dict:
    dst = IMG_DIR / f"{slug}.webp"
    with Image.open(src_path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        w, h = im.size
        if w > max_w:
            im = im.resize((max_w, round(h * max_w / w)), Image.LANCZOS)
        im.save(dst, "WEBP", quality=quality, method=6)
    # Own business photos (not stock): creator/license point to the shop itself;
    # foreign_landing_url/license_url stay empty because there is no external source.
    return {"src": f"assets/img/{slug}.webp", "title": title,
            "creator": "Raíces y Surcos",
            "license": "© Raíces y Surcos — foto propia del negocio",
            "license_url": "", "foreign_landing_url": "",
            "source": src_path.name, "width": w, "height": h,
            "bytes": dst.stat().st_size}


def wa_link(name: str) -> str:
    msg = f'Hola, Raíces y Surcos. Quiero alquilar: {name}. ¿Está disponible?'
    return f"https://wa.me/{WA_NUMBER}?text={urllib.parse.quote(msg)}"


def main() -> None:
    imgs = sorted(SRC.glob("*.jpeg"))
    assert len(imgs) == 174, f"Expected 174 source photos, found {len(imgs)}"
    slugs = [s for _, s, _, _ in CATALOG] + [s for _, s, _ in EXTRA]
    assert len(slugs) == len(set(slugs)), "Duplicate slug!"
    idxs = [i for i, _, _, _ in CATALOG] + [i for i, _, _ in EXTRA]
    assert len(idxs) == len(set(idxs)), "Duplicate source index!"

    IMG_DIR.mkdir(parents=True, exist_ok=True)
    credits = {}
    for idx, slug, name, _cat in CATALOG:
        credits[slug] = convert(imgs[idx], slug, name, max_w=900)
    for idx, slug, alt in EXTRA:
        credits[slug] = convert(imgs[idx], slug, alt, max_w=1200)

    (ROOT / "assets" / "credits.json").write_text(
        json.dumps(credits, indent=2, ensure_ascii=False), encoding="utf-8")

    counts = {k: sum(1 for *_, c in CATALOG if c == k) for k in CATEGORIES}
    cards = []
    for pos, (_idx, slug, name, cat) in enumerate(CATALOG, start=1):
        e_name = html.escape(name, quote=True)
        cards.append(
            f'          <article class="card reveal" data-category="{cat}">\n'
            f'            <figure class="card-media"><img src="assets/img/{slug}.webp?v=20261214" alt="{e_name}" loading="lazy" decoding="async" width="900"></figure>\n'
            f'            <div class="card-body">\n'
            f'              <span class="chip">{CATEGORIES[cat]}</span>\n'
            f'              <h3>{e_name}</h3>\n'
            f'              <a class="btn btn-small" href="{wa_link(name)}" target="_blank" rel="noopener">Consultar por WhatsApp</a>\n'
            f'            </div>\n'
            f'          </article>'
        )
        # Publicidad in-feed vendible: un espacio cada 15 productos (ver PUBLICIDAD.md).
        # Sin data-category: main.js los muestra solo en el filtro "Todos" y no cuentan como trajes.
        if pos % 15 == 0 and pos < len(CATALOG):
            slot_no = pos // 15
            cards.append(
                f'          <article class="card ad-card reveal" aria-label="Espacio publicitario disponible">\n'
                f'            <div class="ad-card-body">\n'
                f'              <span class="ad-label">Publicidad</span>\n'
                f'              <div class="ad-body" data-ad-slot="catalogo-infeed-{slot_no}">Espacio publicitario · 300×250</div>\n'
                f'            </div>\n'
                f'          </article>'
            )
    options = "\n".join(
        f'            <option value="{html.escape(name, quote=True)}">'
        for _i, _s, name, _c in CATALOG)

    # Videos promocionales (carpeta agregar/): assets/video/<slug>.mp4 + póster .webp
    VIDEOS = [
        ("papa-noel-grinch", "Papá Noel y el Grinch — venta y alquiler"),
        ("mascaras-1", "Máscaras — venta y alquiler"),
        ("osito-romantico", "El Osito Romántico — detalles en venta"),
        ("botargas", "Botargas — venta y alquiler"),
        ("mascaras-2", "Máscaras de personajes — venta y alquiler"),
        ("ojotas-llaquis", "Ojotas o llaquis — venta y alquiler"),
        ("detalles-tienda", "Detalles Raíces y Surcos en tienda"),
        ("trajes-alegoricos", "Alquiler de trajes alegóricos"),
        ("cuy-loquillo", "El Cuy Loquillo — sorpresa en venta"),
        ("collage-tienda", "Nuestra tienda y eventos"),
        ("conjunto-tipico", "Conjunto típico — bombo baile"),
    ]
    video_cards = []
    for slug, caption in VIDEOS:
        assert (ROOT / "assets" / "video" / f"{slug}.mp4").exists(), f"Missing video {slug}"
        e_cap = html.escape(caption, quote=True)
        video_cards.append(
            f'          <figure class="video-card reveal">\n'
            f'            <video muted loop playsinline preload="none" data-autoplay poster="assets/img/{slug}-poster.webp?v=20261216" aria-label="{e_cap}"><source src="assets/video/{slug}.mp4?v=20261216" type="video/mp4"></video>\n'
            f'            <figcaption>{e_cap}</figcaption>\n'
            f'          </figure>'
        )

    tpl = (ROOT / "tools" / "index.template.html").read_text(encoding="utf-8")
    tpl = tpl.replace("%%CATALOG_CARDS%%", "\n".join(cards))
    tpl = tpl.replace("%%VIDEO_CARDS%%", "\n".join(video_cards))
    tpl = tpl.replace("%%DATALIST_OPTIONS%%", options)
    tpl = tpl.replace("%%COUNT_TOTAL%%", str(len(CATALOG)))
    for key, label in CATEGORIES.items():
        tpl = tpl.replace(f"%%COUNT_{key.upper()}%%", str(counts[key]))
    assert "%%" not in tpl, "Unreplaced placeholder left in template!"

    (ROOT / "index.html").write_text(tpl, encoding="utf-8")

    total = sum(v["bytes"] for v in credits.values())
    print(f"Catalog items: {len(CATALOG)}  counts={counts}")
    print(f"Extra photos: {len(EXTRA)}")
    print(f"WebP files: {len(credits)}  total {total/1024:.0f} KB")
    print(f"Wrote {ROOT / 'index.html'} ({(ROOT / 'index.html').stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
