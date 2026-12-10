#!/usr/bin/env python3
"""Selected CV for John N. McDowell, linked from the About page."""

from pathlib import Path

from reportlab.lib.colors import Color, white
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether,
)

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "cv" / "John-N-McDowell-CV.pdf"

INK = Color(0.10, 0.10, 0.10)
MUTED = Color(0.37, 0.37, 0.37)
LINE = Color(0.86, 0.86, 0.86)

SOLO = [
    ("2013–2023", "Two Paintings, DOSE Coffee Shop, Red Deer, Canada."),
    ("2008", "Atonement: Sculptures and Constructions, Brandstater Gallery, La Sierra University, La Sierra, CA, USA."),
    ("2002", "Prayers of Contrition, Rasmussen Art Gallery, Pacific Union College, Angwin, CA, USA."),
    ("2000", "First Church of the Angel of the Apocalypse: An Installation With Sculptures, Fringe Gallery, Edmonton, Alberta, Canada."),
    ("1998", "Visual Prayers: Recent Sculpture, Fringe Gallery, Edmonton, Alberta, Canada."),
    ("", "Acts of Contrition: Recent Works (Sculpture), Red Deer and District Museum, Red Deer, Alberta, Canada."),
]

GROUP = [
    ("2025", "Hotbox Studio: Grande Finale Exhibition, three paintings, one sculpture. Calgary, Alberta, Canada (Nov. 29–30)."),
    ("2023", "2023 Artist’s Choice (September 6 – October 28)."),
    ("2020", "The Big Leap! 3 large sculptures. ASA Gallery, Calgary, Alberta, Canada (September 2 – October 31)."),
    ("2019–2020", "Frozen in Time. Southern Jubilee Auditorium, Calgary, Alberta, Canada. Northern Jubilee Auditorium, Edmonton, Alberta, Canada (April 7 – May 25, 2020)."),
    ("2014", "Artists’ Choice, “X (Beyond the Veil)” juried ASA show, Ruberto Ostberg Gallery, Calgary, AB."),
    ("2014", "The Artist Lens, “My Hospital Stay (Waking from Anesthesia)” (photograph). ArtPoint, Feb. 4 – March 2, 2014, and ASA Gallery at the Walterdale Playhouse Theatre, April 1 – May 18, 2014. Calgary, Alberta, Canada."),
    ("2010", "Reprise—Howell Mountain Juried Art Exhibition. Pacific Union College, Angwin, CA, USA. (Awarded Best of Show)."),
    ("2007", "Faculty Show. Pacific Union College, Brandstater Gallery, Angwin, CA, USA."),
    ("2006", "Faculty Show. Pacific Union College, Brandstater Gallery, Angwin, CA, USA."),
    ("2000", "Bridging a New Century: A Travelling Exhibition. Red Deer and District Museum, Red Deer. Travelling in 2001–2002 to Stony Plain, Lethbridge, Edmonton, and Calgary, Alberta, Canada. A juried ASA (Alberta Society of Artists) show."),
    ("2000", "Eclectic Salon Show, Marro Gallery and Design, Calgary, Alberta, Canada. (To mid-Jan. 2001.)"),
    ("1999", "Hands That Shape, Triangle Gallery, Calgary, Alberta, Canada. A juried sculpture show of ASA members. Marilyn Horne, curator."),
]

PUBLICATIONS = [
    ("2023", "Sculptors Society of Canada: 1928–2023 (“Captured Heart,” p. 29)."),
    ("2000", "Alberta Society of Artists: The First Seventy Years. Kathy E. Zimon. ISBN 1-55236-034-3 (University of Calgary Press)."),
    ("1999", "Hands That Shape. Catalogue of the ASA show at the Triangle Gallery. Calgary, Alberta, Canada."),
]

COLLECTIONS = [
    "Burman University (work on permanent display)",
    "Alberta Foundation for the Arts",
    "Pacific Union College, Angwin, California",
    "Shell Canada",
]

MEMBERSHIPS = [
    "Federation of Canadian Artists",
    "Juried member of the Alberta Society of Artists (ASA)",
    "Juried member, Sculptors Society of Canada",
]


def styles():
    return {
        "name": ParagraphStyle(
            "name",
            fontName="Times-Roman",
            fontSize=22,
            leading=26,
            textColor=INK,
            alignment=TA_LEFT,
            spaceAfter=2,
        ),
        "sub": ParagraphStyle(
            "sub",
            fontName="Times-Roman",
            fontSize=11,
            leading=14,
            textColor=MUTED,
            spaceAfter=4,
        ),
        "section": ParagraphStyle(
            "section",
            fontName="Times-Bold",
            fontSize=9,
            leading=12,
            textColor=INK,
            spaceBefore=14,
            spaceAfter=8,
            tracking=1.2,
        ),
        "year": ParagraphStyle(
            "year",
            fontName="Times-Roman",
            fontSize=10,
            leading=13,
            textColor=MUTED,
        ),
        "entry": ParagraphStyle(
            "entry",
            fontName="Times-Roman",
            fontSize=10.5,
            leading=14,
            textColor=INK,
        ),
        "note": ParagraphStyle(
            "note",
            fontName="Times-Italic",
            fontSize=10,
            leading=13,
            textColor=MUTED,
            spaceAfter=6,
        ),
        "contact": ParagraphStyle(
            "contact",
            fontName="Times-Roman",
            fontSize=10,
            leading=14,
            textColor=INK,
        ),
    }


def entries(pairs, s):
    rows = []
    for year, text in pairs:
        rows.append([
            Paragraph(year, s["year"]),
            Paragraph(text, s["entry"]),
        ])
    table = Table(rows, colWidths=[78, 392])
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("BACKGROUND", (0, 0), (-1, -1), white),
    ]))
    return table


def plain_list(items, s):
    rows = [[Paragraph(item, s["entry"])] for item in items]
    table = Table(rows, colWidths=[470])
    table.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return table


def section(title, flowable, s):
    return KeepTogether([
        Paragraph(title.upper(), s["section"]),
        flowable,
    ])


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=letter,
        leftMargin=0.85 * inch,
        rightMargin=0.85 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.7 * inch,
        title="John N. McDowell — Selected CV",
        author="John N. McDowell",
    )
    s = styles()
    story = [
        Paragraph("John N. McDowell", s["name"]),
        Paragraph("Selected CV", s["sub"]),
        Paragraph("Artist and poet, central Alberta", s["sub"]),
        Spacer(1, 8),
        HRFlowable(width="100%", thickness=0.4, color=LINE, spaceAfter=2),
        section("Solo Shows", entries(SOLO, s), s),
        section("Group Shows", entries(GROUP, s), s),
        section("Publications", KeepTogether([
            Paragraph("Referenced in", s["note"]),
            entries(PUBLICATIONS, s),
        ]), s),
        section("Public Collections", plain_list(COLLECTIONS, s), s),
        section("Memberships", plain_list(MEMBERSHIPS, s), s),
        Spacer(1, 16),
        HRFlowable(width="100%", thickness=0.4, color=LINE, spaceBefore=4, spaceAfter=8),
        Paragraph("jmcdowellart@gmail.com&nbsp;&nbsp;·&nbsp;&nbsp;403-848-3416&nbsp;&nbsp;·&nbsp;&nbsp;instagram.com/jnmcdowell1art", s["contact"]),
    ]
    doc.build(story)
    print(OUT)


if __name__ == "__main__":
    build()
