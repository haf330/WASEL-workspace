"""Create a neutral editable first-meeting discovery workbook."""
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/docx/business_discovery_meeting_workbook.docx'
OUT.parent.mkdir(parents=True, exist_ok=True)
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
sec.top_margin, sec.bottom_margin = Inches(.7), Inches(.65)
sec.left_margin = sec.right_margin = Inches(.75)
sec.header_distance = sec.footer_distance = Inches(.3)

for name in ['Normal', 'Title', 'Subtitle', 'Heading 1', 'Heading 2', 'Heading 3']:
    style = doc.styles[name]
    style.font.name = 'Arial'
    style.font.color.rgb = RGBColor(0, 0, 0)
    style.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:ascii'), 'Arial')
    style.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:hAnsi'), 'Arial')
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.line_spacing = 1.08
    if style.element.pPr is not None:
        for border in list(style.element.pPr.findall(qn('w:pBdr'))):
            style.element.pPr.remove(border)
doc.styles['Normal'].font.size = Pt(10)
doc.styles['Title'].font.size = Pt(23)
doc.styles['Title'].font.bold = True
doc.styles['Subtitle'].font.size = Pt(11)
doc.styles['Heading 1'].font.size = Pt(17)
doc.styles['Heading 1'].font.bold = True
doc.styles['Heading 1'].paragraph_format.space_before = Pt(0)
doc.styles['Heading 1'].paragraph_format.space_after = Pt(10)
doc.styles['Heading 2'].font.size = Pt(11)
doc.styles['Heading 2'].font.bold = True
doc.styles['Heading 2'].paragraph_format.space_before = Pt(8)
doc.styles['Heading 2'].paragraph_format.space_after = Pt(4)
doc.styles['Heading 2'].paragraph_format.keep_with_next = True

doc.core_properties.title = 'Business discovery meeting workbook'
doc.core_properties.subject = 'First meeting interview and follow up record'
doc.core_properties.author = 'Hassan Fawaz'
doc.core_properties.keywords = 'business discovery, interview, meeting notes, follow up'

footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run = footer.add_run('Business discovery   |   ')
run.font.size = Pt(8)
field = OxmlElement('w:fldSimple'); field.set(qn('w:instr'), 'PAGE')
footer._p.append(field)

def text(value, bold=False, size=None):
    p = doc.add_paragraph()
    r = p.add_run(value); r.bold = bold
    if size: r.font.size = Pt(size)
    return p

def note_lines(n=3, label='Notes'):
    p = text(label, bold=True, size=9)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.keep_with_next = True
    for _ in range(n):
        p = doc.add_paragraph(' ')
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = Pt(18)
        pPr = p._p.get_or_add_pPr()
        borders = OxmlElement('w:pBdr')
        border = OxmlElement('w:bottom')
        for k, v in [('val', 'single'), ('sz', '3'), ('space', '0'), ('color', 'D9D9D9')]:
            border.set(qn('w:'+k), v)
        borders.append(border)
        between = OxmlElement('w:between')
        for k, v in [('val', 'single'), ('sz', '3'), ('space', '0'), ('color', 'D9D9D9')]: between.set(qn('w:'+k), v)
        borders.append(between); pPr.append(borders)

def question(title, probes='', n=3, label='Response and evidence'):
    doc.add_paragraph(title, 'Heading 2')
    if probes:
        p = text(probes, size=9)
        p.paragraph_format.space_after = Pt(3)
    note_lines(n, label)

def fill(label, width=62):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    p.add_run(label+'  ').bold = True
    p.add_run('_'*width)

def page(title, route, intro=''):
    heading = doc.add_paragraph(title, 'Heading 1')
    heading.paragraph_format.page_break_before = True
    p = text(route, bold=True, size=9)
    p.paragraph_format.space_after = Pt(9)
    if intro: text(intro)

def table(headers, widths, rows, height=.45):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    props = t._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        b = OxmlElement('w:'+edge)
        for k, v in [('val', 'single'), ('sz', '4'), ('color', 'D9D9D9')]: b.set(qn('w:'+k), v)
        borders.append(b)
    props.append(borders)
    margins = OxmlElement('w:tblCellMar')
    for edge in ['top', 'left', 'bottom', 'right']:
        m = OxmlElement('w:'+edge); m.set(qn('w:w'), '90'); m.set(qn('w:type'), 'dxa'); margins.append(m)
    props.append(margins)
    for col, w in zip(t.columns, widths): col.width = Inches(w)
    header = t.rows[0]
    repeat = OxmlElement('w:tblHeader'); header._tr.get_or_add_trPr().append(repeat)
    for i, h in enumerate(headers):
        c = header.cells[i]; c.width = Inches(widths[i]); c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        sh = OxmlElement('w:shd'); sh.set(qn('w:fill'), 'E7E7E7'); c._tc.get_or_add_tcPr().append(sh)
        c.paragraphs[0].paragraph_format.space_after = Pt(0)
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(9)
    for values in rows:
        row = t.add_row(); row.height = Inches(height)
        no_split = OxmlElement('w:cantSplit'); row._tr.get_or_add_trPr().append(no_split)
        for i, v in enumerate(values):
            c = row.cells[i]; c.width = Inches(widths[i]); c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.05
            p.add_run(v).font.size = Pt(9)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return t

# 1
doc.add_paragraph('Business discovery meeting workbook', 'Title')
doc.add_paragraph('First meeting interview and follow up record', 'Subtitle')
text('Purpose: understand the business, its current work and its priorities before deciding whether any proposed solution would help. Leave with a verified summary, the right follow up contacts and a clear next step.')
fill('Business name', 51); fill('Date and location', 47); fill('Interviewer', 53); fill('Time available and focus', 39)
table(['Participant and role', 'What they can clarify'], [3.25, 3.5], [['',''],['',''],['','']], .36)
doc.add_paragraph('Opening the conversation', 'Heading 2')
text('“Thank you for meeting with me. I would like to understand how your business works and what matters most to your team before suggesting anything. Could we start with what you do and then walk through a recent piece of work? Please correct any question that does not fit your operation.”')
doc.add_paragraph('How to use this workbook', 'Heading 2')
text('Ask the main question first. Use the smaller prompts only when useful. Follow the owner’s account rather than reading every question in order. Use their terms. Do not assume a warehouse, drivers, dispatch software, a particular business model or a need for AI.', size=9)
text('Start with pages 2–8 and close with page 9. Pages 10–14 are conditional follow ups. Page 15 records missing evidence and agreed actions. If time is short, prioritize the business overview, one normal case, one difficult case, the main priority and the next step.', size=9)
text('For each important answer, note who said it, the period or example it refers to, and whether it was shown in a record. Mark unknown or not applicable explicitly. A rough estimate is useful when labeled; unknown is not zero.', size=9)
note_lines(2, 'Owner’s main expectation for this meeting')

# 2
page('Understand the business', 'Core interview', 'Use the owner’s description before introducing examples or technology.')
question('How would you describe the business to someone who knows nothing about it?', 'What do you provide? Who buys it, who uses it, and who benefits? Are these the same people?', 3)
question('What does the business handle and how is it organized?', 'Main services or products; customers served; areas or locations; own staff versus partners; main revenue sources. Ask which activities are outside its scope.', 3)
question('What does a typical week look like?', 'Approximate work volume and unit; quiet versus busy periods; operating hours; service promises; growth or seasonal changes. Label estimates with a period and source.', 3)
question('What matters most to you over the next few months?', 'What is working well? What must remain dependable? Which changes or constraints shape your priorities?', 3)
fill('Their terms for the main work item and its completion', 21)

# 3
page('Map the ordinary flow of work', 'Core interview', '“Take me from the first request to the point where you consider the work fully finished.” Capture the real sequence, including external people and parallel work.')
table(['Step and trigger', 'Who does what', 'Record or channel', 'What ends the step'], [1.5, 1.85, 1.55, 1.85], [['','','',''] for _ in range(7)], .50)
question('Where do responsibility and information change hands?', 'Who knows the work is ready for the next step? What happens if the next person has not acknowledged it? Which facts remain provisional?', 2)
question('What makes an item complete rather than merely updated or handed over?', 'Required confirmation; unfinished obligations; cancellation or reversal; record of final outcome. Ask for the actual rules, not an assumed status vocabulary.', 2)
note_lines(2, 'Variations to this flow and steps to observe later')

# 4
page('Understand people and communication', 'Core interview')
question('Who keeps daily work moving and who makes the important decisions?', 'Roles and approximate team size; locations or shifts; outside parties; decisions reserved for the owner; who notices, investigates and follows up.', 3)
table(['Role or party', 'Information or decision owned', 'Channel and handoff'], [1.6, 2.65, 2.5], [['','',''] for _ in range(4)], .46)
question('How do people ask questions and know a reply needs action?', 'Actual channels and languages; who receives them; how messages link to a work item; expected response time; no reply, refusal or contradictory replies.', 3)
question('What happens when someone is absent or a shift ends?', 'Where open work is kept; who takes ownership; repeat contacts; information held only in someone’s memory; backup contacts and escalation.', 3)
fill('Best staff member for a day to day walkthrough', 26)

# 5
page('Walk through one successful recent case', 'Core interview', 'Ask for an actual recent example. Use an anonymized reference and the owner’s real sequence. Do not request private customer details just to understand the process.')
fill('Case reference and approximate date', 31)
fill('Service or type of work', 41)
question('What did the first request contain and what was agreed?', 'Original input, required fields, requested versus committed time, who accepted it and where that agreement was recorded.', 2)
table(['When or sequence', 'Action and responsible role', 'Record or confirmation shown'], [1.35, 2.7, 2.7], [['','',''] for _ in range(5)], .45)
question('How did the team know each step had actually happened?', 'Which confirmations were direct? Which were estimates? What final evidence made the result trustworthy?', 2)
question('What effort did this case require even though it went well?', 'People involved; repeated checks; calls or messages; work outside the software; anything they want to preserve.', 2)
fill('Evidence seen or person who can show it later', 27)

# 6
page('Walk through one difficult recent case', 'Core interview', '“Tell me about a recent case that needed extra attention, took longer than expected or had an uncertain outcome.” Use the facts before proposing a cause.')
fill('Case reference and approximate date', 31)
question('What happened and how was it first discovered?', 'What was expected? First observable sign; who noticed; when they noticed; when the underlying issue may have started; whether earlier information was available.', 3)
question('What did the team have to investigate or coordinate?', 'Questions asked; sources checked; conflicting or missing information; options considered; why the chosen action was feasible or necessary.', 3)
question('What was the outcome and what remained open?', 'Actual consequence for customer, staff, time, cost or goods if relevant; supporting evidence; owner of remaining work; next deadline.', 3)
question('What do you think caused it and how certain is that explanation?', 'Distinguish an observed cause from a likely explanation. What would prevent recurrence? What information would confirm the cause?', 2)
note_lines(2, 'Owner’s exact words about the hardest part')

# 7
page('Find the priorities and a useful baseline', 'Core interview', '“Which recurring tasks or problems would you most like to improve, and why?” Do not assume that every manual task is a problem or that every problem needs AI.')
table(['Priority and problem', 'How often and evidence period', 'Effort or impact and source'], [2.15, 2.1, 2.5], [['1  ','',''],['2  ','',''],['3  ','','']], .68)
question('What has already been tried and why did it help or fail?', 'Existing automation, process changes, training or vendor features. What works well enough to leave alone?', 3)
question('How would you know an improvement was worthwhile?', 'Current versus desired result; available records; quality as well as speed; repeated contacts, unresolved age, rework, errors or cost only if relevant. Do not invent a baseline.', 3)
question('Which single problem is small enough to explore first?', 'A recent representative case; who feels the pain; frequency; value of improvement; dependencies; unacceptable disruption. A simple workflow or rule may be sufficient.', 3)
fill('Main priority in their own words', 33)

# 8
page('Understand the tools and available records', 'Core interview', 'Ask what is actually used today. Separate a product’s advertised features from the functions enabled in this business.')
table(['Tool and purpose', 'Who uses or maintains it', 'What it records or automates'], [2.05, 2.1, 2.6], [['','',''] for _ in range(4)], .49)
question('Where is the trusted current record for each important fact?', 'Work item identity, assignments, commitments, state, messages and evidence if relevant. What lives outside the main system? Which records conflict, arrive late or require manual entry?', 3)
question('What does the existing software already do well?', 'Notifications, scheduling, checks, follow ups, reporting or other functions they name. What is available but unused, and why?', 2)
question('Who can explain supported access and demonstrate the actual workflow?', 'Owner, internal administrator, developer or software vendor; authorized screen walkthrough; export or documentation; test environment if one exists. Do not ask the owner to guess API capabilities.', 3)
fill('Technical contact or introduction to request', 29)
fill('Record or example that can be shared and by whom', 19)

# 9
page('Confirm the understanding and next step', 'Close the first meeting', 'Read the summary back and invite corrections before discussing a build.')
note_lines(4, 'Our understanding of the business and the main problem')
note_lines(3, 'What the owner corrected or added')
question('What could we explore first and what would make it useful?', 'Candidate scope only; what is excluded; who would use it; evidence needed; success criterion; practical time, staff or budget constraints. Do not commit to capabilities before checking access.', 3)
question('Who else should we speak with and what should we see?', 'A staff member who does the work; person responsible for the software; representative successful and difficult cases. Ask whether an introduction or observation is possible.', 2)
text('Direction after this meeting:  [ ] More discovery   [ ] Explore one bounded pilot   [ ] No useful fit yet', size=9)
table(['Agreed next action', 'Responsible person', 'Date or prerequisite'], [3.15, 1.8, 1.8], [['','',''],['','',''],['','','']], .4)
note_lines(2, 'Anything important we have not asked or understood')

# 10
page('Clarify rules and possible delegated work', 'Conditional follow up once a real candidate problem is identified', 'Ask how the business handles these decisions today before discussing what software might do. Unknown permissions remain unresolved.')
question('Which rules govern the candidate workflow?', 'Commitments, readiness conditions, quantities or capacity if relevant, exceptions, cancellation or reversal, required agreement, evidence and who can change the rules.', 3)
table(['Possible action', 'Who may do it and under which conditions', 'Confirmation or limit'], [1.9, 3.05, 1.8], [['Read information','',''],['Ask or send a message','',''],['Change a plan or assignment','',''],['Confirm completion','',''],['Escalate or return control','','']], .38)
question('What must remain a human decision and why?', 'Which changes could be automatic under explicit limits? Which should be recommendations only? Who receives unresolved work, by when, and how is control returned?', 3)
question('What could go wrong and how would the team recover?', 'Wrong information, unavailable system, duplicate action, late reply, simultaneous staff edit, rejected change or missing evidence. What is the safe current fallback?', 2)
note_lines(2, 'Restrictions and permissions still needing confirmation')

# 11
page('Explore physical delivery only if it applies', 'Conditional module do not assume any of these stages exist', 'First ask whether physical goods, collections, storage or deliveries form part of the business. Skip any part that does not apply.')
question('What is the actual path of the goods?', 'Who releases them; who collects; intermediate locations if any; who receives and prepares; how orders or packages link; whether one order contains several boxes; route and day variations.', 3)
question('How are custody and readiness established?', 'Identity, quantities, receipt and release confirmations; last known holder; goods still inbound versus present but unfinished; normal holding; lost labels or mismatches.', 3)
question('How are work, people and receiving windows assigned?', 'Which times are estimates versus commitments; capacity and other work; who chooses assignments; recipient availability; changes and participant agreement.', 3)
question('What happens after an unsuccessful collection or delivery?', 'Retry or return rules; evidence; customer and client contacts; remaining obligations; whether a route finishing closes only its own orders.', 3)
note_lines(2, 'Stages that do not apply or need a staff walkthrough')

# 12
page('Explore money and stock only if they apply', 'Conditional module keep facts and financial authority separate', 'Ask whether payment, cash collection, settlements, stock or losses affect the selected workflow. Do not expand scope merely because these functions exist.')
question('What money changes hands and when?', 'Payer, payee, amount, currency, timing, evidence, reconciliation, refunds, returns or disputes. Record the process without copying private account details.', 3)
question('Who can change amounts or settle a discrepancy?', 'Current checks, approval limits, separation of duties, authoritative record and audit trail. Which financial decisions are outside any proposed delegation?', 3)
question('Does the business need to track quantities or stock?', 'Units, ownership, incoming versus available goods, reservations, adjustments, discrepancies, loss or damage, and the confirmation needed to change a record.', 3)
question('What operational information depends on these records?', 'For the candidate workflow, distinguish required read access from authority to alter balances or quantities. What happens when figures are unknown or inconsistent?', 3)
fill('Appropriate finance or stock contact', 32)

# 13
page('Technical access and data follow up', 'For the person who maintains the actual system', 'Arrange a separate technical walkthrough if the owner cannot confirm these points. Collect documentation or examples rather than credentials.')
question('What supported interfaces are available to this business?', 'Exact product and enabled version; vendor or ownership; API, events, exports or other supported access; read versus write scope; licensing or fees; documentation and a test account or environment.', 3)
question('Can the required facts be identified and kept current?', 'Stable IDs; status meanings; timestamps and time zones; related records; source attribution; attachments; update frequency; missing values; retention and historical coverage.', 3)
question('How would authorized access be granted and limited?', 'Who approves it; available roles and scopes; which fields are necessary; permitted purpose; retention or deletion expectations; approved hosting or sharing restrictions; how access is revoked.', 3)
question('Where would communication happen and how would replies be linked?', 'Approved channels, sender identity, languages, contact authority, delivery acknowledgments, reply association, provider limitations and staff visibility.', 2)
fill('Documentation and anonymized samples requested', 24)
fill('Items that need vendor confirmation', 32)

# 14
page('Technical execution and pilot follow up', 'For the technical owner and the operational sponsor', 'The ability to read records does not establish the ability to make safe operational changes.')
question('Which actions can be applied and how are they confirmed?', 'Supported change types, preconditions, participant agreement, validation location, accepted versus pending or rejected results, audit trail and evidence for actual completion.', 3)
question('How are changing records and partial failures handled?', 'Concurrent staff edits; record versions or equivalent checks; duplicate events and retries; uncertain write outcome; multi record changes; limits, outages and reconciliation. If unsupported, what must stay with staff?', 3)
question('What would a small reversible pilot need?', 'Named workflow and users; anonymized or test cases first; baseline and success measures; operating hours; access limits; human fallback; stop conditions and who can pause it.', 3)
question('Who would own the work after the student project?', 'Setup and running costs to confirm; maintenance and support; data and software ownership expectations; training; vendor cooperation; handover; budget and approval process if relevant.', 3)
note_lines(2, 'Decisions that remain open before any implementation')

# 15
page('Evidence and follow up register', 'Complete during or immediately after the meeting', 'Keep reported answers, observed evidence and our hypotheses distinct. Do not turn an unverified answer into a design requirement.')
table(['Statement or open question', 'Source and evidence status', 'Who can verify and next step'], [2.45, 2.05, 2.25], [['','',''] for _ in range(6)], .56)
text('Evidence status: reported by participant; shown in a record; our inference; unknown; or not applicable. Record the relevant date, sample period or case reference.', size=9)
table(['Artifact or access requested', 'Who may share or approve it', 'Due or agreed condition'], [2.8, 2.3, 1.65], [['','',''] for _ in range(3)], .44)
note_lines(3, 'Candidate opportunity as a hypothesis and how to test it')
text('Before proceeding, confirm: a real problem and its owner; a current workflow and example; an observable outcome; necessary information; permitted actions; a fallback; technical feasibility; and the next person or evidence needed. If a point is unknown, retain it as an open action.', size=9)

doc.save(OUT)
print(OUT)
