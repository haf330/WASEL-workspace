"""Build a separate WASEL A1 poster with sourced numerical problem hooks."""

from pathlib import Path
from math import atan2, cos, sin, pi

from reportlab.lib import colors
from reportlab.lib.pagesizes import A1, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output/pdf/wasel_a1_with_problem_hooks.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
FONT_DIR = Path("/System/Library/Fonts/Supplemental")
pdfmetrics.registerFont(TTFont("Wasel", str(FONT_DIR / "Arial.ttf")))
pdfmetrics.registerFont(TTFont("Wasel-Bold", str(FONT_DIR / "Arial Bold.ttf")))
pdfmetrics.registerFontFamily("Wasel", normal="Wasel", bold="Wasel-Bold")

W, H = landscape(A1)
PAPER = colors.HexColor("#F4F1EA")
INK = colors.HexColor("#232B32")
MUTED = colors.HexColor("#59616A")
ORANGE = colors.HexColor("#B94D25")
SAFETY = colors.HexColor("#E36A32")
LINE = colors.HexColor("#CFC8BD")
WHITE = colors.HexColor("#FCFAF6")
C = canvas.Canvas(str(OUTPUT), pagesize=(W, H), pageCompression=1)
C.setTitle("WASEL - A1 Poster with Problem Evidence")
C.setAuthor("Agentic Systems Project")
C.setSubject("One autonomous operations agent; proposed evaluation, no measured results")
C.setFillColor(PAPER)
C.rect(0, 0, W, H, fill=1, stroke=0)


def text(x, top, value, size=25, bold=False, color=INK, align="left"):
    name = "Wasel-Bold" if bold else "Wasel"
    width = pdfmetrics.stringWidth(value, name, size)
    left = x if align == "left" else x - width / (2 if align == "center" else 1)
    if left < 30 or left + width > W - 30 or top + size > H - 20:
        raise ValueError(f"Text outside page: {value}")
    C.setFillColor(color)
    C.setFont(name, size)
    if align == "center":
        C.drawCentredString(x, H - top - size, value)
    elif align == "right":
        C.drawRightString(x, H - top - size, value)
    else:
        C.drawString(x, H - top - size, value)


def para(x, top, width, value, size=25, max_height=None, color=INK, bold=False):
    style = ParagraphStyle(
        "p", fontName="Wasel-Bold" if bold else "Wasel", fontSize=size,
        leading=size * 1.26, textColor=color, spaceBefore=0, spaceAfter=0,
    )
    p = Paragraph(value, style)
    _, height = p.wrap(width, H)
    if max_height is not None and height > max_height + 0.1:
        raise ValueError(f"Text overflow: {height:.1f} > {max_height}: {value[:70]}")
    if top + height > H - 30:
        raise ValueError(f"Text leaves page: {value[:70]}")
    p.drawOn(C, x, H - top - height)
    return height


def rect(x, top, width, height, fill=None, stroke=None, thickness=1):
    C.setFillColor(fill or PAPER)
    C.setStrokeColor(stroke or fill or INK)
    C.setLineWidth(thickness)
    C.rect(x, H - top - height, width, height, fill=bool(fill), stroke=bool(stroke))


def line(x1, top1, x2, top2, color=LINE, thickness=1.5):
    C.setStrokeColor(color)
    C.setLineWidth(thickness)
    C.line(x1, H - top1, x2, H - top2)


def arrow(x1, top1, x2, top2, color=INK, thickness=2):
    line(x1, top1, x2, top2, color, thickness)
    angle = atan2(top2 - top1, x2 - x1)
    head = 10
    p = C.beginPath()
    p.moveTo(x2, H - top2)
    p.lineTo(x2 - head * cos(angle - pi / 6), H - (top2 - head * sin(angle - pi / 6)))
    p.lineTo(x2 - head * cos(angle + pi / 6), H - (top2 - head * sin(angle + pi / 6)))
    p.close()
    C.setFillColor(color)
    C.drawPath(p, fill=1, stroke=0)


def section(x, top, number, title):
    rect(x, top + 3, 7, 21, SAFETY)
    text(x + 23, top, f"{number} / {title.upper()}", 19, True, ORANGE)


def poly(points, color=INK, thickness=3):
    C.setStrokeColor(color)
    C.setLineWidth(thickness)
    p = C.beginPath()
    p.moveTo(points[0][0], H - points[0][1])
    for x, y in points[1:]:
        p.lineTo(x, H - y)
    C.drawPath(p, stroke=1, fill=0)


def circle(x, top, radius, fill=None, stroke=INK, thickness=3):
    C.setFillColor(fill or PAPER)
    C.setStrokeColor(stroke)
    C.setLineWidth(thickness)
    C.circle(x, H - top, radius, fill=bool(fill), stroke=1)




M = 88
usable = W - 2 * M
left_w = 1030
right_x = 1307
right_w = W - M - right_x

# Header: restrained shipping-label typography, with a freight stripe accent.
text(M, 45, "WASEL", 105, True)
text(M + 3, 165, "Warehouse And Shipment Execution Layer", 25, False, MUTED)
para(748, 63, W - M - 790,
     "One agent. Every order accounted for.", 48, max_height=128, bold=True)
text(750, 159, "AUTONOMOUS DELIVERY OPERATIONS IN LEBANON", 21, True, MUTED)
for i in range(3):
    rect(W - M - 58 + i * 18, 70, 9, 100, SAFETY if i == 2 else INK)
line(M, 248, W - M, 248, INK, 2.5)

# 01: retain the problem statement and add three scoped external evidence hooks.
section(M, 299, "01", "The problem")
para(M, 337, 690, "Delivery coordination<br/>depends on manual follow-up.",
     32, max_height=82, bold=True)
para(M, 425, 690,
     "Order status, availability and proof are scattered across messages and records. "
     "Staff must reconcile conflicting updates, decide what happens next and keep following up "
     "until the goods are accounted for.",
     21, max_height=106, color=MUTED)

hooks = [
    ("69%", "Freight leaders cite fragmented data<br/>as a major challenge. [1]",
     "Deep Current, 2026 | 600 respondents across four regions"),
    ("3-5 h", "Daily delivery-proof verification<br/>by Acer and carrier teams. [2]",
     "ClickPost's Acer case | reported team workload"),
    ("51%", "U.S. executives report automation<br/>unprepared for unexpected changes. [3]",
     "Lucas / Wakefield, 2026 | 114 U.S. supply-chain executives"),
]
for i, (figure, claim, scope) in enumerate(hooks):
    top = 514 + i * 73
    text(M, top, figure, 39, True, ORANGE)
    para(M + 190, top, 500, claim, 18.5, max_height=47, bold=True)
    para(M + 190, top + 49, 500, scope, 13.5, max_height=18, color=MUTED)
para(M, 737, 690, "<b>Users:</b> dispatchers, warehouse staff and drivers.",
     17, max_height=22)

# 02: application code, one reasoning agent, both memories and the tool loop.
workflow_x = 835
workflow_w = W - M - workflow_x
section(workflow_x, 299, "02", "Technical workflow")


def tech_node(x, top, width, title, body, dark=False, height=116):
    rect(x, top, width, height, INK if dark else None, None if dark else LINE, 1.5)
    para(x + 17, top + 12, width - 34, title,
         27 if height > 90 else 23, max_height=37, bold=True,
         color=WHITE if dark else INK)
    para(x + 17, top + (50 if height > 90 else 45), width - 34, body,
         21 if height > 90 else 20, max_height=58 if height > 90 else 30,
         color=WHITE if dark else MUTED)


event_x, controller_x, agent_x, tools_x = workflow_x, 1115, 1440, 1850
tech_node(event_x, 389, 220, "Events", "Messages / proof<br/>due checks")
tech_node(controller_x, 389, 265, "Controller", "Persist case<br/>schedule wakeups")
tech_node(agent_x, 389, 350, "Operations agent", "Chooses the next action", dark=True)
tech_node(tools_x, 389, W - M - tools_x, "Validated tools",
          "Read / ask / execute<br/>check policy, versions + proof")
for x1, x2 in [(1055, controller_x), (1380, agent_x), (1790, tools_x)]:
    arrow(x1 + 9, 447, x2 - 9, 447, ORANGE)

tech_node(controller_x, 566, 265, "Long-term memory", "Records + source history", height=82)
tech_node(agent_x, 566, 350, "Short-term memory", "Current working context", height=82)
tech_node(tools_x, 566, W - M - tools_x, "Result + next step",
          "Save findings / wait / escalate", height=82)
# The controller owns records; current context is refreshed for the same agent.
for centre in [controller_x + 132.5, agent_x + 175]:
    arrow(centre - 8, 507, centre - 8, 563, LINE, 1.7)
    arrow(centre + 8, 563, centre + 8, 507, LINE, 1.7)
arrow(1388, 607, agent_x - 9, 607, ORANGE, 1.7)
arrow(tools_x + (W - M - tools_x) / 2, 507,
      tools_x + (W - M - tools_x) / 2, 563, ORANGE, 1.7)
# Persist tool results and continuation before later eligible wakeup.
return_x = tools_x + (W - M - tools_x) / 2
line(return_x, 650, return_x, 675, LINE, 1.5)
line(return_x, 675, controller_x + 132.5, 675, LINE, 1.5)
arrow(controller_x + 132.5, 675, controller_x + 132.5, 651, LINE, 1.5)
para(workflow_x, 711, workflow_w,
     "Waits end the run; replies or deadlines resume eligible work. "
     "Changes execute within policy; unresolved cases escalate to a human.",
     21, max_height=53, color=MUTED)
line(M, 763, W - M, 763, INK, 1.5)

# 03: the anchor situation. The five marks represent delivery orders, not boxes.
section(M, 802, "03", "An illustrative situation")
para(M, 849, left_w, "5 orders. Only 3 ready.", 49, max_height=66, bold=True)
text(M, 930, "Two are delayed. One customer closes soon.", 27, True, ORANGE)
for i in range(5):
    x = M + i * 132
    ready = i < 3
    rect(x, 994, 108, 92, INK if ready else None, None if ready else ORANGE, 2.5)
    text(x + 54, 1008, f"{i + 1:02d}", 31, True, WHITE if ready else ORANGE, align="center")
    text(x + 54, 1052, "READY" if ready else "DELAYED", 16, True, WHITE if ready else ORANGE, align="center")
steps = [
    ("Investigate", "Find why the two orders are delayed. Check collection, warehouse readiness and receiving windows."),
    ("Choose", "Wait, send the ready orders, or use another driver. Execute a feasible plan within operating rules."),
    ("Continue", "Verify handovers and delivery. Keep a next action for both orders left behind; escalate if needed."),
]
for i, (title, body) in enumerate(steps):
    top = 1132 + i * 125
    text(M, top, title, 26, True)
    para(M + 188, top, left_w - 188, body, 25, max_height=95, color=MUTED)
para(M, 1515, left_w,
     "One collection can contain many orders. Holding follows each planned dispatch day.<br/>"
     "Initial scope: one warehouse, 10-20 synthetic orders.",
     22, max_height=73, color=MUTED)
line(1222, 823, 1222, 1558, LINE, 1)

# 04: concrete surprises and an understandable question-based scorecard.
section(right_x, 802, "04", "Evaluation strategy")
para(right_x, 849, right_w, "Give it a difficult shift.", 40, max_height=65, bold=True)
para(right_x, 924, right_w,
     "Use cases with known facts. Add surprises, repeat runs and check the resulting records.",
     25, max_height=65, color=MUTED)
challenge_w = (right_w - 20) / 2
challenges = ["Changed receiving time", "Conflicting delivery proof", "Duplicate message", "Restart overnight"]
for i, challenge in enumerate(challenges):
    x = right_x + (i % 2) * (challenge_w + 20)
    top = 1000 + (i // 2) * 52
    rect(x, top, challenge_w, 44, None, LINE, 1)
    rect(x, top, 5, 44, SAFETY)
    text(x + 19, top + 9, challenge, 22, True)
text(right_x, 1110, "THE QUESTION", 17, True, ORANGE)
text(right_x + 361, 1110, "WHAT WE MEASURE", 17, True, ORANGE)
checks = [
    ("Did it solve the case?", "Correct resolution; autonomy on solvable cases."),
    ("Did it keep every order?", "False completion; lost or duplicate orders."),
    ("Did it cope with surprises?", "Rule violations; stale facts; restart failures."),
    ("Did it escalate wisely?", "Needed vs unnecessary escalation; useful notes."),
    ("Did it reduce staff work?", "Repeated contacts and human decisions."),
    ("How long? How costly?", "Time to useful action; total cost per case."),
]
for i, (question, measure) in enumerate(checks):
    top = 1150 + i * 56
    if i:
        line(right_x, top - 12, W - M, top - 12, LINE, .8)
    para(right_x, top, 341, question, 23, max_height=31, bold=True)
    para(right_x + 361, top, right_w - 361, measure, 22, max_height=52, color=MUTED)
para(right_x, 1490, right_w,
     "Same tools + cases for workflow comparison; dispatcher review.",
     21, max_height=30, color=MUTED)
para(right_x, 1540, right_w,
     "<b>Business impact:</b> on-time delivery / overdue orders / staff workload",
     22, max_height=58)

# Keep only the course and proposal label in the footer.
line(M, 1607, W - M, 1607, INK, 1.5)
text(M, 1629, "503N / 798S  |  DESIGN PROPOSAL", 18, True)
# Source labels are clickable in the PDF; keep provenance and interpretation visible.
source_urls = [
    "https://deepcurrent.no/83-of-freight-leaders-say-they-operate-in-reactive-mode-as-decision-load-rises-despite-digital-expansion-study-finds/",
    "https://www.clickpost.ai/customers/acer",
    "https://www.lucasware.com/warehouses-lack-agility-and-pay-the-price-lucas-systems-new-market-study-explores-cost-of-inaction/",
]
para(590, 1622, W - M - 590,
     f'External evidence: <link href="{source_urls[0]}">[1] Deep Current (2026)</link> | '
     f'<link href="{source_urls[1]}">[2] ClickPost / Acer case</link> | '
     f'<link href="{source_urls[2]}">[3] Lucas Systems / Wakefield (2026)</link>.<br/>'
     'External reports, not Lebanon estimates or measured WASEL results.',
     12, max_height=31, color=MUTED)
C.showPage()
C.save()
print(OUTPUT)
