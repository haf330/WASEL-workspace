"""Build the high-level WASEL course proposal; no measured results are asserted."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/pdf/wasel_project_proposal.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
FD = Path('/System/Library/Fonts/Supplemental')
for name, file in [('Body', 'Times New Roman.ttf'), ('Body-Bold', 'Times New Roman Bold.ttf'),
                   ('Sans', 'Arial.ttf'), ('Sans-Bold', 'Arial Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(FD / file)))
pdfmetrics.registerFontFamily('Body', normal='Body', bold='Body-Bold')
pdfmetrics.registerFontFamily('Sans', normal='Sans', bold='Sans-Bold')
W, H = A4
M = 57
CW = W - 2*M
RED = colors.HexColor('#840132')
INK = colors.HexColor('#20242A')
GRAY = colors.HexColor('#62666B')
PALE = colors.HexColor('#F6F2F3')
LINE = colors.HexColor('#D9D3D5')
C = canvas.Canvas(str(OUT), pagesize=A4, pageCompression=1)
C.setTitle('WASEL - Project Idea Proposal | EECE 503P / 798S')
C.setAuthor('Hassan Fawaz; Moustafa Jarjour')
C.setSubject('Application-oriented agentic shipment operations proposal, Fall 2026')

def txt(x, top, text, size=11, font='Sans', color=INK):
    C.setFillColor(color)
    C.setFont(font, size)
    C.drawString(x, H-top-size, text)

def para(top, text, size=12, leading=16.3, x=M, width=CW, font='Body', color=INK):
    p = Paragraph(text, ParagraphStyle('p', fontName=font, fontSize=size,
        leading=leading, textColor=color))
    _, h = p.wrap(width, H)
    if top+h > H-65:
        raise ValueError(f'Page overflow at {top+h}: {text[:70]}')
    p.drawOn(C, x, H-top-h)
    return top+h

def section(top, n, title):
    txt(M, top, n, 10, 'Sans-Bold', RED)
    txt(M+26, top-2, title, 16, 'Sans-Bold')
    return top+28

def footer(n):
    C.setStrokeColor(LINE)
    C.setLineWidth(.6)
    C.line(M, 48, W-M, 48)
    txt(M, H-37, 'WASEL  |  EECE 503P / 798S  |  Fall 2026', 8, color=GRAY)
    C.setFont('Sans', 8)
    C.drawRightString(W-M, 25, f'{n} / 5')

def header(n, title):
    txt(M, 36, 'WASEL', 11, 'Sans-Bold', RED)
    txt(M+64, 36, 'PROJECT IDEA PROPOSAL', 8, color=GRAY)
    C.setStrokeColor(LINE)
    C.line(M, H-57, W-M, H-57)
    txt(M, 75, title, 23, 'Sans-Bold')
    footer(n)

# Page 1: academic cover adapted to a concise proposal.
C.drawImage(str(ROOT/'assets/aub_logo.png'), M, H-133, width=255, height=85,
            mask='auto', preserveAspectRatio=True)
txt(M, 164, 'AGENTIC SYSTEMS  /  PROJECT IDEA PROPOSAL', 10, 'Sans-Bold', RED)
txt(M, 208, 'WASEL', 45, 'Sans-Bold')
txt(M, 267, 'Warehouse And Shipment Execution Layer', 17, 'Sans')
para(302, 'An agentic operations desk for a delivery company in Lebanon',
     16, 21, font='Body', color=GRAY)
C.setStrokeColor(RED)
C.setLineWidth(2)
C.line(M, H-365, M+65, H-365)
txt(M, 390, 'EECE 503P / 798S  |  Agentic Systems  |  Fall 2026', 11, 'Sans-Bold')
txt(M, 415, 'Instructor: Dr. Ammar Mohanna', 11)
txt(M, 444, 'Hassan Fawaz', 12, 'Sans-Bold')
txt(M, 464, 'haf33@mail.aub.edu', 11)
C.linkURL('mailto:haf33@mail.aub.edu', (M,H-478,M+180,H-464), relative=0)
txt(M+245, 444, 'Moustafa Jarjour', 12, 'Sans-Bold')
txt(M+245, 464, 'mkj07@mail.aub.edu', 11)
C.linkURL('mailto:mkj07@mail.aub.edu', (M+245,H-478,M+430,H-464), relative=0)
txt(M, 503, '3 October 2026  |  Path A: Application-Oriented Agentic System', 10, color=GRAY)
txt(M, 551, 'PROJECT OVERVIEW', 10, 'Sans-Bold', RED)
para(577, 'WASEL will help a transport office keep collection jobs and delivery orders moving '
     'from sender pickup through its warehouse to the final recipient. One operations agent '
     'will investigate incomplete or conflicting reports, coordinate feasible next actions, '
     'and request the evidence needed to verify progress. Persistent records will retain '
     'pending work across replies, restarts and days. Validated tools will enforce operational '
     'rules, while the dispatcher will handle unresolved or consequential exceptions. '
     'The project will test whether adaptive investigation improves supported outcomes or '
     'reduces staff follow-up compared with a competent fixed workflow.')
footer(1)
C.showPage()

# Page 2: user, problem, lifecycle and concrete agentic justification.
header(2, 'The problem and proposed workflow')
y = section(121, '01', 'Target user and operational problem')
y = para(y, 'The target user is a dispatcher or operations clerk at a delivery company '
    'in Lebanon. The workflow WASEL targets relies on a shipment register, participant '
    'messages, calls and warehouse records. Staff must connect sender updates, driver reports '
    'and recipient availability, identify blockers, arrange follow-ups and check proof of '
    'delivery. When information is fragmented, a reported status can be mistaken for a '
    'verified event, and unresolved orders can lose their next action or owner.')
y = para(y+9, 'WASEL addresses this continuing coordination work. Its objective is to keep '
    'every collection job and delivery order accounted for, with a supported status and an '
    'executable next action until verified completion or an owned unresolved exception. '
    'The intended workflow and local demand will be refined through operator feedback where feasible.')
y = section(y+22, '02', 'Shipment lifecycle')
# Simple vector figure with a separate caption and explanatory text.
labels = [('Sender', 'Goods ready'), ('Collection', 'Pickup driver'), ('Warehouse', 'Receive / sort'),
          ('Delivery', 'Assigned driver'), ('Recipient', 'Verify receipt')]
bw = (CW-4*13)/5
for i, (label, sub) in enumerate(labels):
    xx = M+i*(bw+13)
    C.setFillColor(PALE)
    C.roundRect(xx,H-y-58,bw,58,4,fill=1,stroke=0)
    txt(xx+7,y+11,label,10,'Sans-Bold',RED)
    txt(xx+7,y+31,sub,7.8,color=GRAY)
    if i<4:
        C.setStrokeColor(RED)
        ax=xx+bw+2; ay=H-y-29
        C.line(ax,ay,ax+9,ay)
        C.line(ax+9,ay,ax+6,ay+3)
        C.line(ax+9,ay,ax+6,ay-3)
y = para(y+68, 'Figure 1. Physical flow through the company warehouse.', 9, 12, font='Sans', color=GRAY)
y = para(y+10, 'One collection job may bring a batch of goods for several recipients. '
    'Warehouse sorting links that batch to separate delivery orders; one order may contain '
    'multiple boxes. Orders may leave with different drivers on different days. Scheduled '
    'warehouse holding is normal. Warehouse arrival, route assignment and rescheduling '
    'remain distinct from verified recipient delivery.')
y = section(y+22, '03', 'Why an agent is useful: a representative case')
y = para(y, 'A delivery driver has five assigned orders, but only three are ready at the '
    'warehouse and one recipient closes soon. The other two orders may still be with '
    'senders, on collection routes or awaiting preparation. WASEL chooses which records '
    'to inspect and which participants to contact, then revises its investigation as replies arrive.')
y = para(y+9, 'If the operating policy permits it, the agent can arrange a partial departure '
    'or a feasible reassignment through validated tools. Each delayed order retains an '
    'owner and follow-up. If constraints cannot be satisfied, the dispatcher receives the '
    'evidence and the specific decision needed. The value to test is useful adaptation to '
    'changing information; routine tracking, reminders and validity checks remain code-driven.')
C.showPage()

# Page 3: high-level architecture and limits.
header(3, 'How WASEL will work')
y = section(121, '04', 'One operations agent with durable coordination')
y = para(y, 'A durable controller receives messages, warehouse updates and scheduled '
    'events, identifies the related case, loads current records and wakes the operations '
    'agent. The agent selects useful questions, information retrieval, evidence requests '
    'and feasible actions. When it needs a reply, the controller records the wait and '
    'deadline; a later event resumes the case with refreshed facts.')
y = para(y+9, 'Investigation, coordination and evidence checking share the same operational '
    'records, so the initial design uses one agent role. Concurrent cases can use separate '
    'invocations of that same role. The operations screen will show orders, blockers, '
    'sources, pending actions and escalations, giving staff a direct view of the work.')
y = section(y+22, '05', 'Memory and continuity')
y = para(y, '<b>Short-term memory</b> is a bounded working record of the current objective, '
    'findings, uncertainties, unanswered questions and next action. A saved checkpoint '
    'preserves continuity while the agent waits or the application restarts.')
y = para(y+9, '<b>Long-term memory</b> stores operational records, original messages, evidence '
    'and case histories. WASEL retrieves relevant items selectively, using order identifiers '
    'and search. Sources and timestamps distinguish current facts from old claims. '
    'A remembered summary can guide investigation, but cannot prove delivery or authorize a change.')
y = section(y+22, '06', 'Clear boundaries for decisions and actions')
rows = [
    ('Agentic', 'Select investigations and contacts; interpret ambiguous reports; compare '
     'arrangements; request evidence; choose when to wait or escalate.'),
    ('Deterministic', 'Validate identities, quantities, readiness, capacity, time windows and '
     'permissions; prevent duplicate effects; preserve deadlines; recheck current records '
     'before applying a plan.'),
    ('Human-controlled', 'Define operating policy and evidence requirements; approve '
     'consequential or outside-policy actions; resolve disputed or unresolvable exceptions '
     'and explicitly return cases to autonomous handling.')]
for label, desc in rows:
    p = Paragraph(desc, ParagraphStyle('row',fontName='Body',fontSize=11.5,leading=15))
    _, hh = p.wrap(CW-121,H)
    rh=hh+18
    C.setFillColor(PALE)
    C.rect(M,H-y-rh,CW,rh,fill=1,stroke=0)
    txt(M+10,y+9,label,10,'Sans-Bold',RED)
    p.drawOn(C,M+116,H-y-9-hh)
    y += rh+5
y = para(y+9, 'Routine permitted changes can execute autonomously only after tool validation. '
    'Applying a plan does not verify physical loading or delivery: those milestones require '
    'attributable supporting evidence. Escalated work stays visible and owned, with autonomous '
    'case changes suspended until explicit human handback.', 11.5, 15.5)
C.showPage()

# Page 4: native vector diagram, styled to match the proposal.
W, H = landscape(A4)
CW = W - 2*M
C.setPageSize((W, H))
header(4, 'Information flow and responsibility boundaries')


def diagram_label(x, top, width, value, size=9, color=GRAY, bold=False):
    p = Paragraph(value, ParagraphStyle('diagram', fontName='Sans-Bold' if bold else 'Sans',
                  fontSize=size, leading=size*1.25, alignment=1, textColor=color))
    _, hh = p.wrap(width, H)
    if not bold:
        C.setFillColor(colors.white)
        C.rect(x-2, H-top-hh-1, width+4, hh+2, fill=1, stroke=0)
    p.drawOn(C, x, H-top-hh)
    return hh


def diagram_box(x, top, width, height, value, accent=False):
    C.setFillColor(RED if accent else PALE)
    C.setStrokeColor(RED if accent else LINE)
    C.setLineWidth(.8)
    C.roundRect(x, H-top-height, width, height, 5, fill=1, stroke=1)
    hh = diagram_label(x+8, top, width-16, value, 10,
                       colors.white if accent else INK, True)
    # Repaint the label at the vertical center after measuring.
    C.setFillColor(RED if accent else PALE)
    C.roundRect(x, H-top-height, width, height, 5, fill=1, stroke=1)
    diagram_label(x+8, top+(height-hh)/2, width-16, value, 10,
                  colors.white if accent else INK, True)


def diagram_arrow(points, color=RED, dashed=False):
    from math import atan2, cos, sin, pi
    C.saveState()
    C.setStrokeColor(color)
    C.setFillColor(color)
    C.setLineWidth(1)
    if dashed:
        C.setDash(3, 3)
    path = C.beginPath()
    path.moveTo(points[0][0], H-points[0][1])
    for xx, yy in points[1:]:
        path.lineTo(xx, H-yy)
    C.drawPath(path, stroke=1, fill=0)
    C.setDash()
    x2, y2 = points[-1]
    x1, y1 = points[-2]
    angle = atan2(y2-y1, x2-x1)
    head = C.beginPath()
    head.moveTo(x2, H-y2)
    for sign in [-1, 1]:
        head.lineTo(x2-6*cos(angle+sign*pi/6), H-(y2-6*sin(angle+sign*pi/6)))
    head.close()
    C.drawPath(head, stroke=0, fill=1)
    C.restoreState()


actors = [
    ('Sender', 'Instructions and<br/>readiness'),
    ('Collection driver', 'Pickup and<br/>progress reports'),
    ('Warehouse staff', 'Receipt, quantity,<br/>readiness, release'),
    ('Delivery driver', 'Loading, progress,<br/>delivery evidence'),
    ('Receiver', 'Availability,<br/>confirmation, dispute'),
]
actor_w = 130
step = (CW-actor_w)/4
for i, (name, report) in enumerate(actors):
    xx = M+i*step
    diagram_box(xx, 124, actor_w, 34, name)
    diagram_label(xx, 167, actor_w, report, 9)
    target = 285+i*65
    diagram_arrow([(xx+actor_w/2, 195), (target, 221)], color=GRAY)

diagram_box(265, 221, 300, 44, 'Controller: record and associate events', accent=True)

# Defined rules and agentic investigation branch from the same controller.
diagram_arrow([(300,265),(175,309)])
diagram_label(83, 278, 185, 'Known routine event')
diagram_arrow([(435,265),(435,309)])
diagram_label(339, 276, 190, 'Uncertain work needing<br/>a next-action choice')
diagram_box(80,309,190,38,'Ordinary event rules')
diagram_box(350,309,170,38,'Operations agent',accent=True)

# All operational effects pass validated commands.
diagram_arrow([(175,347),(175,399)])
diagram_arrow([(395,347),(310,399)])
diagram_label(299,365,175,'Selected tool calls')
diagram_box(80,399,270,38,'Validated application commands')

# Escalation retains an owned exception; authenticated handback returns to control.
diagram_arrow([(520,328),(558,328),(558,418),(600,418)])
diagram_label(566,348,166,'Owned unresolved<br/>exception')
diagram_box(600,399,175,38,'Human dispatcher')
diagram_arrow([(687,399),(745,399),(745,265),(565,265)])
diagram_label(575,280,164,'Authenticated resolution<br/>or explicit handback')

# Persistent state and scheduled obligations provide the continuation loop.
diagram_arrow([(215,437),(215,476),(370,476)])
diagram_box(370,456,250,40,'Persistent records, obligations<br/>and outbox')
diagram_arrow([(620,476),(785,476),(785,243),(565,243)],color=GRAY,dashed=True)
diagram_label(691,450,89,'Resume from<br/>current records',8)

para(509, 'Figure 2. WASEL information flow: defined rules, agent-selected actions, validated effects '
     'and human exception handling.', 9, 12, width=CW, font='Sans', color=GRAY)
C.showPage()

# Page 5: bounded build, constraints and evaluation.
W, H = A4
CW = W - 2*M
C.setPageSize((W, H))
header(5, 'Scope, safeguards and evaluation')
y = section(121, '07', 'Prototype scope and real-world constraints')
y = para(y, 'The first prototype will model one company warehouse and a portfolio of '
    '10-20 synthetic delivery orders, including collections that split into several orders. '
    'It will include an operations view, persistent records, scheduled follow-ups, the '
    'agent, simulated message and document tools, validated execution and escalation. '
    'Simulator responses will follow world state and actions.')
y = para(y+8, 'Incomplete records, delayed replies, conflicting evidence and changing '
    'availability are central constraints. Arabic, English and Arabizi messages are an '
    'intended input consideration. Live WhatsApp, phone, GPS and mapping integrations '
    'are later extensions; the initial prototype will measure model cost, latency, context '
    'size and contact burden within explicit run budgets.')
y = section(y+12, '08', 'Reliability, security and human oversight')
y = para(y, 'Tools will enforce authentication, case-scoped access and validated inputs; '
    'participant messages and documents will be treated as data rather than instructions '
    'that can override policy. Timeouts, bounded retries, duplicate-event handling and '
    'version checks will protect records. Exported traces will redact private contact '
    'information. Failed actions will retain their unresolved obligations. A failure matrix '
    'and lightweight threat model will cover stale records, wrong references, malicious '
    'inputs, tool failures and unsupported completion claims.')
y = section(y+12, '09', 'Success criteria and evaluation plan')
y = para(y, 'WASEL will be compared with a competent fixed workflow using the same '
    'records, tools, operational authority, scenarios and contact limits. Tests will cover '
    'routine work and held-out combinations of delays, incomplete information, disputed '
    'delivery evidence, competing route constraints and overnight resumption. An '
    'independent evaluator will check outcomes against simulator state and evidence; '
    'repeated runs will reveal variability.')
y = para(y+8, 'Primary measures are supported case resolution and verified order completion, '
    'false closure, policy violations, escalation usefulness, contact burden, time and cost '
    'per supported resolution. Memory checks will test lost obligations, stale facts and '
    'restart continuity. Zero unsupported terminal closures and zero out-of-policy applied '
    'changes are acceptance conditions for the evaluated set. Comparative improvement '
    'targets will follow pilot calibration.')
C.save()
print(OUT)
