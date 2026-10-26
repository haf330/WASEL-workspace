"""Build the one-page WASEL idea summary requested for submission."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/pdf/wasel_project_summary.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
FD = Path('/System/Library/Fonts/Supplemental')
for name, file in [('SummaryBody', 'Times New Roman.ttf'),
                   ('SummaryBody-Bold', 'Times New Roman Bold.ttf'),
                   ('SummarySans', 'Arial.ttf'), ('SummarySans-Bold', 'Arial Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(FD / file)))
pdfmetrics.registerFontFamily('SummaryBody', normal='SummaryBody', bold='SummaryBody-Bold')
W, H = A4
M = 54
CW = W - 2*M
RED = colors.HexColor('#840132')
INK = colors.HexColor('#20242A')
GRAY = colors.HexColor('#62666B')
LINE = colors.HexColor('#D9D3D5')
C = canvas.Canvas(str(OUT), pagesize=A4, pageCompression=1)
C.setTitle('WASEL - One-Page Project Summary | EECE 503P / 798S')
C.setAuthor('Hassan Fawaz; Moustafa Jarjour')
C.setSubject('Agentic shipment operations idea and conditional validation plan')

def text(x, top, value, size=10, bold=False, color=INK):
    C.setFillColor(color)
    C.setFont('SummarySans-Bold' if bold else 'SummarySans', size)
    C.drawString(x, H-top-size, value)

def paragraph(top, value, size=12, leading=16):
    p = Paragraph(value, ParagraphStyle('body', fontName='SummaryBody',
                  fontSize=size, leading=leading, textColor=INK))
    _, height = p.wrap(CW, H)
    if top+height > H-66:
        raise ValueError(f'Page overflow: {top+height}: {value[:70]}')
    p.drawOn(C, M, H-top-height)
    return top+height

def section(top, title, value):
    text(M, top, title, 12, True, RED)
    return paragraph(top+22, value)+15

C.drawImage(str(ROOT/'assets/aub_logo.png'), M, H-94, width=171, height=57,
            mask='auto', preserveAspectRatio=True)
text(333, 45, 'EECE 503P / 798S', 11, True)
text(333, 64, 'Agentic Systems | Fall 2026', 10, color=GRAY)
text(333, 81, '3 October 2026', 9, color=GRAY)
text(M, 112, 'WASEL', 28, True)
text(M, 150, 'Warehouse And Shipment Execution Layer', 14)
text(M, 180, 'Hassan Fawaz | haf33@mail.aub.edu', 9.5)
text(M+250, 180, 'Moustafa Jarjour | mkj07@mail.aub.edu', 9.5)
C.setStrokeColor(LINE)
C.setLineWidth(.7)
C.line(M, H-207, W-M, H-207)

y = section(225, 'Problem and objective',
    'WASEL is an agentic operations system for a delivery company in Lebanon. '
    'Dispatchers must reconcile sender, driver, warehouse and recipient updates, '
    'identify blockers, coordinate next actions and verify completion. Fragmented '
    'or conflicting information can leave orders without a reliable status or '
    'follow-up. WASEL aims to keep every collection job and delivery order accounted '
    'for, with a supported status, an owner and a next action until verified completion '
    'or an owned unresolved exception.')

y = section(y, 'Proposed approach',
    'One operations agent will investigate uncertainty, choose relevant records '
    'and contacts, request clarification or evidence, and coordinate feasible '
    'actions through validated tools. The system covers sender collection, warehouse '
    'receipt, sorting, holding and release, then recipient delivery. One collection '
    'may contain several delivery orders, each tracked independently. Short-term '
    'memory will retain the current case objective and pending questions; long-term '
    'memory will preserve source-linked records, messages and evidence. A durable '
    'controller will resume work when replies arrive or follow-ups become due.')

y = section(y, 'Agentic value and control boundaries',
    'The agentic hypothesis is that choosing the next useful investigation from '
    'changing observations can improve coordination beyond a fixed procedure. '
    'Routine event handling, scheduling, identity checks, capacity and time-window '
    'calculations, permissions and state changes will remain deterministic. '
    'Permitted routine actions will execute only after policy and current-record '
    'validation. The dispatcher will handle consequential, outside-policy or '
    'unresolved exceptions. Delivery claims and applied plans will not establish '
    'completion without the required supporting evidence.')

y = section(y, 'Evaluation and possible field validation',
    'The initial prototype will use synthetic operational data and simulated '
    'communications. It will be compared with a competent fixed workflow using '
    'the same tools, information and authority. Evaluation will measure supported '
    'resolution, verified completion, false closure, policy compliance, staff '
    'follow-up burden, latency and cost, including delayed replies, conflicting '
    'evidence and restart recovery. <b>As discussed during the poster session, '
    'validation of the model may take place through the Talabatak app if the '
    'necessary approvals are granted.</b>')

C.setStrokeColor(LINE)
C.line(M, 45, W-M, 45)
text(M, H-34, 'WASEL | One-page project summary', 8, color=GRAY)
C.setFillColor(GRAY)
C.setFont('SummarySans', 8)
C.drawRightString(W-M, 24, '1 / 1')
C.save()
print(OUT)
