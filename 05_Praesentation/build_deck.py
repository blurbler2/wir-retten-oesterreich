#!/usr/bin/env python3
"""
Baut die PPTX-Präsentation für Gruppe 1.

Aufruf: python3 build_deck.py
Erzeugt: Wir-retten-Oesterreich_Gruppe1.pptx

Voraussetzungen: python-pptx, Pillow, matplotlib (nur für die Bilder, die
bereits in ../03_Modell/abbildungen liegen).
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FIG = ROOT / "03_Modell" / "abbildungen"
OUT = HERE / "Wir-retten-Oesterreich_Gruppe1.pptx"

# ---------------------------------------------------------------------------
# Design
# ---------------------------------------------------------------------------
NAVY = RGBColor(0x0E, 0x2A, 0x3A)
TEAL = RGBColor(0x1F, 0x6F, 0x8B)
ORANGE = RGBColor(0xE0, 0x7A, 0x3F)
GREEN = RGBColor(0x2C, 0xA2, 0x5F)
RED = RGBColor(0xC0, 0x50, 0x4D)
INK = RGBColor(0x1D, 0x2A, 0x30)
GRAY = RGBColor(0x5A, 0x6B, 0x73)
LIGHT = RGBColor(0xF7, 0xF5, 0xF0)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
PALE = RGBColor(0xE8, 0xEE, 0xF0)

FONT = "Arial"
W, H = 13.333, 7.5


def new_deck() -> Presentation:
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    return prs


def blank(prs: Presentation, bg: RGBColor = WHITE):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = bg
    return slide


def textbox(slide, left, top, width, height, text="", size=18, bold=False,
            color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
            spacing=1.0, italic=False):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    lines = text.split("\n")
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        run = p.add_run()
        run.text = line
        run.font.name = FONT
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = color
    return box


def bullets(slide, left, top, width, height, items, size=16, color=INK,
            space_after=8, bullet_color=ORANGE):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.05
        r = p.add_run()
        r.text = "▪  "
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.color.rgb = bullet_color
        r.font.bold = True
        r2 = p.add_run()
        r2.text = item
        r2.font.name = FONT
        r2.font.size = Pt(size)
        r2.font.color.rgb = color
    return box


def kicker(slide, text, left=0.7, top=0.45, color=ORANGE):
    textbox(slide, left, top, 9.0, 0.3, text.upper(), size=10.5, bold=True, color=color)


def title(slide, text, left=0.7, top=0.75, size=30, width=11.9, color=INK):
    textbox(slide, left, top, width, 1.05, text, size=size, bold=True, color=color)


def rule(slide, left=0.7, top=1.62, width=2.1, color=ORANGE):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top),
                                  Inches(width), Inches(0.045))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()


def footer(slide, number, source=""):
    if source:
        textbox(slide, 0.7, 7.02, 10.8, 0.25, source, size=8, color=GRAY)
    textbox(slide, 11.9, 7.02, 0.7, 0.25, f"{number:02d}", size=9, color=GRAY,
            align=PP_ALIGN.RIGHT)


def add_picture_fit(slide, path: Path, left, top, width, height, border=True):
    img = Image.open(path)
    iw, ih = img.size
    scale = min(width / iw, height / ih)
    w, h = iw * scale, ih * scale
    x = left + (width - w) / 2
    y = top + (height - h) / 2
    if border:
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x - 0.04), Inches(y - 0.04),
                                   Inches(w + 0.08), Inches(h + 0.08))
        bg.fill.solid()
        bg.fill.fore_color.rgb = RGBColor(0xDD, 0xE4, 0xE7)
        bg.line.fill.background()
    slide.shapes.add_picture(str(path), Inches(x), Inches(y), width=Inches(w),
                             height=Inches(h))


def big_number(slide, left, top, number, label, color=NAVY, size=54,
               label_size=13, width=3.7):
    textbox(slide, left, top, width, 0.9, number, size=size, bold=True, color=color)
    textbox(slide, left, top + 0.82, width, 0.6, label, size=label_size, color=GRAY)


def table(slide, rows, left, top, width, height, col_widths, header=True,
          font_size=12, header_fill=NAVY, zebra=True):
    shape = slide.shapes.add_table(len(rows), len(rows[0]), Inches(left), Inches(top),
                                   Inches(width), Inches(height))
    tbl = shape.table
    for i, cw in enumerate(col_widths):
        tbl.columns[i].width = Inches(cw)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = tbl.cell(r, c)
            cell.margin_left = Inches(0.10)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            if header and r == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = header_fill
                color = WHITE
                bold = True
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE if (not zebra or r % 2 == 0) else LIGHT
                color = INK
                bold = False
            tf = cell.text_frame
            tf.clear()
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.RIGHT
            run = p.add_run()
            run.text = str(val)
            run.font.name = FONT
            run.font.size = Pt(font_size)
            run.font.bold = bold
            run.font.color.rgb = color
    return tbl


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def card(slide, left, top, width, height, head, body, color=TEAL):
    bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top),
                               Inches(width), Inches(height))
    bg.fill.solid()
    bg.fill.fore_color.rgb = LIGHT
    bg.line.color.rgb = PALE
    bg.line.width = Pt(1)
    textbox(slide, left + 0.18, top + 0.14, width - 0.36, 0.3, head, size=12.5,
            bold=True, color=color)
    textbox(slide, left + 0.18, top + 0.48, width - 0.36, height - 0.55, body,
            size=9.5, color=INK, spacing=1.1)


# ---------------------------------------------------------------------------
# Slides
# ---------------------------------------------------------------------------

def slide_title(prs):
    s = blank(prs, NAVY)
    # left accent
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.0), Inches(0.0),
                             Inches(0.18), Inches(H))
    bar.fill.solid()
    bar.fill.fore_color.rgb = ORANGE
    bar.line.fill.background()

    textbox(s, 0.8, 0.65, 10.5, 0.35,
            "GRUNDLAGEN ERNEUERBARER ENERGIEN · ILV", size=11, bold=True,
            color=RGBColor(0x9F, 0xC5, 0xD3))
    textbox(s, 0.8, 1.5, 10.8, 1.3, "Wir retten Österreich", size=54, bold=True, color=WHITE)
    textbox(s, 0.8, 2.75, 10.8, 0.6, "Gruppe 1 — Der nationale Ansatz", size=28,
            color=RGBColor(0xE8, 0xEE, 0xF0))
    textbox(s, 0.8, 3.55, 9.8, 0.9,
            "Klimaneutral. Versorgungssicher. Leistbar.\nAber nicht autark.",
            size=18, color=RGBColor(0xC9, 0xD8, 0xDE), spacing=1.15)

    textbox(s, 0.8, 5.15, 3.2, 0.75, "87 %", size=48, bold=True, color=ORANGE)
    textbox(s, 0.8, 5.95, 3.6, 0.4, "Selbstversorgung 2050", size=13, color=WHITE)
    textbox(s, 4.7, 5.15, 3.2, 0.75, "13,9", size=48, bold=True, color=ORANGE)
    textbox(s, 4.7, 5.95, 4.2, 0.4, "Mrd. €/a Systemkosten", size=13, color=WHITE)
    textbox(s, 8.6, 5.15, 3.2, 0.75, "23", size=48, bold=True, color=ORANGE)
    textbox(s, 8.6, 5.95, 4.0, 0.4, "TWh Winterlücke", size=13, color=WHITE)

    textbox(s, 0.8, 6.95, 9.0, 0.3,
            "9. Dezember 2026 · Gruppe 1 · Daten: BMWET 2026, Statistik Austria, ERA5 2024",
            size=9, color=RGBColor(0x8F, 0xAA, 0xB6))
    notes(s, "Einstieg: Wir zeigen keinen Wunschzettel, sondern eine Bilanz. "
             "Drei Zahlen: 87 Prozent Selbstversorgung, 13,9 Milliarden Euro pro Jahr, "
             "23 Terawattstunden Winterlücke. Die letzte Zahl ist die ehrlichste.")


def slide_problem(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Diagnose")
    title(s, "Österreich hat kein Stromproblem.")
    rule(s)
    big_number(s, 0.7, 2.15, "292,8", "TWh Endenergie 2025", color=NAVY, size=50)
    big_number(s, 4.8, 2.15, "64 %", "aus Importen", color=ORANGE, size=50)
    big_number(s, 8.9, 2.15, "12,7", "Mrd. €/a Importrechnung", color=RED, size=50)
    textbox(s, 0.7, 3.65, 11.7, 0.9,
            "Strom ist nur 22 % der Endenergie — und zu 90 % erneuerbar.\n"
            "Die anderen 78 % sind Öl, Gas, Kohle und Abfall.",
            size=20, color=INK, spacing=1.2)
    line = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(4.75),
                             Inches(11.7), Inches(0.02))
    line.fill.solid(); line.fill.fore_color.rgb = PALE; line.line.fill.background()
    textbox(s, 0.7, 4.95, 11.7, 0.5,
            "Die Energiewende ist zu 78 % eine Wärme- und Verkehrswende.",
            size=18, bold=True, color=TEAL)
    footer(s, n, "Quelle: BMWET, Energie in Österreich 2026; Energiebilanz Statistik Austria.")
    notes(s, "Der häufigste Denkfehler: 'Unser Strom ist grün, also sind wir weit.' "
             "Strom ist aber nur 22 Prozent. 64 Prozent der gesamten Energie kommen aus "
             "Importen, 12,7 Milliarden Euro verlassen das Land. Das ist der Ausgangspunkt.")


def slide_blocks(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Diagnose")
    title(s, "Drei Blöcke, 78 % fossil.")
    rule(s)
    rows = [
        ["Block", "Endenergie", "fossil"],
        ["Verkehr", "93 TWh", "84 TWh Öl"],
        ["Wärme (Haushalte + Dienste)", "~85 TWh", "50 TWh Gas"],
        ["Industrie", "79 TWh", "27 TWh Gas"],
    ]
    table(s, rows, 0.7, 2.0, 5.9, 2.2, [2.9, 1.5, 1.5], font_size=12)
    textbox(s, 0.7, 4.45, 5.9, 0.9,
            "Der Verkehr ist der größte Sektor — und das Auto der größte einzelne Block.",
            size=15, bold=True, color=TEAL)
    add_picture_fit(s, FIG / "endenergie.png", 6.8, 1.95, 5.8, 4.4)
    footer(s, n, "Quelle: BMWET 2026; Modellkalibrierung auf die Energiebilanz.")
    notes(s, "Drei Blöcke: Verkehr 93 Terawattstunden, davon 84 Öl. Wärme rund 85, "
             "davon 50 Gas. Industrie 79, davon 27 Gas. Wer einen Block auslässt, "
             "redet über ein Drittel des Problems.")


def slide_winter(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Der Beweis")
    title(s, "Der Winter entscheidet, nicht das Jahr.")
    rule(s)
    add_picture_fit(s, FIG / "monatsbilanz.png", 0.55, 1.9, 8.4, 4.6)
    textbox(s, 9.2, 2.0, 3.5, 0.7, "23 TWh", size=44, bold=True, color=RED)
    textbox(s, 9.2, 2.75, 3.5, 0.4, "Winterlücke", size=13, color=GRAY)
    textbox(s, 9.2, 3.35, 3.5, 0.7, "13 TWh", size=44, bold=True, color=GREEN)
    textbox(s, 9.2, 4.1, 3.5, 0.4, "Sommerüberschuss", size=13, color=GRAY)
    textbox(s, 9.2, 4.9, 3.5, 0.8, "Jahresbilanz:\nfast ausgeglichen.", size=15, bold=True,
            color=TEAL)
    footer(s, n, "Modell: 8.784 Stunden / Monatsbilanz, 2050; Details in 03_Modell/.")
    notes(s, "Die Jahresbilanz ist fast ausgeglichen: 131 Terawattstunden Nachfrage, "
             "121 heimische Erzeugung, 10 Import. Aber im Jänner und Februar fehlen "
             "23 Terawattstunden, im Sommer haben wir 13 zu viel. Wer nur die Jahreszahl "
             "liest, baut die falsche Infrastruktur.")


def slide_plan(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Der Plan")
    title(s, "135 TWh statt 283.")
    rule(s)
    rows = [
        ["Kennzahl", "2050"],
        ["Endenergie (bezahlt)", "135,5 TWh"],
        ["Stromnachfrage", "131 TWh"],
        ["heimische Erzeugung", "121 TWh"],
        ["Wasserstoff", "11 TWh (9 heimisch)"],
        ["Netto-Stromimport", "10,2 TWh (7,8 %)"],
        ["Importquote Endenergie", "13 %"],
        ["Investitionen bis 2050", "146 Mrd. €"],
        ["Jahreskosten", "13,9 Mrd. €/a"],
    ]
    table(s, rows, 0.7, 1.95, 5.7, 4.4, [3.3, 2.4], font_size=12)
    textbox(s, 6.9, 2.0, 5.6, 0.5, "121 TWh heimisch", size=22, bold=True, color=TEAL)
    bullets(s, 6.9, 2.65, 5.5, 3.2, [
        "48 TWh Wasserkraft",
        "28 TWh Wind",
        "38 TWh Photovoltaik",
        "5 TWh Biomasse",
        "11 TWh H₂, davon 9 im Inland",
        "10 TWh Winterimport",
    ], size=15, space_after=7)
    textbox(s, 6.9, 5.9, 5.6, 0.6,
            "−52 % Endenergie bei gleicher Nutzenergie.",
            size=15, bold=True, color=ORANGE)
    footer(s, n, "Modell 2050; Annahmen in 03_Modell/annahmen.md.")
    notes(s, "Der Plan: 135 Terawattstunden bezahlte Endenergie statt 283. "
             "Nicht durch Verzicht, sondern durch bessere Umwandlung: Wärmepumpe statt "
             "Kessel, E-Auto statt Verbrenner. 121 Terawattstunden heimische Erzeugung, "
             "11 Wasserstoff, 10 Import. Importquote 13 Prozent.")


def slide_build(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Der Ausbau")
    title(s, "Was gebaut werden muss.")
    rule(s)
    rows = [
        ["Technologie", "2050", "Zubau"],
        ["Photovoltaik", "36 GW", "+30 TWh"],
        ["Wind", "12 GW", "+19,5 TWh"],
        ["Wasserkraft", "14,1 GW", "+4,5 TWh"],
        ["Batterien", "10 GW / 40 GWh", "neu"],
        ["H₂-Speicher", "3 TWh", "neu"],
        ["Importkapazität", "12–15 GW + 6 GW Reserve", "+2–5 GW"],
    ]
    table(s, rows, 0.7, 2.0, 6.2, 3.2, [2.6, 2.0, 1.6], font_size=12)
    textbox(s, 7.4, 2.0, 5.0, 0.9, "350 km²", size=44, bold=True, color=ORANGE)
    textbox(s, 7.4, 2.75, 5.0, 0.5, "PV-Fläche = 0,4 % Österreichs", size=13, color=GRAY)
    textbox(s, 7.4, 3.55, 5.0, 0.9, "1.200–1.700", size=44, bold=True, color=TEAL)
    textbox(s, 7.4, 4.3, 5.0, 0.5, "Windräder, überwiegend Repowering", size=13, color=GRAY)
    textbox(s, 7.4, 5.2, 5.0, 0.9,
            "9 GW Import reichen nicht —\n12–15 GW + 6 GW Reserve.",
            size=16, bold=True, color=RED, spacing=1.15)
    footer(s, n, "Flächen: 60 % Dach, 40 % vorbelastete Flächen; Wind in Vorrangzonen.")
    notes(s, "Die Mengen: 36 Gigawatt PV, 12 Gigawatt Wind, 14,1 Wasserkraft, "
             "40 Gigawattstunden Batterien, 3 Terawattstunden Wasserstoff. "
             "350 Quadratkilometer PV, 0,4 Prozent Österreichs. 1.200 bis 1.700 Windräder. "
             "Und: 9 Gigawatt Import reichen nicht.")


def slide_hour(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Der Stress-Test")
    title(s, "9 GW reichen nicht.")
    rule(s)
    add_picture_fit(s, FIG / "stunden_winter.png", 0.55, 1.9, 8.5, 4.7)
    textbox(s, 9.25, 1.95, 3.4, 0.8, "1,49 TWh", size=40, bold=True, color=RED)
    textbox(s, 9.25, 2.65, 3.4, 0.5, "Lastabwurf bei 9 GW", size=12, color=GRAY)
    textbox(s, 9.25, 3.25, 3.4, 0.8, "501 h", size=40, bold=True, color=NAVY)
    textbox(s, 9.25, 3.95, 3.4, 0.5, "Stunden mit Defizit", size=12, color=GRAY)
    textbox(s, 9.25, 4.55, 3.4, 0.8, "8,2 GW", size=40, bold=True, color=ORANGE)
    textbox(s, 9.25, 5.25, 3.4, 0.5, "Spitze", size=12, color=GRAY)
    textbox(s, 9.25, 5.85, 3.5, 0.45, "15 GW → 0,04 TWh", size=13, bold=True, color=GREEN)
    textbox(s, 9.25, 6.25, 3.5, 0.45, "12 GW + 6 GW Reserve → 0,00", size=12, bold=True, color=GREEN)
    footer(s, n, "ERA5 2024, 9 Standorte, 8.784 h; Dispatch in 03_Modell/stundensimulation.py.")
    notes(s, "Jetzt der Punkt, an dem der Plan unbequem wird. Die Stundensimulation mit "
             "echtem Wetter 2024 zeigt: 9 Gigawatt Import decken die Energie, aber nicht "
             "die Spitze. 1,49 Terawattstunden Lastabwurf, 501 Stunden, bis 8,2 Gigawatt. "
             "Mit 15 Gigawatt sinkt es auf 0,04 Terawattstunden. Mit 12 Gigawatt "
             "Kuppel plus 6 Gigawatt inländischer Reserve auf null.")


def slide_storage(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Der Stress-Test")
    title(s, "Die Speicher sind im Dezember leer.")
    rule(s)
    add_picture_fit(s, FIG / "stunden_speicher.png", 0.55, 1.9, 12.2, 4.3)
    textbox(s, 0.7, 6.3, 12.0, 0.5,
            "Hydro füllt im Frühjahr, H₂ im Sommer. Beide sind im November leer — vor dem Winterpeak.",
            size=14, bold=True, color=RED)
    footer(s, n, "Speicherstände 2024, Szenario A: Hydro 3 TWh, Batterie 40 GWh, H₂ 1,5 TWh.")
    notes(s, "Die Speichergrafik ist die unbequemste. Hydro füllt sich im Frühjahr und "
             "ist im November leer. Wasserstoff füllt sich im Sommer und ist im November "
             "leer. Das sind Puffer, keine Jahresspeicher. Deshalb brauchen wir 3 "
             "Terawattstunden Wasserstoff und 12 bis 15 Gigawatt Import.")


def slide_heat(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Der blinde Fleck")
    title(s, "Wir heizen mit 1.900 °C auf 21 °C.")
    rule(s)
    add_picture_fit(s, FIG / "exergie_raumwaerme.png", 0.55, 1.9, 12.2, 4.5)
    textbox(s, 0.7, 6.45, 12.0, 0.4,
            "Raumwärme = 29 % der Endenergie. Hülle → Niedertemperatur → Wärmepumpe → Abwärme.",
            size=13, bold=True, color=TEAL)
    footer(s, n, "Exergie: Ex = Q(1 − T₀/T), T₀ = 20 °C; Wärmepumpe COP 3,5.")
    notes(s, "Raumwärme ist die primitivste Energienutzung: 86,5 Prozent Exergie rein, "
             "4,9 Prozent raus. Eine Gasheizung vernichtet über 90 Prozent der Exergie. "
             "Die Wärmepumpe ist mit 17 Prozent dreieinhalb Mal besser. Deshalb: Hülle "
             "zuerst, dann Niedertemperatur, dann Wärmepumpe.")


def slide_car(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Der blinde Fleck")
    title(s, "5,29 Millionen Autos.")
    rule(s)
    big_number(s, 0.7, 2.05, "5,29", "Mio. Pkw (573/1.000)", color=NAVY, size=46, width=2.9)
    big_number(s, 3.7, 2.05, "93", "TWh Verkehr (84 Öl)", color=RED, size=46, width=2.9)
    big_number(s, 6.7, 2.05, "19", "Mrd. € externe Kosten", color=ORANGE, size=46, width=2.9)
    big_number(s, 9.7, 2.05, "66", "km² Parkplätze", color=TEAL, size=46, width=3.0)
    line = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(3.55),
                             Inches(11.8), Inches(0.02))
    line.fill.solid(); line.fill.fore_color.rgb = PALE; line.line.fill.background()
    textbox(s, 0.7, 3.8, 6.0, 0.4, "Klimarat 2022: 93 Empfehlungen", size=16, bold=True, color=TEAL)
    bullets(s, 0.7, 4.3, 6.2, 2.0, [
        "90/50/30 km/h",
        "Parkraum, City-Maut, autofrei",
        "Pendlerpauschale reformieren",
        "Verbrenner-Ende 2027",
    ], size=13, space_after=4)
    textbox(s, 7.1, 3.8, 5.4, 0.4, "Fast nichts umgesetzt", size=16, bold=True, color=RED)
    textbox(s, 7.1, 4.3, 5.4, 1.8,
            "Ein E-Auto senkt den Auspuff —\nnicht den Stau, nicht die Fläche,\nnicht den Reifenabrieb.",
            size=14, color=INK, spacing=1.2)
    footer(s, n, "Quellen: Statistik Austria 2025; BMWET 2026; VCÖ 2022; Klimarat 2022.")
    notes(s, "Das Auto ist der größte fossile Block: 5,29 Millionen Pkw, 93 "
             "Terawattstunden Verkehr, 19 Milliarden Euro externe Kosten, 66 "
             "Quadratkilometer Parkplätze. Der Klimarat hat 90/50/30, Parkraum, "
             "Pendlerreform und das Verbrenner-Ende 2027 empfohlen. Fast nichts ist "
             "umgesetzt. Das ist der politische Skandal.")


def slide_dr(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Die Korrektur")
    title(s, "Demand Response ist Peak-Shaving.")
    rule(s)
    add_picture_fit(s, FIG / "dr_vergleich.png", 0.55, 1.9, 12.2, 4.4)
    textbox(s, 0.7, 6.35, 12.0, 0.5,
            "3 GW / 24 GWh verschieben 0,15 TWh — kein Ersatz für 12–15 GW Import oder 3 TWh H₂.",
            size=13, bold=True, color=RED)
    footer(s, n, "Stundensimulation: DR als virtueller Speicher, 90 % Effizienz.")
    notes(s, "Wir haben Demand Response eingebaut: 3 Gigawatt, 24 Gigawattstunden. "
             "Das Ergebnis ist ernüchternd: 0,15 Terawattstunden verschoben, 0,01 "
             "Terawattstunden weniger Lastabwurf. In einer Dunkelflaute gibt es nichts "
             "zu verschieben. DR ist Peak-Shaving, kein Winterersatz. Trotzdem sinnvoll: "
             "3 Gigawatt weniger Spitze.")


def slide_money(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Das Geld")
    title(s, "146 Milliarden gegen 317 Milliarden.")
    rule(s)
    add_picture_fit(s, FIG / "kosten.png", 0.55, 1.9, 8.3, 4.5)
    textbox(s, 9.1, 2.0, 3.6, 0.7, "13,9", size=42, bold=True, color=TEAL)
    textbox(s, 9.1, 2.65, 3.6, 0.4, "Mrd. €/a Systemkosten", size=12, color=GRAY)
    textbox(s, 9.1, 3.25, 3.6, 0.7, "643 €", size=42, bold=True, color=ORANGE)
    textbox(s, 9.1, 3.9, 3.6, 0.4, "pro Person und Jahr", size=12, color=GRAY)
    textbox(s, 9.1, 4.5, 3.6, 0.7, "14,5 Jahre", size=42, bold=True, color=GREEN)
    textbox(s, 9.1, 5.15, 3.6, 0.4, "statische Amortisation", size=12, color=GRAY)
    textbox(s, 9.1, 5.8, 3.6, 0.8,
            "Weiter-so: 25 × 12,7 = 317 Mrd. € Importe.",
            size=12, color=INK, spacing=1.1)
    footer(s, n, "Annualisierte CAPEX (WACC 5 %) + Importe; nicht die gesamte Energierechnung.")
    notes(s, "146 Milliarden Investition über 25 Jahre, 13,9 Milliarden pro Jahr. "
             "Das klingt viel, bis man es mit 317 Milliarden Importen im gleichen "
             "Zeitraum vergleicht. Die statische Amortisation liegt bei 14,5 Jahren. "
             "Es ist eine Umschichtung von Betriebs- zu Kapitalkosten.")


def slide_conditions(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Die Bedingungen")
    title(s, "Sechs Dinge müssen passieren.")
    rule(s)
    items = [
        ("1", "Netze + Verfahren", "10–15 Jahre Vorlauf — jetzt starten"),
        ("2", "Wind 0,7 GW/a", "2–3× schneller als historisch"),
        ("3", "Wärmepumpen 60.000/a", "2× schneller; Vorlauf ≤ 45 °C"),
        ("4", "12–15 GW Kuppel + 6 GW Reserve", "9 GW → 1,5 TWh; Reserve → 0"),
        ("5", "3 TWh H₂ + 3 GW DR", "Winterreserve und Peak-Shaving"),
        ("6", "Steuerbarkeit + Cyber", "Millionen Geräte, NIS2, offenes Protokoll"),
    ]
    for i, (num, head, sub) in enumerate(items):
        col = i % 2
        row = i // 2
        x = 0.7 + col * 6.1
        y = 1.95 + row * 1.55
        textbox(s, x, y, 0.55, 0.55, num, size=24, bold=True, color=ORANGE)
        textbox(s, x + 0.55, y - 0.02, 5.2, 0.4, head, size=16, bold=True, color=NAVY)
        textbox(s, x + 0.55, y + 0.38, 5.2, 0.5, sub, size=12, color=GRAY)
    textbox(s, 0.7, 6.55, 12.0, 0.4,
            "2030 ist die Deadline. Ein Jahr Verzögerung ≈ 40 Mt CO₂.",
            size=14, bold=True, color=RED)
    footer(s, n, "Raten: PV 2 GW/a, Wind 0,7 GW/a, WP 60.000/a; historische Werte geschätzt.")
    notes(s, "Sechs Bedingungen. Die wichtigste: Netze und Verfahren, weil sie 10 bis 15 "
             "Jahre Vorlauf haben. Dann Wind, Wärmepumpen, Importkapazität, Wasserstoff "
             "und die Steuerungsschicht. 2030 ist die Deadline, nicht 2050.")


def slide_decision(prs, n):
    s = blank(prs, NAVY)
    kicker(s, "Die Entscheidung", color=ORANGE)
    title(s, "Drei Entscheidungen 2027.", color=WHITE)
    rule(s)
    decisions = [
        ("1", "Netze + Verfahren", "Beschleunigungsgebiete, One-Stop-Shop, 380-kV-Ring."),
        ("2", "Wärme", "Keine neue Gasheizung; Sanierung, Wärmepumpe, ≤ 45 °C."),
        ("3", "Verkehr", "90/50/30, Parkraum, Pendlerreform, Verbrenner-Ende."),
    ]
    for i, (num, head, sub) in enumerate(decisions):
        y = 2.0 + i * 1.35
        textbox(s, 0.8, y, 0.7, 0.7, num, size=34, bold=True, color=ORANGE)
        textbox(s, 1.6, y - 0.05, 5.5, 0.5, head, size=22, bold=True, color=WHITE)
        textbox(s, 1.6, y + 0.45, 10.8, 0.5, sub, size=14, color=RGBColor(0xC9, 0xD8, 0xDE))
    textbox(s, 0.8, 6.15, 11.8, 0.7,
            "Österreich hat kein Erzeugungsproblem — es hat ein Strukturproblem.",
            size=18, bold=True, color=ORANGE)
    textbox(s, 0.8, 6.85, 11.8, 0.3,
            "Danke. Fragen? Details und Quellen im GitHub-Repo.",
            size=10, color=RGBColor(0x8F, 0xAA, 0xB6))
    notes(s, "Drei Entscheidungen: Netze und Verfahren, Wärme, Verkehr. Mehr braucht es "
             "2027 nicht. Der Schlusssatz: Österreich hat kein Erzeugungsproblem, es hat "
             "ein Strukturproblem. Danke.")


def slide_sources(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Backup")
    title(s, "Zahlen, Quellen, Grenzen.")
    rule(s)
    rows = [
        ["Zahl", "Quelle"],
        ["292,8 TWh; 64 %; 12,7 Mrd. €", "BMWET 2026 (Datenjahr 2025)"],
        ["121 TWh; 13,9 Mrd. €/a", "eigenes Modell, annahmen.yaml"],
        ["1,49 TWh Lastabwurf; 501 h", "ERA5 1995–2024, 9 Standorte, 9 GW"],
        ["5,29 Mio. Pkw; 573/1.000", "Statistik Austria, Kfz-Bestand 2025"],
        ["19 Mrd. € externe Kosten", "VCÖ 2022"],
        ["93 Empfehlungen", "Klimarat der Bürger:innen 2022"],
    ]
    table(s, rows, 0.7, 1.95, 8.3, 3.6, [4.2, 4.1], font_size=11)
    textbox(s, 9.3, 1.95, 3.2, 0.4, "Grenzen", size=16, bold=True, color=ORANGE)
    bullets(s, 9.3, 2.45, 3.4, 3.2, [
        "30 historische Wetterjahre, keine Klimaprojektion",
        "Keine Netzengpässe",
        "Keine Intraday-Märkte",
        "DR als virtueller Speicher",
        "Politische Machbarkeit geschätzt",
        "2050 ohne Plan: Extrapolation",
    ], size=11, space_after=6)
    src = textbox(s, 0.7, 5.55, 12.0, 0.28,
                  "Quelle: BMWET, Energie in Österreich 2026 (PDF)",
                  size=10, color=TEAL)
    src.text_frame.paragraphs[0].runs[0].hyperlink.address = "https://www.bmwet.gv.at/dam/jcr:977280a2-105d-4c9d-8f0a-d8616af5db72/BMWET_EnOE2026_final_barrierefrei.pdf"
    textbox(s, 0.7, 5.9, 12.0, 0.4,
            "Reproduzierbar: uv run python 03_Modell/modell.py · stundensimulation.py · adaequanz_analyse.py",
            size=11, color=TEAL)
    textbox(s, 0.7, 6.35, 12.0, 0.3,
            "github.com/blurbler2/wir-retten-oesterreich", size=11, color=GRAY)
    footer(s, n, "Annahmen in 03_Modell/annahmen.yaml; Skript in 05_Praesentation/pitch-gruppe-1.md.")
    notes(s, "Backup für Fragen: Zahlen, Quellen, Grenzen. Das Modell ist reproduzierbar; "
             "die wichtigsten Grenzen sind die fehlende Netzsimulation und die "
             "historische Wetterverteilung ohne Klimaprojektion.")


def slide_law(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Backup · Recht")
    title(s, "Die Technik ist gelöst. Der Engpass ist das Recht.")
    rule(s)
    textbox(s, 0.7, 1.95, 5.5, 0.35, "EU", size=15, bold=True, color=TEAL)
    bullets(s, 0.7, 2.4, 5.5, 3.0, [
        "RED III: 42,5 % Erneuerbare, Beschleunigungsgebiete",
        "ETS2 ab 2027: CO2-Preis auf Wärme und Verkehr",
        "NC RfG / DCC / SOGL: Anschluss, Systembetrieb",
        "NIS2: Cybersecurity für kritische Infrastruktur",
        "TEN-E: Strom-, H2- und CO2-Korridore",
    ], size=11.5, space_after=5)
    divider = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.55), Inches(1.95),
                                Inches(0.02), Inches(3.4))
    divider.fill.solid(); divider.fill.fore_color.rgb = PALE; divider.line.fill.background()
    textbox(s, 6.85, 1.95, 5.7, 0.35, "Österreich", size=15, bold=True, color=TEAL)
    bullets(s, 6.85, 2.4, 5.7, 3.0, [
        "EAG: +27 TWh erneuerbarer Strom bis 2030",
        "ElWOG / ElWG: Markt, Netze, Digitalisierung",
        "TAEV / TOR: Tarife, technische Regeln",
        "UVP-G / WRG: Verfahren, Wasserrecht",
        "9 Länder, 120 Netzbetreiber, Atomverbot",
    ], size=11.5, space_after=5)
    levers = [
        ("Beschleunigen", "RED III, UVP-G, One-Stop-Shop"),
        ("Bepreisen", "ETS2 2027, CO2-Preis, TAEV"),
        ("Absichern", "NIS2, TOR, Sektor-CERT"),
    ]
    for i, (head, body) in enumerate(levers):
        card(s, 0.7 + i * 4.05, 3.55, 3.75, 1.35, head, body, color=ORANGE)

    box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.7), Inches(5.55),
                            Inches(11.9), Inches(1.05))
    box.fill.solid(); box.fill.fore_color.rgb = RGBColor(0xFB, 0xEE, 0xE8)
    box.line.color.rgb = ORANGE; box.line.width = Pt(1)
    textbox(s, 0.9, 5.68, 11.5, 0.35,
            "Was fehlt: verbindliche Sektorziele, Bestandskessel-Aus, Bodenschutz, One-Stop-Shop.",
            size=12, bold=True, color=NAVY)
    textbox(s, 0.9, 6.08, 11.5, 0.3,
            "Politische Vorhaben vor der Präsentation verifizieren; Details in 00_Grundlagen/04_Recht.md.",
            size=9, color=GRAY)
    footer(s, n, "Rechtslage 2026; konkrete Novellen vor Präsentation prüfen.")
    notes(s, "Recht ist der Engpass: Die Technik ist da, aber Verfahren, Kompetenzen "
             "und Netzzugang bremsen. EU: RED III, ETS2 2027, Netzwerkkodizes, NIS2. "
             "National: EAG, ElWOG/ElWG, TAEV/TOR, UVP/WRG, neun Länder, 120 "
             "Netzbetreiber. Offen: Sektorziele, Bestandskessel, Bodenschutz, "
             "One-Stop-Shop. Vor der Präsentation die konkreten Novellen prüfen.")


def slide_business(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Backup · Geschäftsmodelle")
    title(s, "Das ist ein Markt, kein Verzicht.")
    rule(s)
    cards = [
        ("Aggregator / VPP", "3 GW Demand Response + 10 GW Batterien; Regelenergie, Peak-Shaving, Importrampen."),
        ("Steuerbox + Cyber", "2–3 Mrd. €; Millionen Geräte; Exportprodukt – heute ist das Regal leer."),
        ("Contracting", "55 Mrd. € Sanierung + 14 Mrd. € Wärmepumpen; löst den Split-Incentive."),
        ("Energiegemeinschaften", "EAG-Rahmen; lokale Wertschöpfung, Bürgerbeteiligung, Akzeptanz."),
        ("Abwärme-Contracting", "Rechenzentren, Kläranlagen, Industrie → Fernwärme 35–50 °C."),
        ("Mobility-as-a-Service", "2,3 Mio. Pkw weniger = 12–18 Mrd. €/a Ausgabenverschiebung."),
    ]
    for i, (head, body) in enumerate(cards):
        col = i % 3
        row = i // 3
        card(s, 0.7 + col * 4.05, 1.95 + row * 1.85, 3.75, 1.6, head, body)
    textbox(s, 0.7, 5.85, 11.9, 0.4,
            "Dazu: Repowering, Agri-PV, Parkplatz-PV, Batterie-Recycling, H2-Elektrolyse.",
            size=12, bold=True, color=TEAL)
    footer(s, n, "Marktgrößen aus dem Modell; keine Unternehmens-Businesspläne.")
    notes(s, "Geschäftsmodelle: Aggregatoren für 3 GW DR und 10 GW Batterien; "
             "Steuerbox/Cyber als Exportprodukt; Contracting für Sanierung und "
             "Wärmepumpen; Energiegemeinschaften; Abwärme; Mobility-as-a-Service. "
             "Die Transformation ist ein Markt, kein Verzicht.")


def slide_value(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Backup · Nutzen")
    title(s, "Niemand will kWh.")
    rule(s)
    textbox(s, 0.7, 1.95, 5.3, 0.35, "Der Nutzen", size=15, bold=True, color=TEAL)
    bullets(s, 0.7, 2.45, 5.3, 2.8, [
        "warme Räume und Warmwasser",
        "Mobilität und Zugang",
        "Prozesswärme und Dampf",
        "Licht, IKT, Kühlung",
        "Energie ist Mittel, nicht Zweck",
    ], size=13, space_after=7)
    textbox(s, 6.4, 1.95, 6.1, 0.35, "Die Effizienz-Dividende", size=15, bold=True, color=TEAL)
    rows = [
        ["Umwandlung", "vorher", "nachher"],
        ["Verbrenner → E-Pkw", "0,50–0,70", "0,15–0,20 kWh/pkm"],
        ["Gaskessel → WP", "0,9", "COP 3,5"],
        ["Endenergie", "292,8 TWh", "135,5 TWh"],
    ]
    table(s, rows, 6.4, 2.45, 6.1, 1.9, [2.5, 1.6, 2.0], font_size=10.5)
    textbox(s, 6.4, 4.55, 6.1, 0.5, "−70 % pro Umwandlung, −52 % gesamt.",
            size=12, bold=True, color=ORANGE)
    box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.7), Inches(5.55),
                            Inches(11.9), Inches(1.05))
    box.fill.solid(); box.fill.fore_color.rgb = RGBColor(0xE8, 0xF1, 0xEC)
    box.line.color.rgb = GREEN; box.line.width = Pt(1)
    textbox(s, 0.9, 5.68, 11.5, 0.35,
            "Keine Grundlagenerfindung fehlt. Es fehlt Systemtechnik: Steuerbox, Aggregator-Protokoll, H2-Saisonspeicher, Zement-CO2.",
            size=11, bold=True, color=NAVY)
    textbox(s, 0.9, 6.08, 11.5, 0.3,
            "Alles andere ist Skalierung: PV, Wind, Wärmepumpen, Elektrolyse, Batterien, Netze.",
            size=9, color=GRAY)
    footer(s, n, "Quellen: BMWET 2026; Modell 2050; Exergie in 09_Raumwaerme-und-Kuehlung.md.")
    notes(s, "Niemand will kWh, alle wollen Nutzen: warme Räume, Mobilität, "
             "Prozesswärme, Licht. Die Effizienz-Dividende ist der Grund, warum "
             "die Endenergie halbiert wird: Verbrenner zu E-Auto minus 70 Prozent, "
             "Gaskessel zu Wärmepumpe minus 70 Prozent. Keine Grundlagenerfindung "
             "fehlt; es fehlt Systemtechnik und Skalierung.")



def slide_honest(prs, n):
    s = blank(prs, NAVY)
    kicker(s, "Umsetzung", color=ORANGE)
    title(s, "Wie retten wir Österreich wirklich?", color=WHITE)
    rule(s)
    textbox(s, 0.8, 1.95, 5.6, 0.35, "Die fünf Hebel", size=15, bold=True, color=ORANGE)
    bullets(s, 0.8, 2.4, 5.7, 2.9, [
        "Verfahren + Netze: 10–15 Jahre Vorlauf — jetzt",
        "Preise ehrlich: 1,04 Mrd. €/a Subventionen weg",
        "Bestand + Mietrecht: 18,2 TWh Gas im Gebäude",
        "Institutionen: Sektorziele, Klimarat binden",
        "Anpassung: 2,3 Mrd. €/a, sonst 10 Mrd. €/a Schaden",
    ], size=11.5, color=WHITE, space_after=6)
    textbox(s, 6.9, 1.95, 5.6, 0.35, "Was du tun kannst", size=15, bold=True, color=ORANGE)
    bullets(s, 6.9, 2.4, 5.6, 2.9, [
        "Beruf > Konsum: Netze, WP, Steuerung bauen",
        "Lokal Ja sagen: Wind, Rad, Energiegemeinschaft",
        "Heizung, Auto, Flug: die großen Posten",
        "Erzählweise: Ausgabenverschiebung, nicht Verzicht",
    ], size=11.5, color=WHITE, space_after=6)
    textbox(s, 0.8, 3.95, 11.8, 0.8,
            "Österreich rettet nicht das Weltklima — aber es kann sich selbst retten.",
            size=22, bold=True, color=WHITE)
    textbox(s, 0.8, 4.75, 11.8, 0.5,
            "68 Mt CO₂e = 0,13 % global · 12,7 Mrd. € Importe · +3,1 °C bereits erreicht",
            size=12, color=RGBColor(0xC9, 0xD8, 0xDE))
    textbox(s, 0.8, 5.75, 11.8, 0.7,
            "Die Machbarkeit ist nicht das Problem — die Umsetzung ist es.",
            size=18, bold=True, color=ORANGE)
    textbox(s, 0.8, 6.45, 11.8, 0.5,
            "Die Physik ist gelöst, die Ökonomie rechnet sich, die Legitimation liegt vor. Was fehlt, ist Beharrlichkeit.",
            size=10, color=RGBColor(0xC9, 0xD8, 0xDE))
    footer(s, n, "Details: 01_Gruppe-1-National/13_Umsetzung.md")
    notes(s, "Die ehrliche Antwort: Österreich rettet nicht das Weltklima, aber "
             "sich selbst vor Abhängigkeit und Schäden. Der Engpass ist nicht "
             "Technik oder Geld, sondern Umsetzung. Fünf Hebel: Verfahren/Netze, "
             "Preise, Bestand/Mietrecht, Institutionen, Anpassung. Und persönlich: "
             "Beruf, lokal Ja sagen, die großen Posten, die Erzählweise.")



def slide_world(prs, n):
    s = blank(prs, NAVY)
    kicker(s, "Welt", color=ORANGE)
    title(s, "Was Österreich für die Welt tun kann.", color=WHITE)
    rule(s)
    textbox(s, 0.8, 1.95, 5.8, 0.35, "Die Mechanik: Lernkurven", size=15, bold=True, color=ORANGE)
    bullets(s, 0.8, 2.4, 5.9, 2.6, [
        "PV seit 1990: >99 % billiger; Batterien ~97 %; Wind ~70 %",
        "Sauber muss billiger sein als fossil, sonst skaliert es nicht",
        "Jedes gebaute GW senkt den Preis für alle, weltweit",
        "China baut PV nicht wegen Paris, sondern wegen des Preises",
    ], size=11.5, color=WHITE, space_after=6)
    textbox(s, 6.9, 1.95, 5.6, 0.35, "Vier Schlachtfelder", size=15, bold=True, color=ORANGE)
    bullets(s, 6.9, 2.4, 5.6, 2.6, [
        "Kapital: 10–15 % Zinsen im Süden statt 3–5 %",
        "Harte Reste: Zement, Schifffahrt, Luftfahrt, Dünger",
        "Leapfrogging: 3 Mrd. Menschen bauen neu — ohne Auto-Fehler",
        "Kooperation: CBAM, Standards, Klubs statt Weltgesetz",
    ], size=11.5, color=WHITE, space_after=6)
    textbox(s, 0.8, 4.55, 11.8, 0.7,
            "Der Hebel ist die Kostenkurve: sauber muss billiger werden.",
            size=21, bold=True, color=ORANGE)
    textbox(s, 0.8, 5.3, 11.8, 0.5,
            "Karriere im Engpass > Konsum: Netze, Speicher-Systemtechnik, Steuerung, Klimafinanzierung.",
            size=12, color=RGBColor(0xC9, 0xD8, 0xDE))
    textbox(s, 0.8, 6.0, 11.8, 0.5,
            "Österreich ist dein Pilotprojekt. Du bist in der Ausbildung zum Betriebspersonal.",
            size=10, italic=True, color=RGBColor(0xC9, 0xD8, 0xDE))
    footer(s, n, "Details: 01_Gruppe-1-National/14_Welt.md")
    notes(s, "Die Welt wird nicht von Helden oder Konferenzen gerettet, sondern "
             "von Kostenkurven, Kapitalströmen und Kopiervorlagen. PV ist seit "
             "1990 um über 99 Prozent billiger geworden — deshalb skaliert sie. "
             "Die vier Engpässe: billiges Kapital, harte Reste (Zement, Schiffe, "
             "Flug), Leapfrogging für 3 Milliarden Menschen, Kooperation. "
             "Persönlich: Karriere im Engpass ist der größte Hebel.")



def slide_balance(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Backup: Energiebilanz")
    title(s, "Import, Export und Abregelung getrennt.")
    rule(s)
    rows = [
        ["Szenario", "Import", "Export", "Abregelung", "Netto", "Lastabwurf"],
        ["A: 9 GW", "19,4", "8,4", "1,2", "11,0", "1,49"],
        ["H: 15 GW", "20,9", "8,4", "1,2", "12,5", "0,04"],
        ["S: 12 GW + 6 GW Reserve", "19,8", "8,4", "1,2", "11,4", "0,00"],
    ]
    table(s, rows, 0.7, 2.0, 11.9, 2.7, [3.8, 1.5, 1.5, 1.7, 1.5, 1.9], font_size=12)
    textbox(s, 0.7, 5.05, 11.9, 0.7,
            "Netto = Import − Export. Abregelung ist weder Import noch Export.",
            size=16, bold=True, color=ORANGE)
    textbox(s, 0.7, 5.75, 11.9, 0.8,
            "Monatsmodell 10,2 TWh vs. Stunde 11,0 TWh: Differenz aus Speicherverlusten, "
            "Abregelung und der fixen Elektrolyse-Last. Keine Doppelzählung.",
            size=11, color=GRAY)
    footer(s, n, "ERA5 2024; Details in 03_Modell/stunden_ergebnisse.md.")
    notes(s, "Diese Backup-Folie beantwortet die Nettoimport-Frage. Import, Export "
             "und Abregelung werden getrennt ausgewiesen. A: 19,4 minus 8,4 ergibt "
             "11,0 Terawattstunden netto. H: 20,9 minus 8,4 ergibt 12,5. S mit "
             "12 Gigawatt Kuppel und 6 Gigawatt Reserve hat null Lastabwurf. "
             "Die Elektrolyse ist fixe Last; der H2-Speicher wird nicht zusätzlich "
             "aus Überschuss geladen.")



def slide_method(prs, n):
    s = blank(prs, NAVY)
    kicker(s, "Methodik · in 30 Sekunden")
    title(s, "Was hier gerechnet wird.", color=WHITE)
    rule(s)
    cols = [
        ("Adäquanz", [
            "Fachbegriff: resource adequacy",
            "Jede Stunde: Erzeugung + Speicher + Importe ≥ Last?",
            "Netzbetreiber und ENTSO-E nutzen solche Analysen.",
        ]),
        ("Wetterjahr", [
            "Ein historisches Jahr mit stündlichem Wetter.",
            "30 Jahre 1995–2024, je 8.760/8.784 Stunden.",
            "30 einzelne Jahresläufe, 262.992 h; keine Prognose.",
        ]),
        ("3-h-Standard", [
            "LOLE ≤ 3 h/a",
            "Höchstens 3 Stunden pro Jahr ohne Deckung.",
            "Planungsrichtwert, kein Naturgesetz; Ziele variieren.",
        ]),
    ]
    for i, (head, items) in enumerate(cols):
        x = 0.7 + i * 4.05
        textbox(s, x, 2.0, 3.7, 0.35, head, size=16, bold=True, color=ORANGE)
        bullets(s, x, 2.45, 3.7, 2.7, items, size=12, color=WHITE,
                space_after=9, bullet_color=WHITE)
    textbox(s, 0.7, 5.55, 11.9, 0.6,
            "30 Wetterjahre sind kein 30-Jahres-Lauf: Wir rechnen jedes Jahr einzeln, "
            "damit ein schlechtes Jahr nicht im Mittel verschwindet.",
            size=14, bold=True, color=WHITE)
    textbox(s, 0.7, 6.2, 11.9, 0.35,
            "Zahlenstand v2.2 (2026) · Basis 2025: BMWET/Statistik Austria · "
            "Wetter: ERA5/Open-Meteo 1995–2024, 9 Standorte",
            size=10, color=RGBColor(0xC9, 0xD8, 0xDE))
    footer(s, n, "Details: 10_Stundensimulation.md; Annahmen: annahmen.yaml")
    notes(s, "Kurz die Begriffe: Adäquanz ist der Fachbegriff dafür, ob das System "
             "jede Stunde die Last decken kann. Wir spielen 30 historische Wetterjahre "
             "einzeln durch, nicht ein fortlaufendes 30-Jahres-Szenario. Der 3-h-Standard "
             "bedeutet LOLE kleiner gleich 3 Stunden pro Jahr; das ist ein Planungsrichtwert, "
             "kein Naturgesetz.")


def slide_status(prs, n):
    s = blank(prs, WHITE)
    kicker(s, "Ausgangslage")
    title(s, "Heute, 2050 ohne Plan, 2050 mit Plan.")
    rule(s)
    textbox(s, 0.7, 1.72, 11.9, 0.28,
            "Politische Ziele: Österreich klimaneutral 2040 · EU 2050 · −55 % bis 2030 (EU)",
            size=10.5, color=GRAY)
    cols = [
        ("Heute (2025)", ORANGE, [
            "292,8 TWh Endenergie (2025)*",
            "64 % Importe; 12,7 Mrd. €/a",
            "~68 Mt CO₂e",
            "Strom: 22 %, davon 90 % erneuerbar",
        ]),
        ("2050 ohne Plan", RED, [
            "292,8 TWh bleiben",
            "12,7 Mrd. €/a Importe → 317 Mrd. € bis 2050",
            "~68 Mt CO₂e/a bleiben",
            "Klimaschäden 2 → 10 Mrd. €/a",
            "Ziele 2030/2040/2050 verfehlt",
        ]),
        ("2050 mit Plan", GREEN, [
            "135,5 TWh bezahlt (−52 %)",
            "121 TWh heimisch; 13 % Import",
            "9,6 Mt Rest-CO₂e",
            "87 % Selbstversorgung; 13,9 Mrd. €/a",
            "2040 non-ETS netto null; 2050 Senken",
        ]),
    ]
    for i, (head, color, items) in enumerate(cols):
        x = 0.7 + i * 4.05
        textbox(s, x, 2.05, 3.7, 0.35, head, size=16, bold=True, color=color)
        bullets(s, x, 2.5, 3.7, 2.9, items, size=11, color=INK,
                space_after=8, bullet_color=INK)
    textbox(s, 0.7, 5.55, 11.9, 0.5,
            "Agenda: 2026–30 Netze, Verfahren, Wärme, Verkehr → 2030–40 PV/Wind, "
            "Wärmepumpen, Industrie → 2040–50 Speicher, H₂, Senken.",
            size=12.5, bold=True, color=NAVY)
    textbox(s, 0.7, 6.15, 11.9, 0.3,
            "„2050 ohne Plan“ ist eine Extrapolation, kein eigener Modelllauf.",
            size=9.5, italic=True, color=GRAY)
    src = textbox(s, 0.7, 6.55, 11.9, 0.22,
                  "Quelle: BMWET, Energie in Österreich 2026 (PDF)",
                  size=8.5, color=GRAY)
    src.text_frame.paragraphs[0].runs[0].hyperlink.address = "https://www.bmwet.gv.at/dam/jcr:977280a2-105d-4c9d-8f0a-d8616af5db72/BMWET_EnOE2026_final_barrierefrei.pdf"
    footer(s, n, "Datenjahr 2025; AAR2 2025; eigenes Modell v2.2.")
    notes(s, "Die Ausgangslage in drei Spalten: heute, 2050 ohne Strukturreform, "
             "2050 mit dem Plan. Ohne Plan bleiben Importe, Emissionen und Schäden; "
             "die Ziele 2030/2040/2050 werden verfehlt. Mit Plan sinkt die bezahlte "
             "Endenergie auf 135,5 TWh, 121 TWh kommen heimisch, 13 Prozent Import, "
             "9,6 Mt Restemissionen. Die Agenda: 2026–30 Netze/Verfahren/Wärme/Verkehr, "
             "2030–40 Ausbau und Industrie, 2040–50 Speicher/Senken. Die BAU-Spalte ist "
             "eine Extrapolation, kein Modelllauf.")


def main():
    prs = new_deck()
    slide_title(prs)
    slides = [
        slide_method, slide_status, slide_problem, slide_blocks, slide_winter, slide_plan,
        slide_build, slide_hour, slide_storage, slide_heat, slide_car,
        slide_dr, slide_money, slide_conditions, slide_decision,
        slide_sources, slide_law, slide_business, slide_value,
        slide_honest, slide_world, slide_balance,
    ]
    for n, fn in enumerate(slides, start=2):
        fn(prs, n)
    prs.save(OUT)
    print("Geschrieben:", OUT)


if __name__ == "__main__":
    main()
