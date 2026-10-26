"""Build an A0 concept poster for the Organizational Agent Network."""

from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A0
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "organizational_agent_network_a0_mock.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

FONT_DIR = Path("/System/Library/Fonts/Supplemental")
pdfmetrics.registerFont(TTFont("ArialPoster", str(FONT_DIR / "Arial.ttf")))
pdfmetrics.registerFont(TTFont("ArialPoster-Bold", str(FONT_DIR / "Arial Bold.ttf")))
pdfmetrics.registerFont(TTFont("ArialPoster-Narrow", str(FONT_DIR / "Arial Narrow.ttf")))

W, H = A0
BG = colors.HexColor("#F5F5F0")
INK = colors.HexColor("#17313E")
NAVY = colors.HexColor("#102B38")
TEAL = colors.HexColor("#087E83")
LIGHT_TEAL = colors.HexColor("#DCF0EC")
ORANGE = colors.HexColor("#E28B4B")
LIGHT_ORANGE = colors.HexColor("#F9E8D8")
PALE = colors.HexColor("#E9EDEA")
MUTED = colors.HexColor("#516570")
WHITE = colors.white
LINE = colors.HexColor("#BCCAC8")

c = canvas.Canvas(str(OUTPUT), pagesize=A0, pageCompression=1)
c.setTitle("Organizational Agent Network - A0 Concept Poster Mock")
c.setAuthor("Agentic Systems Project")
c.setSubject("Concept poster mock; proposed architecture and evaluation, no measured results")


def y(top: float) -> float:
    return H - top


def box(x: float, top: float, width: float, height: float, fill, radius=20, stroke=None, sw=2):
    c.setLineWidth(sw)
    c.setFillColor(fill)
    c.setStrokeColor(stroke or fill)
    c.roundRect(x, H - top - height, width, height, radius, fill=1, stroke=int(stroke is not None))


def line(x1, top1, x2, top2, color=LINE, sw=3):
    c.setStrokeColor(color)
    c.setLineWidth(sw)
    c.line(x1, y(top1), x2, y(top2))


def arrow(x1, top1, x2, top2, color=TEAL, sw=5, head=15):
    import math

    line(x1, top1, x2, top2, color, sw)
    angle = math.atan2(top2 - top1, x2 - x1)
    for delta in (-0.48, 0.48):
        back_angle = angle + math.pi + delta
        px = x2 + head * math.cos(back_angle)
        ptop = top2 + head * math.sin(back_angle)
        line(x2, top2, px, ptop, color, sw)


def text(x, top, value, size=30, font="ArialPoster", color=INK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawString(x, H - top - size, value)


def centered(cx, top, value, size=30, font="ArialPoster", color=INK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawCentredString(cx, H - top - size, value)


def para(x, top, width, value, size=29, leading=None, color=INK, bold=False):
    style = ParagraphStyle(
        name="poster",
        fontName="ArialPoster-Bold" if bold else "ArialPoster",
        fontSize=size,
        leading=leading or size * 1.27,
        textColor=color,
        alignment=TA_LEFT,
        spaceAfter=0,
    )
    p = Paragraph(value, style)
    _, ph = p.wrap(width, 2000)
    p.drawOn(c, x, H - top - ph)
    return ph


def eyebrow(x, top, value, color=TEAL):
    text(x, top, value.upper(), 23, "ArialPoster-Bold", color)


def section(x, top, number, title):
    eyebrow(x, top, number)
    text(x, top + 36, title, 48, "ArialPoster-Bold", INK)
    line(x, top + 111, x + 700, top + 111, LINE, 2)


def pill(x, top, width, label, fill=PALE, color=INK):
    box(x, top, width, 54, fill, 27)
    centered(x + width / 2, top + 10, label, 23, "ArialPoster-Bold", color)


def card_title(x, top, title, body, width, fill=WHITE, height=170, title_color=INK):
    box(x, top, width, height, fill, 18)
    text(x + 28, top + 22, title, 30, "ArialPoster-Bold", title_color)
    para(x + 28, top + 74, width - 56, body, 25, 32, INK)


# Background and banner
c.setFillColor(BG)
c.rect(0, 0, W, H, fill=1, stroke=0)
c.setFillColor(NAVY)
c.rect(0, H - 488, W, 488, fill=1, stroke=0)

eyebrow(94, 74, "COURSE PROJECT CONCEPT  /  503N - 798S  /  FALL 2026", colors.HexColor("#7CE0D0"))
text(92, 142, "ORGANIZATIONAL", 96, "ArialPoster-Bold", WHITE)
text(92, 252, "AGENT NETWORK", 96, "ArialPoster-Bold", WHITE)
para(
    95,
    389,
    1550,
    "A governed network that answers routine requests directly, coordinates through agents when needed, and brings people only the decisions that require them.",
    31,
    42,
    WHITE,
)

# Banner motif: separate agents connected through a gate.
for cx, cy, r in [(1790, 183, 44), (2010, 143, 44), (2210, 232, 44), (1870, 365, 44), (2140, 374, 44)]:
    c.setFillColor(colors.HexColor("#1C4853"))
    c.circle(cx, y(cy), r, fill=1, stroke=0)
    c.setStrokeColor(colors.HexColor("#82DFD0"))
    c.setLineWidth(4)
    c.circle(cx, y(cy), r, fill=0, stroke=1)
for a, b in [((1790, 183), (2010, 143)), ((2010, 143), (2210, 232)), ((1790, 183), (1870, 365)), ((1870, 365), (2140, 374)), ((2210, 232), (2140, 374))]:
    line(*a, *b, colors.HexColor("#82DFD0"), 3)

M = 92
CW = 700
X1, X2, X3 = 92, 842, 1592

# Column 1: problem, opportunity, workflows
section(X1, 552, "01 / THE PROBLEM", "Work is fragmented")
para(
    X1,
    698,
    CW,
    "Questions, status updates, and decisions are scattered across people, messages, and systems. Finding an answer often means finding the right person first.",
    31,
    41,
)

box(X1, 956, 335, 260, WHITE, 19)
text(X1 + 26, 982, "62%", 82, "ArialPoster-Bold", TEAL)
para(X1 + 27, 1091, 280, "report too much time spent searching for information", 24, 31, MUTED)
box(X1 + 365, 956, 335, 260, WHITE, 19)
text(X1 + 392, 982, "68%", 82, "ArialPoster-Bold", TEAL)
para(X1 + 392, 1091, 280, "say they lack uninterrupted focus time", 24, 31, MUTED)
para(X1, 1235, CW, "Source: Microsoft Work Trend Index (2023), global worker survey.", 22, 28, MUTED)

eyebrow(X1, 1370, "THE OPPORTUNITY")
text(X1, 1410, "Let the right layer respond", 43, "ArialPoster-Bold")
para(
    X1,
    1495,
    CW,
    "Use trusted records for known facts. Let agents handle uncertain routing and cross-team coordination. Interrupt a person when knowledge, consent, or authority is missing.",
    29,
    39,
)

card_title(X1, 1730, "ASK", "Get a sourced answer without chasing a colleague.", CW, WHITE, 174)
card_title(X1, 1925, "COORDINATE", "Agents exchange bounded requests across teams.", CW, WHITE, 174)
card_title(X1, 2120, "INFORM", "Relevant changes reach affected people selectively.", CW, WHITE, 174)

box(X1, 2357, CW, 700, LIGHT_ORANGE, 22)
eyebrow(X1 + 35, 2396, "EXAMPLE REQUEST", ORANGE)
para(X1 + 35, 2440, CW - 70, '"Has the deliverable been approved?"', 43, 53, INK, True)
line(X1 + 35, 2580, X1 + CW - 35, 2580, colors.HexColor("#DFC0A7"), 2)
para(X1 + 35, 2615, CW - 70, "If the current decision record answers it and the requester may view it, respond immediately with a citation.", 28, 38)
para(X1 + 35, 2795, CW - 70, "If the record is missing or stale, activate the personal agent to investigate. Ask a human only for a fact or decision no agent can supply.", 28, 38)

# Column 2: operation and data stewardship
section(X2, 552, "02 / THE OPERATION", "Shortest safe route")
para(X2, 698, CW, "An agent call is a cost. Every request takes the least expensive path that still meets accuracy, freshness, and permission checks.", 29, 39)

box(X2, 865, CW, 1470, WHITE, 25)
centered(X2 + CW / 2, 905, "PERSON ASKS", 33, "ArialPoster-Bold", INK)
pill(X2 + 180, 980, 340, "Request + identity", PALE)
arrow(X2 + 350, 1035, X2 + 350, 1085, TEAL)
box(X2 + 97, 1095, 506, 132, PALE, 18)
centered(X2 + 350, 1120, "Permission + current record", 30, "ArialPoster-Bold")
centered(X2 + 350, 1164, "verified before reasoning", 24, "ArialPoster", MUTED)

line(X2 + 350, 1227, X2 + 350, 1286, TEAL, 4)
line(X2 + 167, 1286, X2 + 533, 1286, TEAL, 4)
arrow(X2 + 167, 1286, X2 + 167, 1331, TEAL)
arrow(X2 + 533, 1286, X2 + 533, 1331, ORANGE)

pill(X2 + 39, 1347, 257, "CURRENT FACT", LIGHT_TEAL, TEAL)
pill(X2 + 404, 1347, 257, "UNRESOLVED", LIGHT_ORANGE, colors.HexColor("#955524"))

box(X2 + 37, 1440, 263, 334, LIGHT_TEAL, 18)
centered(X2 + 169, 1470, "DIRECT ANSWER", 29, "ArialPoster-Bold", TEAL)
para(X2 + 67, 1534, 203, "Exact fact, approved source, current version, authorized reader.", 26, 35)
centered(X2 + 169, 1733, "0 agent calls", 28, "ArialPoster-Bold", TEAL)

box(X2 + 398, 1440, 263, 170, LIGHT_ORANGE, 18)
centered(X2 + 530, 1471, "PERSONAL AGENT", 26, "ArialPoster-Bold", INK)
para(X2 + 423, 1523, 214, "Interpret and answer locally if possible.", 24, 31)
line(X2 + 350, 1578, X2 + 350, 2170, ORANGE, 3)
arrow(X2 + 398, 1578, X2 + 350, 1578, ORANGE, 3, 10)
arrow(X2 + 530, 1610, X2 + 530, 1663, ORANGE)
box(X2 + 398, 1680, 263, 170, LIGHT_ORANGE, 18)
centered(X2 + 530, 1710, "PEER AGENT", 26, "ArialPoster-Bold", INK)
para(X2 + 423, 1753, 214, "Ask when another principal is needed.", 23, 30)
arrow(X2 + 398, 1815, X2 + 350, 1815, ORANGE, 3, 10)
arrow(X2 + 530, 1850, X2 + 530, 1903, ORANGE)
box(X2 + 398, 1920, 263, 170, LIGHT_ORANGE, 18)
centered(X2 + 530, 1950, "PERSON", 26, "ArialPoster-Bold", INK)
para(X2 + 423, 1994, 214, "Confirm or decide when needed.", 23, 30)

line(X2 + 170, 1774, X2 + 170, 2170, TEAL, 4)
line(X2 + 530, 2090, X2 + 530, 2170, ORANGE, 4)
line(X2 + 170, 2170, X2 + 530, 2170, LINE, 3)
arrow(X2 + 350, 2170, X2 + 350, 2230, TEAL)
pill(X2 + 160, 2250, 380, "Sourced outcome + trace", PALE)

eyebrow(X2, 2425, "THE DEPENDENCY")
text(X2, 2465, "Records must stay useful", 43, "ArialPoster-Bold")
para(X2, 2560, CW, "Existing systems supply changes where possible. A record steward confirms facts that live only in people's heads. Each record has a version and last-confirmed time.", 28, 38)
para(X2, 2780, CW, "Unconfirmed or expired facts lose the direct path. A silent, unreported change remains a known risk, so every answer shows its source and freshness.", 28, 38)

# Column 3: roles, tests, safety
section(X3, 552, "03 / AGENT ROLES", "Separate authority")
card_title(X3, 717, "PERSONAL", "Represents one person within revocable delegation.", CW, WHITE, 176)
card_title(X3, 910, "CONTEXT", "Represents a project, team, department, or process.", CW, WHITE, 176)
card_title(X3, 1103, "KNOWLEDGE", "Finds approved sources and flags missing or stale facts.", CW, WHITE, 176)
card_title(X3, 1296, "GOVERNANCE", "Checks every read, disclosure, proposal, and write.", CW, LIGHT_TEAL, 176, TEAL)

eyebrow(X3, 1545, "04 / EVALUATION")
text(X3, 1586, "Does the network help?", 43, "ArialPoster-Bold")
para(X3, 1674, CW, "Compare on the same facts, permissions, and requests:", 29, 39)
for top, number, label in [
    (1785, "1", "Search + fixed routing"),
    (1905, "2", "Central assistant"),
    (2025, "3", "Permissioned agent network"),
]:
    box(X3, top, CW, 100, WHITE, 16)
    box(X3 + 20, top + 20, 60, 60, NAVY, 30)
    centered(X3 + 50, top + 24, number, 30, "ArialPoster-Bold", WHITE)
    text(X3 + 105, top + 31, label, 29, "ArialPoster-Bold")

para(
    X3,
    2165,
    CW,
    "Measure correct authorized answers, human interruptions, agent calls, escalation quality, record upkeep, latency, and cost.",
    27,
    37,
)

box(X3, 2380, CW, 454, NAVY, 22)
eyebrow(X3 + 30, 2412, "SAFETY + LIMITS", colors.HexColor("#7CE0D0"))
para(
    X3 + 30,
    2465,
    CW - 60,
    "Agents cannot grant themselves access. Private facts stay behind permission checks; consequential commitments need human approval. Stale, disputed, or unknown answers remain visible.",
    29,
    40,
    WHITE,
)

box(X3, 2875, CW, 182, LIGHT_ORANGE, 18)
eyebrow(X3 + 26, 2905, "POSTER STAGE", ORANGE)
para(X3 + 26, 2950, CW - 52, "Concept + evaluation plan. No measured agent performance yet.", 27, 36)

# Footer
line(92, 3157, W - 92, 3157, LINE, 2)
text(92, 3191, "WORKING TITLE  /  INDUSTRY-NEUTRAL DESIGN GOAL", 23, "ArialPoster-Bold", MUTED)
text(92, 3245, "Source: Microsoft Work Trend Index 2023. Survey statistics motivate the problem, not the system's effectiveness.", 20, "ArialPoster", MUTED)
c.linkURL("https://www.microsoft.com/en-us/worklab/work-trend-index/will-ai-fix-work", (92, H - 3276, 1720, H - 3238), relative=0)
text(W - 555, 3191, "A0 MOCK  /  841 x 1189 mm", 23, "ArialPoster-Bold", MUTED)

c.showPage()
c.save()
print(OUTPUT)
