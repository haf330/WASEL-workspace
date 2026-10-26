"""Build the A0 landscape concept poster for the delivery recovery project."""

from __future__ import annotations

from math import atan2, cos, pi, sin
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A0, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "agentic_delivery_recovery_a0_draft.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

FONT_DIR = Path("/System/Library/Fonts/Supplemental")
pdfmetrics.registerFont(TTFont("Poster", str(FONT_DIR / "Arial.ttf")))
pdfmetrics.registerFont(TTFont("Poster-Bold", str(FONT_DIR / "Arial Bold.ttf")))
pdfmetrics.registerFontFamily("Poster", normal="Poster", bold="Poster-Bold")

W, H = landscape(A0)
PAPER = colors.HexColor("#F6F5F0")
NAVY = colors.HexColor("#102B36")
INK = colors.HexColor("#183641")
MUTED = colors.HexColor("#526A72")
TEAL = colors.HexColor("#087E7B")
MINT = colors.HexColor("#DDF1E9")
CORAL = colors.HexColor("#D85F4A")
BLUSH = colors.HexColor("#FBEAE3")
GOLD = colors.HexColor("#E8AA49")
SAND = colors.HexColor("#F6EBD7")
PALE = colors.HexColor("#ECF0EC")
LINE = colors.HexColor("#C7D5D1")
WHITE = colors.white

c = canvas.Canvas(str(OUTPUT), pagesize=(W, H), pageCompression=1)
c.setTitle("When a Route Breaks, Delivery Recovers - A0 Poster Draft")
c.setAuthor("Agentic Systems Project")
c.setSubject("Application-oriented concept poster; no pilot or evaluation results claimed")


def py(top: float) -> float:
    return H - top


def rect(x: float, top: float, width: float, height: float, fill, radius=0, stroke=None, sw=2):
    c.setFillColor(fill)
    c.setStrokeColor(stroke or fill)
    c.setLineWidth(sw)
    bottom = H - top - height
    if radius:
        c.roundRect(x, bottom, width, height, radius, fill=1, stroke=int(stroke is not None))
    else:
        c.rect(x, bottom, width, height, fill=1, stroke=int(stroke is not None))


def rule(x1, top1, x2, top2, color=LINE, width=2):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x1, py(top1), x2, py(top2))


def arrow(x1, top1, x2, top2, color=TEAL, width=4, head=12):
    rule(x1, top1, x2, top2, color, width)
    angle = atan2(top2 - top1, x2 - x1)
    for offset in (-0.55, 0.55):
        back = angle + pi + offset
        rule(x2, top2, x2 + head * cos(back), top2 + head * sin(back), color, width)


def txt(x, top, value, size=30, font="Poster", color=INK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawString(x, H - top - size, value)


def center(cx, top, value, size=30, font="Poster", color=INK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawCentredString(cx, H - top - size, value)


def paragraph(x, top, width, value, size=29, leading=None, color=INK, max_bottom=None):
    style = ParagraphStyle(
        name="poster-paragraph",
        fontName="Poster",
        fontSize=size,
        leading=leading or size * 1.3,
        textColor=color,
        alignment=TA_LEFT,
        spaceAfter=0,
    )
    p = Paragraph(value, style)
    _, height = p.wrap(width, H)
    if max_bottom is not None and top + height > max_bottom:
        raise ValueError(f"Paragraph overflows: {value[:60]!r} ({top + height:.0f} > {max_bottom:.0f})")
    p.drawOn(c, x, H - top - height)
    return height


def eyebrow(x, top, value, color=TEAL):
    txt(x, top, value.upper(), 22, "Poster-Bold", color)


def card(x, top, width, height, fill=WHITE, border=None):
    rect(x, top, width, height, fill, radius=25, stroke=border)


def section(x, top, number, title, width):
    eyebrow(x, top, number)
    txt(x, top + 36, title, 43, "Poster-Bold")
    rule(x, top + 112, x + width, top + 112)


def bullet(x, top, width, title, detail, accent=TEAL, body_size=27):
    c.setFillColor(accent)
    c.circle(x + 10, py(top + 23), 9, fill=1, stroke=0)
    txt(x + 35, top, title, 29, "Poster-Bold", INK)
    return paragraph(x + 35, top + 43, width - 35, detail, body_size, body_size * 1.3, MUTED)


def pill(x, top, width, label, fill=MINT, color=TEAL, height=54, size=23):
    rect(x, top, width, height, fill, radius=height / 2)
    center(x + width / 2, top + (height - size) / 2 - 3, label, size, "Poster-Bold", color)


def flow_step(x, top, width, height, number, title, body, fill=WHITE, accent=TEAL):
    rect(x, top, width, height, fill, radius=19, stroke=LINE, sw=1.5)
    c.setFillColor(accent)
    c.circle(x + 52, py(top + height / 2), 27, fill=1, stroke=0)
    center(x + 52, top + height / 2 - 19, str(number), 29, "Poster-Bold", WHITE)
    txt(x + 98, top + 14, title, 32, "Poster-Bold", INK)
    paragraph(x + 98, top + 55, width - 130, body, 24, 29, MUTED, max_bottom=top + height - 8)


# Header ---------------------------------------------------------------------
rect(0, 0, W, H, PAPER)
rect(0, 0, W, 392, NAVY)
rect(0, 385, W, 8, TEAL)
eyebrow(90, 55, "503N / 798S  |  AGENTIC SYSTEMS  |  FALL 2026", colors.HexColor("#7BDED0"))
txt(88, 117, "WHEN A ROUTE BREAKS,", 91, "Poster-Bold", WHITE)
txt(88, 218, "DELIVERY RECOVERS.", 91, "Poster-Bold", WHITE)
paragraph(
    2070,
    112,
    1180,
    "<b>Agentic Delivery Recovery</b><br/>A dispatcher operations room that investigates disruptions, coordinates replacement drivers, and verifies every order's outcome.",
    34,
    47,
    WHITE,
    max_bottom=345,
)

# An abstract route on the right of the title.
for cx, ct, r, color in [(1870, 113, 15, GOLD), (1955, 205, 14, TEAL), (1875, 299, 15, CORAL)]:
    c.setFillColor(color)
    c.circle(cx, py(ct), r, fill=1, stroke=0)
rule(1870, 113, 1955, 205, colors.HexColor("#5A8590"), 5)
rule(1955, 205, 1875, 299, colors.HexColor("#5A8590"), 5)

X1, CW1 = 88, 1010
X2, CW2 = 1140, 1088
X3, CW3 = 2270, 1012

# Column 1 -------------------------------------------------------------------
card(X1, 435, CW1, 500)
section(X1 + 34, 465, "01 / USER + PROBLEM", "The route stops. Work multiplies.", CW1 - 68)
paragraph(
    X1 + 34,
    607,
    CW1 - 68,
    "When a driver cannot finish, dispatchers piece together messages, the live manifest, and driver availability. They must reassign undelivered orders, arrange a physical handoff, and update affected people.",
    31,
    41,
    max_bottom=803,
)
eyebrow(X1 + 34, 817, "REFERENCE OPERATION", MUTED)
pill(X1 + 34, 857, 284, "LEBANON-WIDE", PALE, INK, 52, 21)
pill(X1 + 332, 857, 290, "40 DRIVERS", PALE, INK, 52, 22)
pill(X1 + 636, 857, 337, "ONE DISPATCH TEAM", PALE, INK, 52, 20)

card(X1, 965, CW1, 585)
section(X1 + 34, 995, "02 / AGENTIC JUSTIFICATION", "An adaptive recovery loop", CW1 - 68)
bullet(X1 + 34, 1133, CW1 - 68, "Interpret", "Understand Arabic, English, Arabizi, or voice reports; ask only for missing critical facts.")
bullet(X1 + 34, 1260, CW1 - 68, "Negotiate", "Approach suitable drivers, interpret refusals and constraints, and seek provisional acceptances.")
bullet(X1 + 34, 1387, CW1 - 68, "Revise", "Build a new plan when offers fail or conditions change, then explain it to the dispatcher.")

card(X1, 1580, CW1, 605)
section(X1 + 34, 1610, "03 / RESPONSIBILITY", "Autonomy with hard edges", CW1 - 68)
rect(X1 + 34, 1750, CW1 - 68, 125, MINT, 16)
txt(X1 + 58, 1770, "AGENT", 27, "Poster-Bold", TEAL)
paragraph(X1 + 285, 1768, CW1 - 345, "Questions, driver offers, plan construction, replanning, escalation.", 27, 35, INK, 1860)
rect(X1 + 34, 1890, CW1 - 68, 125, PALE, 16)
txt(X1 + 58, 1910, "SOFTWARE", 27, "Poster-Bold", INK)
paragraph(X1 + 285, 1908, CW1 - 345, "Capacity holds, whole-order rules, validation, custody and audit state.", 27, 35, INK, 2000)
rect(X1 + 34, 2030, CW1 - 68, 125, SAND, 16)
txt(X1 + 58, 2050, "DISPATCHER", 27, "Poster-Bold", colors.HexColor("#88602A"))
paragraph(X1 + 285, 2048, CW1 - 345, "Approves assignments, reschedules, returns, or takes over.", 27, 35, INK, 2140)

# Column 2 -------------------------------------------------------------------
card(X2, 435, CW2, 1235)
section(X2 + 34, 465, "04 / ILLUSTRATIVE INCIDENT", "From report to accounted outcome", CW2 - 68)

FX = X2 + 83
FW = CW2 - 166
flow_step(FX, 603, FW, 124, 1, "Driver reports interruption", "Registered sender, active route, live undelivered manifest.", BLUSH, CORAL)
arrow(X2 + CW2 / 2, 731, X2 + CW2 / 2, 754, TEAL)
flow_step(FX, 762, FW, 124, 2, "Agent investigates", "Checks safety and location; asks a short question when a critical fact is missing.")
arrow(X2 + CW2 / 2, 890, X2 + CW2 / 2, 913, TEAL)

rect(FX, 922, FW, 207, WHITE, 19, LINE, 1.5)
c.setFillColor(TEAL)
c.circle(FX + 52, py(965), 27, fill=1, stroke=0)
center(FX + 52, 946, "3", 29, "Poster-Bold", WHITE)
txt(FX + 98, 942, "Agent seeks provisional offers", 32, "Poster-Bold")
paragraph(FX + 98, 988, FW - 130, "A first candidate declines. Two others accept separate batches of complete orders.", 26, 33, MUTED, 1055)
pill(FX + 98, 1060, 192, "A  DECLINES", BLUSH, CORAL, 48, 20)
pill(FX + 304, 1060, 235, "B  2 ORDERS", MINT, TEAL, 48, 20)
pill(FX + 553, 1060, 235, "C  3 ORDERS", MINT, TEAL, 48, 20)

arrow(X2 + CW2 / 2, 1133, X2 + CW2 / 2, 1156, TEAL)
flow_step(FX, 1164, FW, 124, 4, "Validate + dispatcher approval", "Hard rules are checked. The dispatcher approves an exact plan version.", SAND, colors.HexColor("#AD782E"))
arrow(X2 + CW2 / 2, 1292, X2 + CW2 / 2, 1315, TEAL)
flow_step(FX, 1323, FW, 124, 5, "Meet, scan, confirm", "Each receiver takes a complete batch; both drivers confirm parcel IDs before custody changes.")
arrow(X2 + CW2 / 2, 1451, X2 + CW2 / 2, 1474, TEAL)
flow_step(FX, 1482, FW, 124, 6, "Follow every order", "Delivered, approved reschedule, or confirmed physical return; no custody dispute.")

card(X2, 1700, CW2, 485, NAVY)
eyebrow(X2 + 35, 1735, "05 / TECHNICAL SHAPE", colors.HexColor("#86DFD0"))
txt(X2 + 35, 1772, "One incident agent. Durable state.", 43, "Poster-Bold", WHITE)
rect(X2 + 35, 1850, 290, 140, colors.HexColor("#24505A"), 14)
center(X2 + 180, 1884, "INCIDENT AGENT", 27, "Poster-Bold", WHITE)
center(X2 + 180, 1935, "ask + plan + revise", 23, "Poster", colors.HexColor("#D0E6E2"))
arrow(X2 + 335, 1920, X2 + 371, 1920, colors.HexColor("#86DFD0"), 4)
rect(X2 + 380, 1850, 305, 140, colors.HexColor("#24505A"), 14)
center(X2 + 532, 1884, "VALIDATED TOOLS", 27, "Poster-Bold", WHITE)
center(X2 + 532, 1935, "facts + holds + rules", 23, "Poster", colors.HexColor("#D0E6E2"))
arrow(X2 + 695, 1920, X2 + 731, 1920, colors.HexColor("#86DFD0"), 4)
rect(X2 + 740, 1850, 312, 140, colors.HexColor("#34515A"), 14)
center(X2 + 896, 1884, "DISPATCHER", 27, "Poster-Bold", WHITE)
center(X2 + 896, 1935, "approve + take over", 23, "Poster", colors.HexColor("#D0E6E2"))
rule(X2 + 35, 2020, X2 + CW2 - 35, 2020, colors.HexColor("#4E6D72"), 2)
paragraph(X2 + 35, 2045, CW2 - 70, "Event-driven runs, a persistent incident timeline, idempotent actions, and a 10-minute provisional capacity hold per driver.", 27, 36, WHITE, 2160)

# Column 3 -------------------------------------------------------------------
card(X3, 435, CW3, 620)
section(X3 + 34, 465, "06 / SUCCESS + EVALUATION", "Test against simple baselines", CW3 - 68)
paragraph(X3 + 34, 607, CW3 - 68, "Use held-out synthetic disruptions and repeated runs. Compare the agent with a nearest-driver rule and a capacity-aware greedy rule.", 29, 39, INK, 775)
rect(X3 + 34, 698, CW3 - 68, 67, MINT, 13)
txt(X3 + 55, 713, "GOAL", 23, "Poster-Bold", TEAL)
txt(X3 + 165, 709, "Every affected order accounted for", 27, "Poster-Bold", INK)
pill(X3 + 34, 790, 449, "NEAREST DRIVER", PALE, INK, 55, 23)
pill(X3 + 498, 790, 476, "CAPACITY-AWARE", PALE, INK, 55, 23)
eyebrow(X3 + 34, 870, "MEASURE", MUTED)
paragraph(X3 + 34, 910, CW3 - 68, "Recovery completion  /  missed commitments  /  time to approved plan  /  model and tool cost  /  hard-rule violations", 29, 41, INK, 1040)

card(X3, 1085, CW3, 535)
section(X3 + 34, 1115, "07 / AGENTOPS + RELIABILITY + SECURITY", "Designed for failure", CW3 - 68)
bullet(X3 + 34, 1253, CW3 - 68, "Uncertain routes", "Treat travel time as evidence, not a guarantee. Escalate unverified feasibility.", TEAL, 25)
bullet(X3 + 34, 1378, CW3 - 68, "Controlled side effects", "Untrusted messages, narrow tools, verified drivers, versioned approval, and atomic custody.", CORAL, 25)
bullet(X3 + 34, 1503, CW3 - 68, "Observable runs", "Trace decisions, retries, latency, cost, and manual takeover; test a failure matrix.", colors.HexColor("#A8782F"), 25)

card(X3, 1650, CW3, 535)
section(X3 + 34, 1680, "08 / PILOT EVIDENCE + ROADMAP", "Evidence comes next", CW3 - 68)
rect(X3 + 34, 1815, CW3 - 68, 85, BLUSH, 13)
txt(X3 + 58, 1830, "NO PILOT OR PERFORMANCE RESULTS YET", 26, "Poster-Bold", CORAL)
paragraph(X3 + 34, 1920, CW3 - 68, "1. Validate the workflow with dispatchers.<br/>2. Build synthetic incidents, agent tools, and the operations room.<br/>3. Run held-out baselines and failure tests.<br/>4. Measure local ETA error before making accuracy claims.", 27, 40, INK, 2165)

# Footer ---------------------------------------------------------------------
rule(88, 2220, W - 88, 2220, LINE, 3)
txt(90, 2245, "A0 LANDSCAPE  |  CONCEPT POSTER V1  |  APPLICATION-ORIENTED PROJECT", 22, "Poster-Bold", MUTED)
paragraph(
    90,
    2290,
    W - 180,
    "Sources: AUB 503N/798S Project Announcement (2026); Google Maps Platform Coverage (developers.google.com/maps/coverage); Google Routes traffic models (developers.google.com/maps/documentation/routes/traffic-model). Workload numbers are project assumptions; no pilot or measured results are claimed.",
    19,
    25,
    MUTED,
    max_bottom=H - 20,
)

c.showPage()
c.save()
print(OUTPUT)
