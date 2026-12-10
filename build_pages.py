#!/usr/bin/env python3
"""Write the static pages. Content lives here; the site itself is plain HTML."""

from html import escape
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
ASSET = "v=5"

NAV = [
    ("causes/", "Causes"),
    ("uprooted/", "The Uprooted"),
    ("border-crossings/", "Consequences: Border Crossings"),
    ("loneliness/", "Loneliness"),
    ("ruins-and-regrets/", "Ruins and Regrets"),
    ("conclusions/", "Conclusions"),
    ("now/", "Now"),
    ("about/", "About"),
]


def e(value):
    return escape(value, quote=True)


def url(prefix, src):
    return f"{prefix}{src}?{ASSET}"


def responsive_image(prefix, src, priority=False, sizes="(max-width: 700px) min(92vw, 360px), 340px"):
    path = ROOT / src
    with Image.open(path) as image:
        full_w, full_h = image.size
    small_path = path.with_name(path.stem + "-sm.jpg")
    if small_path.exists():
        small_src = small_path.relative_to(ROOT).as_posix()
        with Image.open(small_path) as image:
            small_w, small_h = image.size
    else:
        small_src, small_w, small_h = src, full_w, full_h
    full = url(prefix, src)
    small = url(prefix, small_src)
    srcset = ""
    if small_src != src:
        srcset = f' srcset="{small} {small_w}w, {full} {full_w}w" sizes="{sizes}"'
        display, width, height = small, small_w, small_h
    else:
        display, width, height = full, full_w, full_h
    loading = 'fetchpriority="high"' if priority else 'loading="lazy"'
    tag = (
        f'<img src="{display}"{srcset} alt="" width="{width}" height="{height}" '
        f'{loading} decoding="async">'
    )
    preload = ""
    if priority and srcset:
        preload = (
            f'<link rel="preload" as="image" imagesrcset="{small} {small_w}w, {full} {full_w}w" '
            f'imagesizes="{sizes}" fetchpriority="high">'
        )
    elif priority:
        preload = f'<link rel="preload" as="image" href="{display}" fetchpriority="high">'
    return tag, preload


def shell(slug, title, description, body, preload=""):
    prefix = "" if slug == "" else "../"
    home = prefix + "index.html" if slug else "index.html"
    links = []
    for href, label in NAV:
        current = ' aria-current="page"' if href.rstrip("/") == slug.rstrip("/") else ""
        links.append(f'<a href="{prefix}{href}"{current}>{e(label)}</a>')
    doc_title = "John N. McDowell Art" if not title else f"{title} — John N. McDowell Art"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#ffffff">
  <meta name="color-scheme" content="light">
  <title>{e(doc_title)}</title>
  <meta name="description" content="{e(description)}">
  {preload}
  <link rel="stylesheet" href="{prefix}css/styles.css?{ASSET}">
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <header class="site-header">
    <a class="logo" href="{home}" aria-label="John N. McDowell Art"><img src="{prefix}images/logo.png?{ASSET}" alt="" width="500" height="131"></a>
    <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" data-nav aria-label="Primary">
      {''.join(links)}
    </nav>
  </header>
  <main id="content">
    {body}
  </main>
  <footer class="site-footer">© 2026 John N. McDowell Art. All Rights Reserved</footer>
  <dialog class="lightbox" data-lightbox aria-label="Enlarged artwork">
    <div class="lb-frame"><img alt=""></div>
    <div class="lb-copy">
      <p class="work-title" data-lb-title></p>
      <p class="work-meta" data-lb-meta></p>
    </div>
    <div class="lb-bar">
      <button type="button" data-lb-prev>Previous</button>
      <button type="button" data-lb-next>Next</button>
      <button type="button" data-lb-close>Close</button>
    </div>
  </dialog>
  <script src="{prefix}js/site.js?{ASSET}" defer></script>
</body>
</html>
"""


def work(prefix, src, title, meta="", wide=False, anchor=None, lead=False, show_title=True, smaller=False, eager=False):
    classes = "work"
    if lead:
        classes += " lead"
    if smaller:
        classes += " smaller"
    elif wide:
        classes += " wide"
    id_attr = f' id="{e(anchor)}"' if anchor else ""
    meta_html = f'<span class="work-meta">{e(meta)}</span>' if meta else ""
    title_html = f'<span class="work-title">{e(title)}</span>' if show_title and title else ""
    label = "" if title_html else f' aria-label="{e(title)}"'
    sizes = "(max-width: 700px) 92vw, 1040px" if lead else "(max-width: 700px) min(92vw, 360px), 340px"
    image, _preload = responsive_image(prefix, src, priority=lead or eager, sizes=sizes)
    return f"""<button type="button" class="{classes}"{id_attr}{label} data-lightbox-src="{url(prefix, src)}" data-lightbox-title="{e(title)}" data-lightbox-meta="{e(meta)}">
      {image}
      {title_html}
      {meta_html}
    </button>"""


def pair(prefix, main, detail, title, meta, detail_label="Detail"):
    detail_title = f"{title}, {detail_label.lower()}"
    return f"""<article class="pair">
      <button type="button" class="work" aria-label="{e(title)}" data-lightbox-src="{url(prefix, main)}" data-lightbox-title="{e(title)}" data-lightbox-meta="{e(meta)}">
        {responsive_image(prefix, main, sizes="(max-width: 700px) 92vw, 420px")[0]}
      </button>
      <button type="button" class="work" aria-label="{e(detail_title)}" data-lightbox-src="{url(prefix, detail)}" data-lightbox-title="{e(detail_title)}" data-lightbox-meta="{e(meta)}">
        {responsive_image(prefix, detail, sizes="(max-width: 700px) 92vw, 420px")[0]}
      </button>
      <div class="pair-copy">
        <h2>{e(title)}</h2>
        <p>{e(meta)}</p>
      </div>
    </article>"""


def page_head(kicker, heading, dek=""):
    kicker_html = f'<p class="kicker">{e(kicker)}</p>' if kicker else ""
    dek_html = f'<p class="dek">{e(dek)}</p>' if dek else ""
    return f'<header class="page-intro wrap">{kicker_html}<h1>{e(heading)}</h1>{dek_html}</header>'


def write(slug, html_text):
    folder = ROOT if slug == "" else ROOT / slug
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "index.html"
    path.write_text(html_text, encoding="utf-8")
    return path


def home():
    hero = "images/home/lab-1.jpg"
    image, preload = responsive_image(
        "",
        hero,
        priority=True,
        sizes="(max-width: 1400px) 94vw, 1320px",
    )
    body = f"""
    <figure class="hero wrap wide">
      <button type="button" class="work" data-lightbox-src="{url("", hero)}" data-lightbox-title="The Uprooted" data-lightbox-meta="Narrative" aria-label="Enlarge The Uprooted">
        {image}
      </button>
      <figcaption>
        <span class="hero-title">The Uprooted</span>
        <em class="hero-narrative">Narrative</em>
      </figcaption>
    </figure>
    """
    return shell(
        "",
        "",
        "John N. McDowell Art. Uprooted, a visual narrative.",
        body,
        preload,
    )


def causes():
    p = "../"
    items = [
        work(p, "images/causes/demonstrators.jpg", "The Demonstrators", "cast bronze/wood/mixed media wood/cast bronze/red jasper/brass wire/welded steel/artificial turf. 58″ × 24″ × 48″", eager=True),
        work(p, "images/causes/now-we-talk-of-war.jpg", "Now We Talk of War", "cast bronze/copper wire. 14″ × 10″ × 18″"),
        work(p, "images/causes/believe-or-else.png", "Believe or Else", "Bible and axe handle"),
        work(p, "images/causes/self-in-extremums.jpg", "Self In Extremums", "copper mesh, mixed media. 31″ × 24″ × 12″"),
        work(p, "images/causes/book-of-lightning.jpg", "Book of Lightning Will Find and Strike You Down", "cast bronze, patina, gold leaf, red jasper. 10″ × 32″ × 1″ (open). 10″ × 17″ × 3″ (closed)"),
        work(p, "images/causes/mercy-please.jpg", "Mercy Please", "cast bronze, patina, wood base"),
        work(p, "images/causes/mercy-please-detail.jpg", "Mercy Please, detail", "cast bronze, patina, wood base"),
        work(p, "images/causes/right-to-bear-arms.jpg", "Right to Bear Arms", "Bible and plastic toy gun"),
    ]
    body = page_head("", "Causes") + f'<div class="wrap"><div class="works uniform">{"".join(items)}</div></div>'
    return shell("causes/", "Causes", "Causes, sculpture by John N. McDowell.", body)


def uprooted():
    p = "../"
    lead = work(p, "images/uprooted/lab-7.jpg", "Installation Views", lead=True)
    views = [
        ("images/home/lab-1.jpg", "lab-1"),
        ("images/uprooted/lab-2.jpg", "lab-2"),
        ("images/uprooted/lab-3.jpg", "lab-3"),
        ("images/uprooted/lab-4.jpg", "lab-4"),
        ("images/uprooted/lab-6.jpg", "lab-6"),
        ("images/uprooted/lab-8.jpg", "lab-8"),
        ("images/uprooted/lab-9.jpg", "lab-9"),
        ("images/uprooted/specimen-stand.jpg", "specimen-stand"),
        ("images/uprooted/root-1.jpg", "root-1"),
        ("images/uprooted/root-2.jpg", "root-2"),
        ("images/uprooted/root-3.jpg", "root-3"),
    ]
    view_html = "".join(
        work(p, src, "Installation view", anchor=anchor, show_title=False) for src, anchor in views
    )
    body = (
        page_head("", "The Uprooted", "A Visual Narrative")
        + f'<div class="wrap">{lead}'
        + f'<div class="works uniform follows">{view_html}</div>'
        + f'<p class="section-label"><a href="{p}the-individual-pieces/">The Individual Pieces</a></p></div>'
    )
    return shell("uprooted/", "The Uprooted", "The Uprooted, a visual narrative by John N. McDowell.", body)


def individual_pieces():
    p = "../"
    catalog = [
        ("images/uprooted/root-wound-1.jpg", "Root Wound (one)", "lead/acrylic/tree root/gauze/encaustic, welded metal frame. 20″ × 18″"),
        ("images/uprooted/root-wound-2.jpg", "Root Wound (two)", "lead/acrylic/tree root/gauze/encaustic, welded metal frame. 20″ × 18″"),
        ("images/uprooted/root-wound-3.jpg", "Root Wound (three)", "lead/acrylic/tree root/gauze/encaustic, welded metal frame. 20″ × 18″"),
        ("images/uprooted/root-wound-4.jpg", "Root Wound (four)", "lead/acrylic/tree root/encaustic. 31″ × 31″"),
        ("images/uprooted/root-wound-5.jpg", "Root Wound (five)", "lead/acrylic/tree root/encaustic. 31″ × 45″"),
        ("images/uprooted/rorschach.jpg", "Rorschach Test", "tree root/lead/acrylic polymer/wax/diamond head steel nails. 30″ × 48¾″ × 14″"),
        ("images/uprooted/specimen-a.jpg", "Specimen A", "tree root/acrylic/wax/lead/welded steel. 37.5″ × 13″ × 16″"),
        ("images/uprooted/specimen-b.jpg", "Specimen B", "tree root/acrylic/wax/lead/welded steel. 32″ × 19″ × 18″"),
        ("images/uprooted/specimen-c.jpg", "Specimen C", "tree root/acrylic/wax/lead/welded steel. 30″ × 12″ × 6″"),
        ("images/uprooted/specimen-d.jpg", "Specimen D", "tree root/acrylic/wax/lead/welded steel. 38″ × 26″ × 23″"),
        ("images/uprooted/specimen-e.jpg", "Specimen E (wounded)", "tree root/acrylic/wax/gauze/lead/metal stand. 28″ × 26″ × 27″"),
        ("images/uprooted/specimen-f.jpg", "Specimen F", "tree root/acrylic/wax/lead/metal stand. 37″ × 25″ × 22″"),
        ("images/uprooted/specimen-g.jpg", "Specimen G (Split)", "tree root (pine)/acrylic/wax/lead/welded metal stand. 70″ × 26.5″ × 10″"),
        ("images/uprooted/specimen-h.jpg", "Specimen H", "tree root/acrylic/encaustic/chem stand and clasp. 43″ × 21″ × 20″"),
        ("images/uprooted/severed.jpg", "Severed", "lead, tree root, acrylic, encaustic, patina and dye on copper, nails. 28¼″ × 48″"),
        ("images/uprooted/sunflowers.jpg", "Sunflower Works", "sunflowers, tubing, acrylic polymer, wax, pressure gauge. 47.5″ × 12″ (round)"),
        ("images/uprooted/head-and-heart.jpg", "Experiment: Head and Heart", "encaustic, tree root, plant material, lead, tubing, acrylic, measuring stand. 42″ × 16″ × 13″. 2023"),
        ("images/uprooted/situated.jpg", "Situated for Examination", "encaustic, tree root, lead, acrylic, stand. 18″ × 27″ × 25″"),
        ("images/uprooted/leaf-and-root.jpg", "Between Leaf and Root", "leaf/root/encaustic/thermometers/glass ware/tubing/lead/acrylic/liquid/glass, clamps, stoppers, and stand. 39.5″ × 12″ × 8″ (approx.)"),
        ("images/uprooted/specimen-box.jpg", "Uprooted, Captured, Pinned, Preserved", "2026. Found insect identification case with pinned and labeled insects, tree roots, gold paint, encaustic, lead, acrylic polymer, straight pins. 18.5″ × 18″ × 2.5″"),
    ]
    catalog_html = "".join(
        work(p, src, title, meta, eager=index == 0)
        for index, (src, title, meta) in enumerate(catalog)
    )
    body = page_head("", "The Individual Pieces") + f'<div class="wrap"><div class="works uniform">{catalog_html}</div></div>'
    return shell(
        "the-individual-pieces/",
        "The Individual Pieces",
        "The individual pieces of The Uprooted, by John N. McDowell.",
        body,
    )


def border():
    p = "../"
    lead = work(
        p,
        "images/border/crossing-fire-and-water.jpg",
        "Crossing (Fire and Water)",
        "copper, patina, dye, acrylic polymer, welded metal frame. 48⅕″ × 16½″",
        lead=True,
    )
    items = [
        ("images/border/run-river.jpg", "Run River (Red Deer River Section)", "Five panels: weathered plywood, acrylic, poured molten lead, each in a gold-edged welded metal frame. 10′ 10″ × 1′ 10″"),
        ("images/border/peninsula-two.jpg", "Peninsula Two", "sheet metal with dye patina/acrylic. 59″ × 47″"),
        ("images/border/scorched-one.jpg", "Scorched (one)", "charred wood/lead/plastic roofing compound. 30¾″ × 30¾″"),
        ("images/border/scorched-two.jpg", "Scorched (two)", "charred wood/patina on copper/plastic roofing compound. 30¾″ × 30¾″"),
        ("images/border/through-passage.jpg", "Through Passage", "acrylic/patina and dye on copper/welded metal frame. 30″ × 36″"),
        ("images/border/seeking-another-shore.jpg", "Seeking Another Shore (By the Waters of Babylon)", "poured molten lead, sheet metal, patina, dye, ink, and acrylic. 47¼″ × 53¼″"),
        ("images/border/waiting.jpg", "Waiting", "lead/patina and plasticized tar on copper/photo transfers. 19″ × 19″"),
        ("images/border/horizon-boundary.jpg", "Horizon Boundary", "patina, dye, and acrylic (gold) on sheet metal and copper, welded steel frame. 17⅛″ × 24¾″"),
        ("images/border/river-run.jpg", "River Run (Bow Section)", "patina, dye, ink, acrylic on copper, black acrylic, poured molten lead. 32½″ × 48″"),
        ("images/border/peninsula.jpg", "Peninsula", "patina on copper and sheet metal/dye with mixed media/welded metal frame. 30″ × 36″"),
        ("images/border/pools.jpg", "Pools", "patina, dye, ink, acrylic on sheet metal and copper/welded metal frame. 48″ × 24¾″"),
        ("images/border/crossing.jpg", "Crossing", "patina on copper and sheet metal/dye/acrylic/welded metal frame. 44⅞″ × 24⅝″"),
        ("images/border/root-crossings.jpg", "Root Crossings", "sheet metal/copper/patina/wood/wax/acrylic. 49″ × 25″"),
        ("images/border/amazonia.jpg", "Amazonia", "patina, dye, and acrylic (gold) on copper and sheet metal, welded metal frame. 36½″ × 24½″"),
        ("images/border/either-above-or-below.jpg", "Either Above or Below", "sheet metal/copper/patina/acrylic on wood. 49¾″ × 24¾″"),
        ("images/border/far-field.jpg", "Far Field", "patina, dye, ink, synthetic polymer on sheet metal and aluminum foil, welded metal frame. 48.5″ × 34.5″"),
    ]
    html_items = "".join(work(p, src, title, meta) for src, title, meta in items)
    body = page_head("Consequences", "Border Crossings") + f'<div class="wrap">{lead}<div class="works uniform follows">{html_items}</div></div>'
    return shell("border-crossings/", "Border Crossings", "Consequences: Border Crossings, by John N. McDowell.", body)


def loneliness_work(prefix, painting, detail, title, meta):
    return f"""<article class="loneliness-work">
      <div class="loneliness-pair">
        {work(prefix, painting, title, meta)}
        {work(prefix, detail, title + ", detail", "")}
      </div>
    </article>"""


def loneliness():
    p = "../"
    meta = "copper, lead, photograph, mixed media on wood panel. 18.5″ × 24.5″"
    lead = work(p, "images/loneliness/installation.jpg", "Installation View", lead=True)
    works = [
        ("images/loneliness/winter.jpg", "images/loneliness/winter-detail.jpg", "Winter"),
        ("images/loneliness/hospital.jpg", "images/loneliness/hospital-detail.jpg", "Hospital"),
        ("images/loneliness/car.jpg", "images/loneliness/car-detail.jpg", "Car"),
        ("images/loneliness/coat-hangers.jpg", "images/loneliness/coat-hangers-detail.jpg", "Coat Hangers"),
        ("images/loneliness/funeral.jpg", "images/loneliness/funeral-detail.jpg", "Funeral (My Mother)"),
        ("images/loneliness/intersection.jpg", "images/loneliness/intersection-detail.jpg", "Intersection"),
    ]
    grid = "".join(loneliness_work(p, painting, detail, title, meta) for painting, detail, title in works)
    body = (
        page_head("Consequences", "Loneliness")
        + f'<div class="wrap">{lead}<h2 class="section-label">The Individual Pieces</h2><div class="works cols-2">{grid}</div></div>'
    )
    return shell("loneliness/", "Loneliness", "Consequences: Loneliness, by John N. McDowell.", body)


def ruins():
    p = "../"
    meta = "steel plate, bronze, patina, dye, acrylic. 12″ × 12″"
    lead = work(p, "images/ruins/ruins-and-regrets.jpg", "Ruins and Regrets", lead=True, smaller=True)
    items = [work(p, f"images/ruins/ruin-{n}.jpg", f"Ruin {n}", meta) for n in range(1, 9)]
    body = (
        page_head("Consequences", "Ruins and Regrets")
        + f'<div class="wrap">{lead}<div class="works uniform follows">{"".join(items)}</div></div>'
    )
    return shell("ruins-and-regrets/", "Ruins and Regrets", "Consequences: Ruins and Regrets, by John N. McDowell.", body)


def conclusions():
    p = "../"
    mat = "patina, dyes, powdered pigments on copper/welded metal frame. 48″ × 48″"
    pair = [
        work(p, "images/conclusions/tenebra-in-luce.jpg", "Tenebra in Luce", "Darkness in Light. " + mat, eager=True),
        work(p, "images/conclusions/lux-in-tenebris.jpg", "Lux in Tenebris", "Light in Darkness. " + mat),
    ]
    copper = "patina and mixed media on copper/welded metal frame"
    mixed = [
        ("images/mixed-media/fly-away.jpg", "Fly Away", "encaustic. 12″ × 12″"),
        ("images/mixed-media/meditation.jpg", "Meditation for a Cartographer", "patina and dye on copper/bronze dust/welded metal frame. 30.5″ × 30.5″"),
        ("images/mixed-media/event-lead.jpg", "Event Horizon (Lead)", "mixed media. 12″ × 12″"),
        ("images/mixed-media/event-copper.jpg", "Event Horizon (Copper)", "mixed media. 12″ × 12″"),
        ("images/mixed-media/event-sheet.jpg", "Event Horizon (Sheet Metal)", "mixed media. 12″ × 12″"),
        ("images/mixed-media/finding-air.jpg", "Finding Air", "acrylic, lead, stencil. 21¾″ × 14¼″"),
        ("images/mixed-media/finding-land.jpg", "Finding Land", "acrylic, lead, stencil. 21¾″ × 14¼″"),
        ("images/mixed-media/finding-water.jpg", "Finding Water", "acrylic, lead, stencil. 21¾″ × 14¼″"),
        ("images/mixed-media/tenus-mens.jpg", "Tenus Mens (As far as the Mind)", f"{copper}. 44″ × 74″"),
        ("images/mixed-media/anima-visa.jpg", "Anima Visa (Life Force)", f"{copper}. 25″ × 37″"),
        ("images/mixed-media/time-to-fall.jpg", "Time to Fall", f"{copper}. 25.25″ × 18.5″"),
        ("images/mixed-media/final-fall.jpg", "The Final Fall", f"{copper}. 25.25″ × 18.5″"),
        ("images/mixed-media/caelum.jpg", "Caelum Calcula (Calculate Heaven)", f"{copper}. 50″ × 38″"),
        ("images/mixed-media/out-for-a-walk.jpg", "Out for a Walk", "mixed media with patina on copper and bronze/gold leaf. 33″ × 17″"),
        ("images/conclusions/full-glorious.jpg", "Full Glorious (New Identity)", ""),
    ]
    grid = "".join(work(p, src, title, meta) for src, title, meta in mixed)
    body = (
        page_head("", "Conclusions")
        + f'<div class="wrap"><div class="works pair-row">{"".join(pair)}</div>'
        + f'<div class="works uniform follows">{grid}</div></div>'
    )
    return shell("conclusions/", "Conclusions", "Conclusions, by John N. McDowell.", body)


def now():
    p = "../"
    items = [
        work(
            p,
            "images/now/specimen-box.jpg",
            "Uprooted, Captured, Pinned, Preserved",
            "2026. Found insect identification case with pinned and labeled insects, tree roots, gold paint, encaustic, lead, acrylic polymer, straight pins. 18.5″ × 18″ × 2.5″",
            eager=True,
        ),
        work(p, "images/now/root-before.jpg", "Root before being cut in half"),
        work(p, "images/now/root-cut.jpg", "Root cut in half"),
        work(p, "images/now/sunflowers.jpg", "Possibilities with Sunflowers"),
        work(p, "images/now/hotbox.jpg", "Show installation, Hotbox, Calgary"),
    ]
    body = (
        page_head("", "Now", "Recent, in progress, and installation views")
        + f'<div class="wrap"><div class="works uniform">{"".join(items)}</div></div>'
    )
    return shell("now/", "Now", "Recent, in progress, and installation views by John N. McDowell.", body)


def about():
    p = "../"
    portrait, preload = responsive_image(
        p,
        "images/about/self.jpg",
        priority=True,
        sizes="(max-width: 980px) 92vw, 920px",
    )
    body = f"""
    {page_head("", "About")}
    <div class="wrap about-page">
      <figure class="portrait">
        {portrait.replace('alt=""', 'alt="John N. McDowell in the studio"')}
      </figure>
      <div class="prose">
        <h2>My Art</h2>
        <p>My art explores tensions. I am engaged with the juxtaposition and resulting tensions between the resilience and vulnerability of living in the Anthropocene. This done by setting industrial metallic surfaces in dialogue with delicate, organic forms. Through these contrasts, I reflect on the relationships between the natural and the artificial, the enduring and the fragile, and the nature of our survivability. I invite consideration of how livening now depends on reimagining our interdependence and our deep entanglement with one another and the world we inhabit.</p>
        <h2>My Story</h2>
        <p>I am a South African–born artist and poet based in central Alberta. I’ve been creating art for over twenty years. My work grows out of a life shaped by migration, teaching, travel, and by a long-standing engagement with literature, images, history, and place.</p>
        <p>My path has taken me from South Africa to Canada and the United States, where I studied English at undergraduate and master’s levels before completing a PhD in Alberta. Years of teaching in both the U.S. and Canada, along with participating in archaeological work in Jordan and traveling with students in Greece and Italy, inform the questions, the tensions, and the visual narratives that shape my practice.</p>
      </div>
      <div class="about-foot">
        <div class="prose">
          <h2>Contact</h2>
          <p>Follow me on Instagram<br><a href="https://www.instagram.com/jnmcdowell1art/">jnmcdowell1art</a></p>
          <p>Email me<br><a href="mailto:jmcdowellart@gmail.com">jmcdowellart@gmail.com</a></p>
          <p>Message me<br><a href="tel:+14038483416">403-848-3416</a></p>
        </div>
        <div class="prose">
          <h2>CV</h2>
          <p><a class="cv-link" href="{p}cv/John-N-McDowell-CV.pdf">Selected CV (PDF)</a></p>
        </div>
      </div>
    </div>
    """
    return shell("about/", "About", "About John N. McDowell, artist and poet based in central Alberta.", body, preload)


def missing_images(html_text, prefix):
    missing = []
    for part in html_text.split('src="'):
        if not part.startswith(prefix + "images/") and not part.startswith("images/"):
            continue
        src = part.split('"', 1)[0].split("?", 1)[0]
        if src.startswith("../"):
            src = src[3:]
        path = ROOT / src
        if not path.exists():
            missing.append(src)
    return missing


def main():
    pages = {
        "": home(),
        "causes": causes(),
        "uprooted": uprooted(),
        "the-individual-pieces": individual_pieces(),
        "border-crossings": border(),
        "loneliness": loneliness(),
        "ruins-and-regrets": ruins(),
        "conclusions": conclusions(),
        "now": now(),
        "about": about(),
    }
    missing = []
    for slug, html_text in pages.items():
        prefix = "" if slug == "" else "../"
        missing.extend(missing_images(html_text, prefix))
        write(slug, html_text)
    if missing:
        raise SystemExit("Missing images:\\n" + "\\n".join(sorted(set(missing))))
    print(f"Wrote {len(pages)} pages")


if __name__ == "__main__":
    main()
