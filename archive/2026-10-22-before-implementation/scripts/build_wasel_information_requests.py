"""Create a focused implementation information reference for WASEL."""
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/docx/wasel_implementation_information_requests.docx'
OUT.parent.mkdir(parents=True, exist_ok=True)
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
sec.top_margin = sec.bottom_margin = Inches(.7)
sec.left_margin = sec.right_margin = Inches(.75)
sec.footer_distance = Inches(.3)
for name in ['Normal', 'Title', 'Subtitle', 'Heading 1', 'Heading 2', 'List Bullet']:
    st = doc.styles[name]
    st.font.name = 'Arial'
    st.font.color.rgb = RGBColor(0, 0, 0)
    st.font.size = Pt(10.5)
    st.paragraph_format.line_spacing = 1.08
    st.paragraph_format.space_after = Pt(6)
    st.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:ascii'), 'Arial')
    st.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:hAnsi'), 'Arial')
    if st.element.pPr is not None:
        for border in list(st.element.pPr.findall(qn('w:pBdr'))): st.element.pPr.remove(border)
doc.styles['Title'].font.size = Pt(23)
doc.styles['Title'].font.bold = True
doc.styles['Subtitle'].font.size = Pt(11)
doc.styles['Heading 1'].font.size = Pt(15)
doc.styles['Heading 1'].font.bold = True
doc.styles['Heading 1'].paragraph_format.space_before = Pt(13)
doc.styles['Heading 1'].paragraph_format.space_after = Pt(7)
doc.styles['Heading 2'].font.size = Pt(11)
doc.styles['Heading 2'].font.bold = True
doc.styles['List Bullet'].paragraph_format.space_after = Pt(5)
doc.core_properties.title = 'Information needed to implement WASEL'
doc.core_properties.subject = 'Operational needs and implementation requirements'
doc.core_properties.author = 'Hassan Fawaz'
f = sec.footer.paragraphs[0]
f.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = f.add_run('WASEL implementation information   |   '); r.font.size = Pt(8)
field = OxmlElement('w:fldSimple'); field.set(qn('w:instr'), 'PAGE'); f._p.append(field)

def paragraph(s): return doc.add_paragraph(s)
def lead(label, content):
    p = doc.add_paragraph(); p.add_run(label+' ').bold = True; p.add_run(content); return p
def bullet(label, content):
    p = doc.add_paragraph(style='List Bullet'); p.add_run(label+' ').bold = True; p.add_run(content); return p
def heading(s, newpage=False):
    p = doc.add_paragraph(s, 'Heading 1')
    if newpage: p.paragraph_format.page_break_before = True; p.paragraph_format.space_before = Pt(0)
    return p

doc.add_paragraph('Information needed to implement WASEL', 'Title')
doc.add_paragraph('Operational needs and implementation requirements', 'Subtitle')
paragraph('We need to understand the company’s actual operation and identify where WASEL could provide useful support. The information below will define what WASEL observes, when it investigates, whom it contacts, which actions it may take, and how it follows work through to a supported outcome.')
paragraph('No company workflow or software capability is assumed here. Delivery and warehouse details apply only where they exist in the real operation. The owner can clarify priorities and decision authority; staff and the software provider may need to confirm operational and technical details.')

heading('1 The actual operation')
bullet('Business and service scope.', 'The services provided, the paying clients and other people served, the locations covered, operating hours, approximate work volume and busy periods. Identify which activities are handled internally and which depend on outside parties.')
bullet('The main unit of work.', 'What the company calls an order, job, collection or other work item. If goods are involved, establish how collections, delivery orders and packages relate. One order may contain several packages; one collection may contain several orders.')
bullet('The real sequence.', 'How work enters the business, who accepts it, the stages it passes through, the information exchanged at each handoff, and the variations between services or locations. Include parallel work and normal waiting or storage where relevant.')
bullet('Completion and remaining obligations.', 'What establishes that each stage happened and that the overall work is finished. Identify what remains open after a reschedule, return, cancellation or handoff. Obtain the company’s actual status names and meanings.')
lead('Why this matters.', 'These facts define the records and lifecycle WASEL must maintain. They prevent a system update, warehouse arrival or completed route from being mistaken for completion of every related order.')

heading('2 The work that needs help')
bullet('Recurring effort and uncertainty.', 'The tasks that require repeated checking, chasing replies, reconciling conflicting reports, coordinating changes or keeping unfinished work visible. Identify who performs them and what makes them difficult.')
bullet('Concrete examples and impact.', 'A few recent cases, how they were discovered, the facts missing at the time, the actions taken and the actual outcome. Capture frequency, staff effort and customer or financial impact where known; label rough estimates with a period and source.')
bullet('Existing improvements.', 'What staff, rules or software already handle well, what has been tried, and why a remaining problem persists. Preserve useful processes rather than assuming that manual work should always be replaced.')
lead('Why this matters.', 'This establishes whether WASEL has a meaningful role and which problem should define the first implementation. A clear fixed rule may be enough for a simple task; adaptive investigation needs a real reason to exist.')

heading('3 What needs attention before a problem occurs', True)
bullet('Upcoming commitments.', 'The planned dates, times and dependencies that matter to the operation: collections, preparation, departures, receiving windows or other deadlines. Distinguish requested times, estimates and agreed commitments.')
bullet('Useful warning signs.', 'The missing, stale or conflicting information that should attract attention before a commitment is missed. Examples might include unconfirmed readiness, an overdue acknowledgment or an expected arrival with no fresh update. Confirm which signs are meaningful in this business.')
bullet('Timing and tolerance.', 'How early each type of work should be checked, what normal variation is acceptable, and whether the threshold changes with the service, location, preparation needs or customer commitment.')
bullet('Continuation rules.', 'When another check is useful, which reply or event should resume work, how long it is reasonable to wait, and who takes ownership when uncertainty persists. Also identify healthy conditions that should not produce unnecessary alerts.')
lead('Implementation consequence.', 'Ordinary code can watch commitments and schedule checks. WASEL then chooses the relevant investigation and can request additional authorized information whenever needed. Its scope includes prevention and routine follow up, as well as reported incidents.')
lead('Illustrative example.', 'An order due for dispatch at 09:00 may need a readiness check at 08:30. We need the company’s real readiness cutoff and operating constraints before adopting that interval. “Not ready” at a checkpoint warrants investigation; it does not prove that the departure will fail.')

heading('4 The information used to make decisions')
bullet('Relevant facts.', 'For the selected workflow, obtain the information staff actually use: work item identity, current stage, assignments, commitments, readiness, location or custody if relevant, receiving windows, resource availability, instructions, previous attempts and supporting evidence.')
bullet('Source and reliability.', 'Where each fact is kept, who supplies or updates it, how recently it was confirmed, and whether it is an observation, estimate, agreement or verified outcome. Identify important information held only in messages, documents or staff memory.')
bullet('Missing or conflicting information.', 'Which fields are often absent or outdated, how staff resolve contradictions, and which prerequisites must be known before acting. Establish whether additional information can be requested and from whom.')
bullet('Relationships and history.', 'The identifiers that connect records, messages and evidence to the right work item. Include related orders or shared routes where applicable, and the history needed to resume unresolved work without repeating answered questions.')
lead('Why this matters.', 'WASEL needs a current, attributable view of the work. This determines its permitted reads, what it must retain between runs, and what evidence supports a consequential action. Unknown data must remain distinguishable from a confirmed negative result.')

heading('5 Who knows what and how people communicate', True)
bullet('Operational responsibilities.', 'The roles that know the facts, make arrangements and confirm physical or business outcomes. Where relevant, distinguish the client, recipient, dispatcher, warehouse staff, collection driver and delivery driver; use the company’s own roles and terminology.')
bullet('Decision and information authority.', 'Who may confirm availability, agree to a receiving arrangement, change instructions, revise a plan or establish completion. Identify backup contacts and who owns unresolved work across absences, shifts or days.')
bullet('Actual communication channels.', 'The channels and languages used, who has access to them, how a message links to an order, and how staff know that a reply requires action. Include voice notes or documents only if they form part of the selected workflow.')
bullet('Expected responses.', 'Normal response times, what to do after silence or refusal, how late replies are handled, and how contradictory messages are resolved. Obtain expectations about contact frequency and timing so WASEL does not create avoidable communication burden.')
bullet('Permitted participation.', 'Which people WASEL could contact, what it could ask or communicate, how its identity would be presented, and what staff should be able to see. Access to contact details alone does not establish permission for every type of message.')
lead('Why this matters.', 'These facts define the available information sources, communication tools and follow up behavior. They also establish who can make an agreement and who must own a case when the agent cannot resolve it.')

heading('6 What WASEL could be allowed to do')
bullet('Permitted action types.', 'Separate reading information, asking a question, sending a factual update, proposing a change, applying a change and recording a supported outcome. Permission for one does not automatically include the others.')
bullet('Conditions and limits.', 'The rules that govern each permitted action: necessary facts, actor authority, resource availability, affected work, required participant agreement, service limits and current records. Establish any restrictions on assignments, schedules, destinations, quantities or financial fields if relevant.')
bullet('Autonomous actions and human decisions.', 'Which routine actions could proceed within explicit rules, which must remain recommendations, and which belong to a dispatcher or owner. Identify the situations in which WASEL should stop attempting changes and hand over the decision.')
bullet('Evidence and control.', 'What supports receipt, readiness, loading, delivery or other completion claims where applicable. Establish who receives an escalation, how outstanding obligations remain visible, and how work is explicitly returned after human handling.')
lead('Why this matters.', 'These answers define an operating policy that application code can enforce. The agent may choose an action, but permissions and preconditions must govern its effects. An accepted plan change and a verified real-world outcome remain separate events.')

heading('7 The existing software and possible access', True)
paragraph('We need to understand the software actually used and the functions enabled for this company. The owner can identify who manages it and authorize an introduction. Supported technical capabilities should be confirmed by the responsible administrator, developer or vendor.')
bullet('Current tools and responsibilities.', 'The products used, what each handles, who maintains them, and which system holds the official record for orders, assignments and outcomes. Identify work that takes place outside the main software and existing automation that WASEL should build on.')
bullet('Supported reads.', 'Whether the required records can be accessed through an API, exports or another supported interface. An API is a defined way for software to request data or actions from another system. Confirm the available fields, identifiers, history, evidence attachments and permitted scope.')
bullet('Events and scheduled checks.', 'Whether changes can be delivered as events, or whether an integration must check periodically. A webhook is a notification sent by one system when an event occurs. Confirm which changes are exposed and how delayed or duplicate notifications are handled.')
bullet('Supported writes.', 'The operational actions the interface allows, the conditions it enforces and the result returned after a request. Distinguish accepted, pending, rejected and uncertain outcomes. Determine whether the actions needed for the first workflow are actually available.')
bullet('Concurrent work and failure handling.', 'How an integration detects staff edits, rejects outdated updates, avoids duplicate effects and resolves an uncertain result after a timeout or outage. Confirm whether a plan affecting several records can be applied consistently.')
bullet('Access and practical requirements.', 'Who approves access, available permissions, vendor cooperation, documentation, licensing or integration charges, approved data handling arrangements, and a test environment or anonymized sample. These are facts to confirm, not assumptions about the product.')
lead('Implementation consequence.', 'If integration is suitable, the existing software can keep the official operational records while WASEL retains investigation history, pending replies, deadlines and follow ups. A connector translates authorized reads and actions into WASEL’s tools.')
paragraph('If only read access is supported, the first implementation can investigate and recommend while staff apply changes. If safe writes or required data are unavailable, that limitation changes the feasible scope. A complete replacement platform would be a separate decision with wider requirements; it should not be inferred from a missing interface.')
lead('Useful technical follow up.', 'The most valuable material is the actual interface documentation, an anonymized record example, the available actions and status meanings, and a contact who can explain the behavior in a test or observed workflow. Credentials are not needed for this initial information request.')

heading('8 The first useful implementation', True)
bullet('One bounded workflow.', 'A recurring problem with a clear operational owner, identifiable inputs, useful decisions and observable outcomes. Confirm what is included and excluded, the people affected, and the dependencies that could prevent it from working.')
bullet('Representative cases.', 'Examples of normal work, the main difficult situation, and relevant variations such as a delayed reply, refusal, changed facts or missing evidence. The goal is to reproduce the actual decision problem, rather than one prepared successful story.')
bullet('A fair baseline and useful result.', 'How the team currently handles the work and which outcomes are measurable. Possible measures include staff handling effort, repeated contacts, unresolved-case age, timeliness, supported completion and correct escalation. Agree which matter; do not invent a numerical baseline.')
bullet('An operational sponsor and feedback source.', 'The person who can clarify the workflow, validate rules and review results. Identify the technical contact separately, along with the data or access each can provide.')
bullet('Practical boundaries.', 'A suitable test setting, permitted actions, staff fallback, conditions for pausing the pilot, and the effort the company can contribute. Clarify timing, costs and expectations about maintenance or handover after the student project where relevant.')
lead('Why this matters.', 'This turns a broad idea into an implementation that can be built and assessed. WASEL should first demonstrate useful, supported behavior on a real workflow before its authority or coverage expands.')

heading('Supporting material to request')
bullet('One normal case and one difficult case.', 'The real sequence, relevant participants, what information was available, actions taken and evidence of the outcome. An anonymized reference is enough for initial understanding.')
bullet('An anonymized sample of relevant records.', 'Actual field names, status values, timestamps and record relationships for the candidate workflow. Where messages or documents matter, include a small representative sample with identifying details removed.')
bullet('Current operating rules.', 'The rules or established practices for permitted changes, participant agreement, completion evidence, unresolved work and human decisions. Informal practice should be labeled until the responsible person confirms it.')
bullet('Operational and technical introductions.', 'A staff member who performs the work and the person who can confirm software access. Record which information each can provide and the agreed next item needed.')

heading('What this information should let us define')
paragraph('The resulting scope should identify the work WASEL supports; the information it may observe and request; the events and checkpoints that wake it; its permitted actions and limits; the records and context it retains; and the evidence or human ownership required for each outcome.')
paragraph('Record whether each important statement was reported by the owner, observed in an example, confirmed by the responsible person or still awaiting verification. Gaps remain open requirements. They should not be silently filled with assumptions about the company or its software.')

doc.save(OUT)
print(OUT)
