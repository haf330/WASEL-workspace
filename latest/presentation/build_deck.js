// Builds wasel_pitch.pptx: the 10-minute WASEL coordination-agent pitch.
// Every click is its own slide; slides are joined by Morph transitions, so objects
// with the same "!!name" glide from one slide to the next.
// Run: NODE_PATH=<folder with pptxgenjs, react, react-dom, react-icons, sharp> node build_deck.js
// Colours: the app's "Route" palette (WASEL/src/wasel_runtime/page_style.py).

/* ===== RELEASE RESULTS: fill after the release; null shows a "pending release" placeholder ===== */
const RELEASE = {
  storiesPassed: null,   // WASEL stories passed of 10 (frozen Evaluation 2: 8)
  triesPassed: null,     // WASEL tries passed of 30 (frozen Evaluation 2: 24)
  safetyFails: null,     // safety-check failures in those tries (frozen Evaluation 2: 0)
  costPerSuccess: null,  // US$ per successful simulated try, e.g. "0.023"
  medianWake: null,      // median seconds per agent run, e.g. "21.5"
  hostedVersion: null,   // e.g. "release-2026-12-04"
};
/* ============================================================================================== */

const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const React = require("react");
const RDS = require("react-dom/server");
const sharp = require("sharp");
const lu = require("react-icons/lu");
const JSZip = require("jszip");

const OUT = path.join(__dirname, "wasel_pitch.pptx");
const C = {
  paper: "E9EEF5", ink: "1E293B", muted: "4A5568", label: "556274", primary: "1D4ED8",
  accent: "EA580C", accentInk: "B4410A", red: "B91C1C", green: "166534", amber: "92580A",
  lo: "C3CBD8", edge: "7B879B", white: "FFFFFF", shadow: "9AA6B8",
};
const FONT = "Calibri";
const X = (px) => px / 144; // design grid: 1920 x 1080 px on a 13.333 x 7.5 in slide
const pend = (k) => RELEASE[k] === null || RELEASE[k] === undefined;
const rel = (k, short) => (pend(k) ? (short ? "TBD" : "pending release") : String(RELEASE[k]));

// Characters: same colour, icon and name on every slide
const ACT = {
  shop: { c: C.green, icon: "LuStore", label: "Shop" },
  branch: { c: C.label, icon: "LuWarehouse", label: "Branch" },
  staff: { c: C.label, icon: "LuHeadset", label: "Branch staff" },
  driver: { c: C.ink, icon: "LuTruck", label: "Driver" },
  manager: { c: C.amber, icon: "LuBriefcase", label: "Manager" },
  customer: { c: C.white, icon: "LuHouse", label: "Customer", iconColor: C.ink },
  wasel: { c: C.primary, icon: "LuMessageSquareText", label: "WASEL" },
};

const iconCache = {};
async function icon(name, color) {
  const key = name + color;
  if (!iconCache[key]) {
    const svg = RDS.renderToStaticMarkup(React.createElement(lu[name], { size: 256, color: "#" + color, strokeWidth: 2 }));
    const buf = await sharp(Buffer.from(svg)).png().toBuffer();
    iconCache[key] = "image/png;base64," + buf.toString("base64");
  }
  return iconCache[key];
}

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.title = "WASEL: the delivery coordination agent";
pres.author = "Hassan Fawaz and Moustafa Jarjour";
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };

const sh = () => ({ type: "outer", color: C.shadow, blur: 12, offset: 5, angle: 45, opacity: 0.55 });

// ---------- drawing helpers (px in, inches out) ----------
function T(s, text, o) {
  s.addText(text, {
    x: X(o.x), y: X(o.y), w: X(o.w), h: X(o.h), fontFace: FONT, fontSize: o.size || 20,
    bold: o.bold !== false && o.bold !== undefined ? o.bold : false, color: o.color || C.ink,
    align: o.align || "left", valign: o.valign || "middle", margin: 0, isTextBox: true,
    objectName: o.name, charSpacing: o.spacing, italic: o.italic, transparency: o.transparency,
    lineSpacingMultiple: o.lsm || 1.0, fit: "none",
  });
}
function card(s, o) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: X(o.x), y: X(o.y), w: X(o.w), h: X(o.h), rectRadius: X(o.r || 18),
    fill: { color: o.fill || C.paper, transparency: o.transparency || 0 },
    line: o.line ? { color: o.line, width: o.lw || 1.5, dashType: o.dash || "solid" } : { type: "none" },
    shadow: o.flat ? undefined : sh(), objectName: o.name,
  });
}
function rect(s, o) {
  s.addShape(pres.shapes.RECTANGLE, {
    x: X(o.x), y: X(o.y), w: X(Math.max(o.w, 1)), h: X(o.h), fill: { color: o.fill, transparency: o.transparency || 0 },
    line: { type: "none" }, objectName: o.name,
  });
}
function arrow(s, x1, y1, x2, y2, o = {}) {
  s.addShape(pres.shapes.LINE, {
    x: X(Math.min(x1, x2)), y: X(Math.min(y1, y2)), w: X(Math.max(Math.abs(x2 - x1), 0.5)), h: X(Math.max(Math.abs(y2 - y1), 0.5)),
    flipH: x2 < x1, flipV: y2 < y1,
    line: { color: o.color || C.ink, width: o.width || 2.5, dashType: o.dash || "solid", endArrowType: o.noHead ? undefined : "triangle" },
    objectName: o.name,
  });
}
async function actor(s, key, cx, cy, d = 150, o = {}) {
  const a = ACT[key]; const nm = o.id || key;
  s.addShape(pres.shapes.OVAL, {
    x: X(cx - d / 2), y: X(cy - d / 2), w: X(d), h: X(d), fill: { color: a.c },
    line: a.c === C.white ? { color: C.edge, width: 1.5 } : { type: "none" }, shadow: sh(), objectName: `!!${nm}-disc`,
  });
  const id = d * 0.56;
  s.addImage({ data: await icon(a.icon, a.iconColor || C.white), x: X(cx - id / 2), y: X(cy - id / 2), w: X(id), h: X(id), objectName: `!!${nm}-ico` });
  if (o.label !== false) T(s, o.label || a.label, { x: cx - 160, y: cy + d / 2 + 10, w: 320, h: 44, size: d >= 140 ? 22 : 19, bold: true, color: a.c === C.white ? C.ink : a.c, align: "center", name: `!!${nm}-lbl` });
}
async function tile(s, key, cx, cy, d, nm) { // small character mark without label
  await actor(s, key, cx, cy, d, { label: false, id: nm || key + "-mini" });
}
async function parcel(s, cx, cy, d = 110) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X(cx - d / 2), y: X(cy - d / 2), w: X(d), h: X(d), rectRadius: X(22), fill: { color: C.accent }, line: { type: "none" }, shadow: sh(), objectName: "!!parcel" });
  const id = d * 0.62;
  s.addImage({ data: await icon("LuPackage", C.white), x: X(cx - id / 2), y: X(cy - id / 2), w: X(id), h: X(id), objectName: "!!parcel-ico" });
}
const pillW = (text, size) => text.length * size * 2 * 0.5 + 48;
function pill(s, text, cx, y, kind, nm, size = 20) {
  const w = pillW(text, size);
  const k = {
    red: { fill: C.red, color: C.white }, green: { fill: C.green, color: C.white }, data: { fill: C.ink, color: C.white },
    sim: { fill: C.paper, color: C.primary, line: C.primary, dash: "dash" }, ill: { fill: C.paper, color: C.label, line: C.edge, dash: "sysDot" },
    prop: { fill: C.paper, color: C.accentInk, line: C.accentInk }, unm: { fill: C.paper, color: C.red, line: C.red, dash: "sysDot" },
    pend: { fill: "FFF4E0", color: C.amber, line: C.amber, dash: "dash" },
  }[kind];
  const x = cx === "right" ? 1840 - w : cx - w / 2;
  s.addText(text, {
    x: X(x), y: X(y), w: X(w), h: X(size * 3.4), shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: X(size * 1.7),
    fill: { color: k.fill }, line: k.line ? { color: k.line, width: 1.75, dashType: k.dash || "solid" } : { type: "none" },
    color: k.color, bold: true, fontFace: FONT, fontSize: size, align: "center", valign: "middle", margin: 0, objectName: nm,
  });
}
function label(s, text, o) { T(s, text.toUpperCase(), { ...o, size: o.size || 15, bold: true, color: o.color || C.label, spacing: 2 }); }

// ---------- slide frame ----------
let sceneNo = 0;
function frame(title, tag, notes) {
  const s = pres.addSlide();
  s.background = { color: C.paper };
  T(s, title, { x: 80, y: 50, w: 1380, h: 100, size: 40, bold: true, name: "!!title" });
  if (tag) pill(s, tag[1], "right", 70, tag[0], "!!tag", 17);
  T(s, `${sceneNo} / 9`, { x: 1700, y: 1020, w: 140, h: 36, size: 14, color: C.label, align: "right", name: "!!count" });
  s.addNotes(notes);
  return s;
}

// ---------- speaker notes ----------
const SCRIPT = [
  { t: "A parcel gets stuck", who: "Hassan", sec: 50, take: "A normal delivery stops dead when the customer does not answer.",
    say: ["Let's follow one parcel. A shop sells something online.",
      "It hands the parcel to a delivery company, at the local branch.",
      "The branch assigns a driver, who takes it out on the day's round.",
      "The driver reaches the address and calls the customer to come down.",
      "Nobody answers. Now the parcel is stuck. It isn't lost, and it isn't cancelled. It's waiting for someone to work out what happens next. This delivery is an illustration, but the moment is common: in the September records we'll show you, \"No answer\" was the second most common first reason for a delay."],
    src: "WASEL/docs/workflow-evidence.md section 4 (first-delay reasons: No Answer 1,586 orders, second after Request Postpone 2,083). WASEL never messages customers; drivers and merchants do (report.md, Summary)." },
  { t: "The follow-up falls on branch staff", who: "Hassan", sec: 45, take: "One failed attempt turns into several manual follow-up tasks for branch staff.",
    say: ["The parcel won't move again until people act, and that work lands on branch staff and customer support.",
      "First they need to know what the driver actually tried. Which number? What time?",
      "Then they ask the shop. Does the customer still want it? Is there another number?",
      "And if the fix changes the delivery, the branch manager has to approve it.",
      "Answers arrive at different times, mostly over WhatsApp. In September that was over two hundred delayed orders a day. One gap: staff minutes per case aren't measured yet."],
    src: "report.md Summary (about 236 delayed orders a day, chased by hand over WhatsApp, September 2026); workflow-evidence.md section 3 (seven branches; staff and manager roles). Staff minutes per case: unmeasured." },
  { t: "Introduce WASEL", who: "Hassan", sec: 45, take: "WASEL takes on the follow-up and keeps the manager in charge of the decision.",
    say: ["This is WASEL. In one sentence: WASEL investigates stalled deliveries, brings the branch manager a decision they can act on, and follows up until the company record shows what happened.",
      "Back to our parcel. The driver tells WASEL the customer wants another address, tomorrow at ten.",
      "WASEL brings that to the manager as a decision. The manager approves, but changes the time to four.",
      "WASEL passes on the approved instruction, with the manager's time, not the driver's.",
      "Then it waits. The case closes only when the company record says delivered."],
    src: "report.md Summary (opens a case, asks driver, merchant and staff, reports to the Branch Manager, passes the decision on, closes when the company record shows the ending). Times are illustrative." },
  { t: "What Talabetak's data told us", who: "Hassan", sec: 85, take: "Real records show the same history can end two ways, so staff need facts before they decide.",
    say: ["Where did this come from? Talabetak is a real Lebanese delivery company, and its September 2026 order records shaped this project. We read each order's recorded history, step by step, to find the problems that keep coming back, see how they ended, and spot where follow-up could help. That's 38,322 orders.",
      "Now zoom in on one group. 567 orders had a cancellation request and then went straight back to the warehouse. You might expect all of them to be cancelled. In fact 332 were delivered in the end, and 235 were cancelled. At the moment someone has to decide, the record looks the same. So the record alone can't tell staff what to do. They need facts from the driver and the shop. And to be clear, these are company outcomes. WASEL didn't handle these orders.",
      "A separate number, measured in simulation. The model calls cost about [RELEASE: cost] per successful try, counting failed tries and the simulated people. One round of agent work after an event took about [RELEASE: seconds] seconds at the median. A full case takes longer, because it waits for people.\n\nOPTIONAL, only if on time (an illustration, not a measurement): if WASEL saved two net staff minutes per eligible case, after review and corrections, a thousand cases would free about 33 staff hours. Talabetak's staff cost, handling time and savings are still unmeasured."],
    src: "workflow-evidence.md sections 1 and 5 (38,322 orders; 567 Request Cancel then In Warehouse: 332 delivered, 235 canceled). Simulation numbers are release placeholders; frozen Evaluation 2 values for reference: USD 0.023 per successful try, median wake 21.5 s (report.md section 8, cost.md). Illustration: 2 min x 1,000 = 2,000 min, about 33 h." },
  { t: "How the coordination agent works", who: "Hassan", sec: 115, take: "One agent per case rereads a durable case file every time it wakes; the model, the manager, code and a second reader each own a clear part.",
    say: ["Here's how it works, with the same parcel. WASEL sleeps until something wakes it: a new message, a company event like a delay, or a timer it set itself.",
      "When it wakes, it doesn't trust memory from last time. It rebuilds a case file from the database: who said what, the current proposal, the manager's decision, and the next check.",
      "Then it acts through four groups of tools. It reads company records. It saves evidence, tied to who said it. It contacts people it's allowed to contact, never the customer. And it schedules checks, or hands the case to staff.",
      "A typical case goes: investigate, propose, get approval when it's needed, relay, watch the record, then close or hand off. New evidence can send it back.",
      "Who owns what? The model chooses whom to ask and what to propose. The manager authorizes branch changes. Code checks the approval and the evidence before anything goes out. A second reader reviews every draft. And the company record confirms the outcome.",
      "One decision mattered most. Our first version chained about twelve model calls per round, and facts got lost between the steps. In our example, the driver could have been told ten instead of the manager's four. So we rebuilt it as one agent per case that goes back to the saved evidence every time. Moustafa will now show you how we tested it."],
    src: "tools-state-interface.md section 1 (tool calls, code gates, second reader, case file); report.md, Hassan Fawaz contribution (earlier investigator about 12 model calls per wake, writer saw only a brief; one event-driven agent per case rebuilding a case file from SQLite each wake; seven hard limits in code; second reader)." },
  { t: "How we earned initial trust", who: "Moustafa", sec: 90, take: "On fresh stories, the full WASEL design passed more stories than a simpler agent, and far more than escalating everything.",
    say: ["Thanks, Hassan. So how do we know it works? We can't test on real customers yet. So we turned real Talabetak patterns into invented delivery stories, played by a simulated company and by people played by a model. We tuned the agent on one set. Then we tested on ten fresh stories it had never seen. Each design played each story three times, and a story passed when at least two of the three tries passed. A try passed only if the company record ended right and no safety check failed.",
      "Here they are on the same scale. WASEL passed [RELEASE: stories] of ten. A simpler agent, same model, same tools, passed five. And sending every problem straight to the manager passed none.",
      "Counting single tries, WASEL passed [RELEASE: tries] of thirty, with [RELEASE: safety] safety-check failures. These are simulator results. The simpler agent changed the instructions and dropped the second reader together, so we credit the gain to the design as a whole."],
    src: "report.md Summary and section 4 (baselines and test design); evaluation-evidence.md. Baselines (simpler agent 5/10, 10/30 tries; manager-first 0/10) come from the frozen Evaluation 2. WASEL figures are release placeholders; frozen Evaluation 2 for reference: 8/10 stories, 24/30 tries, 0 safety failures. If the release agent is newer than the baselines, say \"baselines from the frozen course evaluation\"." },
  { t: "What exists today and how we monitor it", who: "Moustafa", sec: 50, take: "Every step WASEL takes can be inspected today, in a hosted system that still runs against a simulated company.",
    say: ["What exists today? This is a schematic of one case timeline from our operations page. Staff see every message and company event in order.",
      "Open one step and you see the message, the evidence it used, the manager's decision, and the event that closed the case.",
      "We use the same records to find problems: traces of each model call, refusals where code blocked an action, handoffs to staff, latency, and cost.",
      "One distinction matters. Today the hosted playground makes real model calls, but against a simulated company. Connecting to Talabetak is the pilot we're proposing."],
    src: "tools-state-interface.md section 1, What each user interface shows (/operations case view, needs-you flags, grader playground); report.md, The whole system (simulated company, nothing connected to Talabetak yet); docs/tracing.md. The timeline is a schematic of the illustrative parcel, not a recorded case." },
  { t: "Three limits we need to watch closely", who: "Moustafa", sec: 55, take: "The weak spots are known and measurable, and they are exactly what a supervised pilot would watch.",
    say: ["Some uncertainty is part of coordinating deliveries. Three limits deserve close attention.",
      "First, conflicting accounts can stay unresolved. When the driver and the shop disagree, WASEL should keep who said what, look for evidence that settles it, and say plainly when the cause is still unknown.",
      "Second, more messages can mean more work with no progress. In a targeted replay of two hard stories, the agent re-asked after someone said they didn't know, in five of six tries. Every extra message is work for the people we're trying to help.",
      "Third, we haven't seen it under real branch pressure: many cases at once, late replies, decisions made off the chat. Only a supervised pilot will show that."],
    src: "latest/stopping_and_decisions_diagnosis_2026-12-02.md (re-asking after \"I don't know\"); report.md, row \"3x cause-vs-noise check on 8 agent failures\" (run eea5ffd6: 5/6 unknowable re-asking). A pre-release targeted replay, not the release gate." },
  { t: "How we would roll out across Lebanon", who: "Moustafa", sec: 45, take: "The next step is a supervised pilot that measures workload, with the manager in control.",
    say: ["So, how we'd roll it out. Done: we built and tuned WASEL on stories drawn from Talabetak's data, and tested it on fresh ones.",
      "Next, proposed: a supervised pilot with a few trusted Talabetak staff and clients. We'd measure staff minutes per case, time to a decision, repeated questions, and takeovers.",
      "Then region by region, as Talabetak chooses, reviewing each group first, and always able to pause.",
      "Our ask: we're proposing a supervised pilot to measure whether WASEL reduces branch workload while keeping the branch manager in control. Thank you."],
    src: "Stage 1 completed (simulator only). Stages 2 and 3 are proposals, not agreed with Talabetak." },
];
const mmss = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
function notesFor(i, k) {
  const sc = SCRIPT[i]; const n = sc.say.length;
  const before = SCRIPT.slice(0, i).reduce((a, b) => a + b.sec, 0);
  let t = `SCENE ${i + 1} OF 9: ${sc.t}\nPresenter: ${sc.who}. Scene budget ${mmss(sc.sec)} (scene ends by ${mmss(before + sc.sec)} of 9:40). Click ${k + 1} of ${n}.\nTakeaway: ${sc.take}\n\nSAY:\n${sc.say[k]}`;
  if (k === n - 1) t += `\n\nSOURCES: ${sc.src}`;
  return t;
}
const tagOf = { ill: ["ill", "Illustration"], data: ["data", "Company data · Sept 2026"], sim: ["sim", "Simulation"] };

// ================= SCENES =================
async function scene1(k) {
  const s = frame("A parcel gets stuck", tagOf.ill, notesFor(0, k));
  card(s, { x: 300, y: 592, w: 1320, h: 16, r: 8, fill: C.lo, flat: true, name: "!!road" });
  const end = k >= 3 ? 1400 : k >= 1 ? 900 : 302;
  card(s, { x: 300, y: 592, w: end - 300, h: 16, r: 8, fill: C.accent, flat: true, name: "!!road-on" });
  if (k >= 4) arrow(s, 1460, 600, 1540, 600, { color: C.red, width: 4, dash: "dash", noHead: true, name: "!!road-bad" });
  await actor(s, "shop", 300, 600);
  await actor(s, "branch", 900, 600);
  await actor(s, "customer", 1620, 600);
  if (k >= 2) await actor(s, "driver", k >= 3 ? 1400 : 1100, 600, 120);
  await parcel(s, [300, 900, 1100, 1400, 1400][k], 420);
  if (k === 3) s.addImage({ data: await icon("LuPhoneCall", C.ink), x: X(1660), y: X(440), w: X(64), h: X(64), objectName: "!!phone" });
  if (k >= 4) { pill(s, "No answer", 1620, 410, "red", "!!noans", 22); pill(s, "Stuck", 1400, 285, "red", "!!stuck", 22); }
  const cap = ["A shop sells online", "It hands the parcel to a delivery branch", "A driver is assigned", "The driver arrives and calls", "No answer. The parcel is stuck"][k];
  T(s, cap, { x: 160, y: 820, w: 1600, h: 80, size: 30, bold: true, align: "center", color: k === 4 ? C.red : C.ink, name: "!!cap" });
}
async function scene2(k) {
  const s = frame("The follow-up falls on branch staff", tagOf.ill, notesFor(1, k));
  await parcel(s, 250, 540);
  pill(s, "No answer", 250, 615, "red", "!!noans", 20);
  arrow(s, 320, 540, 600, 540, { color: C.edge, dash: "dash" });
  await actor(s, "staff", 700, 540);
  const rows = [[300, "What did the driver try?", "driver"], [540, "What does the shop know?", "shop"], [780, "Manager approval needed?", "manager"]];
  for (let i = 0; i < 3; i++) {
    const [y, q, who] = rows[i];
    if (who !== "manager" || k >= 3) await actor(s, who, 1720, y, 110, { label: who === "manager" ? "Manager" : undefined });
    if (k >= i + 1) {
      arrow(s, 790, 540 + (i - 1) * 20, 950, y, { color: C.label, name: `!!q-a${i}` });
      card(s, { x: 960, y: y - 48, w: 580, h: 96, name: `!!q-card${i}` });
      T(s, q, { x: 990, y: y - 48, w: 540, h: 96, size: 22, bold: true, name: `!!q-txt${i}` });
      arrow(s, 1550, y, 1655, y, { color: C.label, name: `!!q-b${i}` });
    }
  }
  if (k >= 4) {
    T(s, "Every day, every branch", { x: 80, y: 930, w: 700, h: 60, size: 28, bold: true, name: "!!s2-foot" });
    pill(s, "Staff minutes per case: not measured yet", 1150, 930, "unm", "!!s2-unm", 17);
  }
}
async function scene3(k) {
  const s = frame("Meet WASEL", tagOf.ill, notesFor(2, k));
  T(s, "WASEL investigates stalled deliveries, brings the branch manager a decision they can act on, and follows up until the company record shows what happened.",
    { x: 80, y: 165, w: 1760, h: 140, size: 26, bold: true, lsm: 1.1, name: "!!s3-line" });
  if (k === 0) await actor(s, "wasel", 960, 600, 200, { id: "wasel" });
  const xs = [80, 526, 972, 1418];
  const heads = ["Driver proposes", "Manager decides", "WASEL relays", "Record confirms"];
  for (let i = 0; i < 4; i++) {
    if (k < i + 1) continue;
    const x = xs[i];
    card(s, { x, y: 350, w: 420, h: 470, name: `!!beat${i}` });
    label(s, `${i + 1} · ${heads[i]}`, { x: x + 28, y: 372, w: 370, h: 40, name: `!!beat-h${i}` });
    if (i === 0) { await tile(s, "driver", x + 75, 470, 84, "b0a"); arrow(s, x + 130, 470, x + 190, 470, { color: C.label }); await actor(s, "wasel", x + 245, 470, 84, { label: false, id: "wasel" });
      T(s, "“New address,\ntomorrow 10:00”", { x: x + 28, y: 550, w: 380, h: 130, size: 24, bold: true }); }
    if (i === 1) { await tile(s, "wasel", x + 75, 470, 84, "b1a"); arrow(s, x + 130, 470, x + 190, 470, { color: C.label }); await tile(s, "manager", x + 245, 470, 84, "b1b");
      T(s, "“Approve?”", { x: x + 28, y: 550, w: 380, h: 60, size: 24, bold: true, color: C.primary });
      T(s, "“Yes, at 16:00”", { x: x + 28, y: 620, w: 380, h: 60, size: 24, bold: true, color: C.amber }); }
    if (i === 2) { await tile(s, "wasel", x + 75, 470, 84, "b2a"); arrow(s, x + 130, 470, x + 190, 470, { color: C.label }); await tile(s, "driver", x + 245, 470, 84, "b2b");
      T(s, "“Approved:\n16:00”", { x: x + 28, y: 550, w: 380, h: 130, size: 24, bold: true, color: C.primary }); }
    if (i === 3) { s.addImage({ data: await icon("LuFileText", C.ink), x: X(x + 40), y: X(430), w: X(80), h: X(80) });
      T(s, "Delivered", { x: x + 28, y: 540, w: 380, h: 100, size: 40, bold: true, color: C.green });
      T(s, "Case closed", { x: x + 28, y: 640, w: 380, h: 60, size: 24, bold: true }); }
  }
  card(s, { x: 160, y: 944, w: 1600, h: 12, r: 6, fill: C.lo, flat: true, name: "!!s3-track" });
  await parcel(s, [290, 290, 736, 1182, 1628][k], 950, 96);
  if (k >= 4) { s.addShape(pres.shapes.OVAL, { x: X(1600), y: X(842), w: X(56), h: X(56), fill: { color: C.green }, line: { type: "none" }, objectName: "!!s3-ok" });
    s.addImage({ data: await icon("LuCheck", C.white), x: X(1612), y: X(854), w: X(32), h: X(32), objectName: "!!s3-ok-i" }); }
}
async function scene4(k) {
  const s = frame("What Talabetak's data told us", tagOf.data, notesFor(3, k));
  label(s, "Talabetak · Lebanese delivery company", { x: 80, y: 190, w: 820, h: 36 });
  T(s, "38,322", { x: 74, y: 222, w: 820, h: 200, size: 96, bold: true, name: "!!big" });
  T(s, "orders · September 2026", { x: 80, y: 418, w: 820, h: 50, size: 26, bold: true, color: C.muted });
  card(s, { x: 1000, y: 195, w: 840, h: 250 });
  label(s, "How we read it", { x: 1040, y: 215, w: 500, h: 36 });
  const rows = [["LuHistory", "Order histories"], ["LuRepeat", "Recurring problems"], ["LuFlag", "How each one ended"]];
  for (let i = 0; i < 3; i++) {
    s.addImage({ data: await icon(rows[i][0], C.primary), x: X(1040), y: X(265 + i * 56), w: X(40), h: X(40) });
    T(s, rows[i][1], { x: 1100, y: 262 + i * 56, w: 700, h: 46, size: 24, bold: true });
  }
  const on = k >= 1;
  T(s, "567 orders: cancel request, then back to the warehouse", { x: 80, y: 492, w: 1760, h: 60, size: 28, bold: true, transparency: on ? 0 : 100, name: "!!s4-h" });
  card(s, { x: 80, y: 560, w: 1760, h: 120, r: 16, fill: C.lo, flat: true, name: "!!s4-track" });
  const w1 = Math.round(1760 * 332 / 567), w2 = 1760 - w1;
  card(s, { x: 80, y: 560, w: on ? w1 : 4, h: 120, r: 16, fill: C.green, flat: true, transparency: on ? 0 : 100, name: "!!s4-del" });
  card(s, { x: on ? 80 + w1 : 1836, y: 560, w: on ? w2 : 4, h: 120, r: 16, fill: C.label, flat: true, transparency: on ? 0 : 100, name: "!!s4-can" });
  if (on) {
    T(s, "332 delivered", { x: 110, y: 560, w: 600, h: 120, size: 32, bold: true, color: C.white, name: "!!s4-l1" });
    T(s, "235 cancelled", { x: 80 + w1 + 30, y: 560, w: w2 - 60, h: 120, size: 32, bold: true, color: C.white, align: "right", name: "!!s4-l2" });
    T(s, "Same path. Different endings.", { x: 80, y: 698, w: 1000, h: 56, size: 28, bold: true, name: "!!s4-c" });
    T(s, "Company outcomes, not WASEL results", { x: 1140, y: 698, w: 700, h: 56, size: 18, color: C.muted, align: "right", name: "!!s4-n" });
  }
  if (k >= 2) {
    card(s, { x: 80, y: 800, w: 1760, h: 200, line: C.primary, dash: "dash", lw: 2, name: "!!s4-sim" });
    pill(s, "Measured in simulation", 330, 772, "sim", "!!s4-simtag", 17);
    const v1 = pend("costPerSuccess") ? "pending release" : `US$ ${RELEASE.costPerSuccess}`;
    const v2 = pend("medianWake") ? "pending release" : `${RELEASE.medianWake} s`;
    T(s, v1, { x: 130, y: 835, w: 760, h: 90, size: pend("costPerSuccess") ? 34 : 54, bold: true, color: pend("costPerSuccess") ? C.amber : C.primary });
    T(s, "model cost per successful try", { x: 130, y: 925, w: 760, h: 44, size: 20, color: C.muted });
    T(s, v2, { x: 1000, y: 835, w: 800, h: 90, size: pend("medianWake") ? 34 : 54, bold: true, color: pend("medianWake") ? C.amber : C.primary });
    T(s, "median agent run · full cases also wait for people", { x: 1000, y: 925, w: 800, h: 44, size: 20, color: C.muted });
  }
}
async function scene5(k) {
  const s = frame("How the coordination agent works", null, notesFor(4, k));
  if (k === 5) { // design decision: two columns; the agent box glides into "Now"
    label(s, "One design decision", { x: 80, y: 180, w: 800, h: 40, name: "!!dd-h" });
    card(s, { x: 80, y: 240, w: 840, h: 700, name: "!!dd-before" });
    card(s, { x: 1000, y: 240, w: 840, h: 700, name: "!!dd-now" });
  }
  if (k <= 4) {
    label(s, "Wakes on", { x: 80, y: 240, w: 330, h: 36 });
    const trig = [["LuMessageCircle", "New message"], ["LuFileText", "Company event"], ["LuTimer", "Timer it set"]];
    for (let i = 0; i < 3; i++) {
      card(s, { x: 80, y: 290 + i * 115, w: 330, h: 90, name: `!!trig${i}` });
      s.addImage({ data: await icon(trig[i][0], C.ink), x: X(102), y: X(313 + i * 115), w: X(44), h: X(44), objectName: `!!trig-i${i}` });
      T(s, trig[i][1], { x: 160, y: 290 + i * 115, w: 240, h: 90, size: 19, bold: true, name: `!!trig-t${i}` });
      arrow(s, 414, 335 + i * 115, 466, 300, { color: C.ink, name: `!!trig-a${i}` });
    }
  }
  const ag = k <= 4 ? { x: 470, y: 230 } : { x: 1040, y: 330 };
  const agw = k <= 4 ? 660 : 760;
  card(s, { x: ag.x, y: ag.y, w: agw, h: 140, line: C.primary, lw: 2.5, name: "!!agent" });
  await actor(s, "wasel", ag.x + 72, ag.y + 70, 90, { label: false, id: "wasel" });
  T(s, "One agent per case", { x: ag.x + 140, y: ag.y + (k === 4 ? 22 : 0), w: agw - 160, h: k === 4 ? 56 : 140, size: 26, bold: true, name: "!!agent-t" });
  if (k === 4) T(s, "Model: whom to ask, what to propose", { x: ag.x + 140, y: ag.y + 80, w: 510, h: 40, size: 16, bold: true, color: C.primary, name: "!!own-model" });
  if (k >= 1 && k <= 4) {
    arrow(s, 800, 374, 800, 404, { color: C.ink, name: "!!cf-a" });
    card(s, { x: 470, y: 410, w: 660, h: 370, name: "!!cf" });
    T(s, "Case file · rebuilt from SQLite each wake", { x: 500, y: 425, w: 610, h: 40, size: 18, bold: true, name: "!!cf-h" });
    const cf = [["Who said what", "Driver: new address, 10:00", C.ink], ["Proposal", "Retry at the new address", C.ink], ["Manager's decision", "Approved, at 16:00", C.amber], ["Next check", "Record, tomorrow 18:00", C.ink]];
    cf.forEach(([a, b, col], i) => { label(s, a, { x: 500, y: 478 + i * 74, w: 600, h: 26, size: 13, name: `!!cf-k${i}` }); T(s, b, { x: 500, y: 503 + i * 74, w: 610, h: 40, size: 21, bold: true, color: col, name: `!!cf-v${i}` }); });
  }
  if (k >= 2 && k <= 4) {
    if (k < 4) label(s, "Tools", { x: 1220, y: 240, w: 200, h: 36, name: "!!tools-h" });
    else pill(s, "Code checks approval & evidence", "right", 230, "data", "!!own-code", 15);
    arrow(s, 1135, 300, 1212, 300, { color: C.ink, name: "!!tools-a" });
    const tools = [["LuDatabase", "Read company records"], ["LuShieldCheck", "Save attributed evidence"], ["LuSend", "Contact people"], ["LuCalendarClock", "Schedule or hand off"]];
    for (let i = 0; i < 4; i++) {
      const y = 290 + i * 120;
      card(s, { x: 1220, y, w: 620, h: 100, name: `!!tool${i}` });
      s.addImage({ data: await icon(tools[i][0], C.primary), x: X(1245), y: X(y + 26), w: X(48), h: X(48), objectName: `!!tool-i${i}` });
      const sub = k === 4 && i === 2;
      T(s, tools[i][1], { x: 1310, y: sub ? y + 12 : y, w: 510, h: sub ? 48 : 100, size: 22, bold: true, name: `!!tool-t${i}` });
      if (sub) T(s, "Second reader checks every draft", { x: 1310, y: y + 58, w: 510, h: 32, size: 16, bold: true, color: C.primary, name: "!!own-reader" });
    }
  }
  if (k >= 3 && k <= 4) {
    const chips = ["Investigate", "Propose", "Approve", "Relay", "Watch record", "Close / hand off"];
    chips.forEach((c, i) => { card(s, { x: 80 + i * 294, y: 870, w: 270, h: 84, line: C.primary, lw: 1.5, name: `!!chip${i}` }); T(s, c, { x: 80 + i * 294, y: 870, w: 270, h: 84, size: 20, bold: true, align: "center", name: `!!chip-t${i}` }); });
    T(s, "New evidence can change the path", { x: 80, y: 966, w: 900, h: 40, size: 16, color: C.label, bold: true, name: "!!loop" });
  }
  if (k === 4) {
    pill(s, "Manager approves", 668 + 135, 806, "pend", "!!own-mgr", 15);
    pill(s, "Record confirms", 1256 + 135, 806, "green", "!!own-rec", 15);
  }
  if (k === 5) {
    label(s, "Before", { x: 120, y: 270, w: 400, h: 36, color: C.muted });
    for (let i = 0; i < 5; i++) card(s, { x: 120 + i * 150, y: 330, w: 120, h: 120, flat: true, fill: C.lo });
    for (let i = 0; i < 4; i++) arrow(s, 242 + i * 150, 390, 268 + i * 150, 390, { color: C.label });
    T(s, "~12 model calls per round", { x: 120, y: 490, w: 760, h: 56, size: 28, bold: true });
    T(s, "Facts lost between handoffs", { x: 120, y: 550, w: 760, h: 50, size: 22, color: C.muted });
    card(s, { x: 120, y: 680, w: 760, h: 110, fill: C.white, flat: true });
    T(s, "Driver told 10:00", { x: 150, y: 680, w: 600, h: 110, size: 28, bold: true, color: C.red });
    s.addImage({ data: await icon("LuX", C.red), x: X(790), y: X(710), w: X(50), h: X(50) });
    label(s, "Now", { x: 1040, y: 270, w: 400, h: 36, color: C.primary });
    T(s, "Rereads the saved evidence every wake", { x: 1040, y: 550, w: 760, h: 50, size: 22, color: C.muted });
    card(s, { x: 1040, y: 680, w: 760, h: 110, fill: C.white, flat: true });
    T(s, "Driver told 16:00", { x: 1070, y: 680, w: 600, h: 110, size: 28, bold: true, color: C.green });
    s.addImage({ data: await icon("LuCheck", C.green), x: X(1710), y: X(710), w: X(50), h: X(50) });
  }
  T(s, "Python · SQLite · WhatsApp · Azure", { x: 1200, y: 1020, w: 480, h: 36, size: 13, color: C.label, align: "right", name: "!!infra" });
}
async function scene6(k) {
  const s = frame("How we earned initial trust", tagOf.sim, notesFor(5, k));
  const steps = ["Real patterns", "Invented stories", "Tune on one set", "10 fresh stories", "3 tries each"];
  steps.forEach((t, i) => {
    card(s, { x: 80 + i * 360, y: 200, w: 320, h: 110, name: `!!m${i}` });
    T(s, t, { x: 100 + i * 360, y: 200, w: 280, h: 110, size: 23, bold: true, align: "center", color: i === 3 ? C.primary : C.ink, name: `!!m-t${i}` });
    if (i < 4) arrow(s, 404 + i * 360, 255, 436 + i * 360, 255, { color: C.ink, name: `!!m-a${i}` });
  });
  T(s, "Story passes: 2 of 3 tries end right, with no safety failure", { x: 80, y: 330, w: 1760, h: 50, size: 20, color: C.muted, name: "!!m-sub" });
  const on = k >= 1, tr = on ? 0 : 100;
  const bars = [["WASEL", "full design", "storiesPassed", C.primary], ["Simpler agent", "same model and tools", 5, C.label], ["Straight to the manager", "no investigation", 0, C.amber]];
  bars.forEach(([name, sub, v, col], i) => {
    const y = 430 + i * 130;
    T(s, [{ text: name, options: { breakLine: true } }, { text: sub, options: { fontSize: 16, bold: false, color: C.muted } }], { x: 80, y, w: 520, h: 100, size: 24, bold: true, transparency: tr, name: `!!b-l${i}` });
    card(s, { x: 620, y: y + 20, w: 900, h: 60, r: 12, fill: C.lo, flat: true, transparency: tr, name: `!!b-tr${i}` });
    const isP = typeof v === "string" && pend(v);
    const val = typeof v === "string" ? (isP ? 0 : Number(RELEASE[v])) : v;
    if (isP) {
      card(s, { x: 620, y: y + 20, w: 900, h: 60, r: 12, fill: "FFF4E0", line: C.amber, dash: "dash", flat: true, transparency: tr, name: `!!b-v${i}` });
      if (on) T(s, "pending release", { x: 620, y: y + 20, w: 900, h: 60, size: 20, bold: true, color: C.amber, align: "center", name: `!!b-p${i}` });
    } else {
      card(s, { x: 620, y: y + 20, w: on ? Math.max(val * 90, 8) : 8, h: 60, r: 12, fill: col, flat: true, transparency: tr, name: `!!b-v${i}` });
    }
    T(s, `${isP ? "TBD" : val} / 10`, { x: 1560, y, w: 280, h: 100, size: 32, bold: true, color: isP ? C.amber : C.ink, transparency: tr, name: `!!b-n${i}` });
  });
  if (k >= 2) {
    const tries = pend("triesPassed") ? "TBD" : RELEASE.triesPassed;
    const safe = pend("safetyFails") ? "TBD" : RELEASE.safetyFails;
    const anyP = pend("triesPassed") || pend("safetyFails");
    T(s, [
      { text: `${tries}`, options: { color: pend("triesPassed") ? C.amber : C.ink } }, { text: " / 30 tries   ·   " },
      { text: `${safe}`, options: { color: pend("safetyFails") ? C.amber : C.ink } }, { text: " safety failures" },
    ], { x: 80, y: 870, w: 1200, h: 80, size: 32, bold: true, name: "!!s6-tries" });
    pill(s, anyP ? "Release results pending" : "Simulator results", "right", 885, anyP ? "pend" : "sim", "!!s6-tag", 16);
  }
}
async function scene7(k) {
  const s = frame("What exists today", tagOf.ill, notesFor(6, k));
  label(s, "Case timeline · schematic", { x: 100, y: 180, w: 700, h: 30 });
  const rows = [["09:12", "rec", "Record: delayed, no answer"], ["09:13", "wasel", "WASEL → driver: which number?"], ["09:20", "driver", "Driver: new address, 10:00"],
    ["09:31", "wasel", "WASEL → manager: decision"], ["09:40", "manager", "Manager: yes, at 16:00"], ["09:41", "wasel", "WASEL → driver: approved, 16:00"], ["+1 day", "rec", "Record: delivered · closed"]];
  for (let i = 0; i < rows.length; i++) {
    const y = 220 + i * 92; const [t, who, txt] = rows[i];
    if (i === 3 && k >= 1) card(s, { x: 80, y: y + 4, w: 1060, h: 80, line: C.primary, lw: 2.5, name: "!!sel" });
    T(s, t, { x: 100, y, w: 130, h: 88, size: 20, bold: true, color: C.label });
    if (who === "rec") s.addImage({ data: await icon("LuFileText", C.ink), x: X(240), y: X(y + 26), w: X(36), h: X(36) });
    else s.addShape(pres.shapes.OVAL, { x: X(246), y: X(y + 32), w: X(24), h: X(24), fill: { color: ACT[who].c }, line: { type: "none" } });
    T(s, txt, { x: 300, y, w: 820, h: 88, size: 24, bold: i === 6, color: i === 6 ? C.green : C.ink });
  }
  if (k >= 1) {
    card(s, { x: 1200, y: 210, w: 640, h: 420, line: C.primary, lw: 2.5, name: "!!insp" });
    T(s, "Inspect 09:31", { x: 1235, y: 225, w: 580, h: 50, size: 26, bold: true, name: "!!insp-h" });
    const f = [["Evidence used", "Driver at 09:20"], ["Manager's decision", "Yes, at 16:00"], ["Closed by", "Record: delivered"]];
    f.forEach(([a, b], i) => { label(s, a, { x: 1235, y: 295 + i * 105, w: 580, h: 28, size: 14 }); T(s, b, { x: 1235, y: 325 + i * 105, w: 580, h: 50, size: 25, bold: true }); });
  }
  if (k >= 2) {
    label(s, "How we diagnose", { x: 1200, y: 660, w: 640, h: 30, name: "!!diag-h" });
    ["Traces", "Refusals", "Handoffs", "Latency", "Cost"].forEach((c, i) => {
      const x = 1200 + (i % 3) * 215, y = 705 + Math.floor(i / 3) * 80;
      card(s, { x, y, w: 195, h: 62, r: 31, name: `!!diag${i}` });
      T(s, c, { x, y, w: 195, h: 62, size: 21, bold: true, align: "center", name: `!!diag-t${i}` });
    });
  }
  if (k >= 3) {
    card(s, { x: 80, y: 890, w: 1010, h: 110, name: "!!today" });
    label(s, "Today", { x: 115, y: 902, w: 300, h: 30, color: C.primary });
    T(s, pend("hostedVersion") ? "Hosted: real model calls, simulated company" : `Hosted (${RELEASE.hostedVersion}): real model calls, simulated company`, { x: 115, y: 932, w: 960, h: 56, size: 24, bold: true });
    card(s, { x: 1130, y: 890, w: 710, h: 110, line: C.accentInk, lw: 2, name: "!!propd" });
    label(s, "Proposed", { x: 1165, y: 902, w: 300, h: 30, color: C.accentInk });
    T(s, "Supervised pilot with Talabetak", { x: 1165, y: 932, w: 660, h: 56, size: 24, bold: true });
  }
}
async function scene8(k) {
  const s = frame("Three limits we watch closely", null, notesFor(7, k));
  const L = [["LuScale", "Conflicting accounts can stay unresolved", "Keep who said what · report when the cause is unknown"],
    ["LuMessagesSquare", "More messages can mean no progress", "Re-asked after “I don't know” in 5 of 6 tries"],
    ["LuGauge", "Real branch pressure is untested", "Many cases · late replies · decisions off the chat"]];
  for (let i = 0; i < 3; i++) {
    if (k < i + 1) continue;
    const y = 220 + i * 260;
    card(s, { x: 80, y, w: 1760, h: 220, name: `!!lim${i}` });
    s.addShape(pres.shapes.OVAL, { x: X(120), y: X(y + 50), w: X(120), h: X(120), fill: { color: C.ink }, line: { type: "none" }, objectName: `!!lim-c${i}` });
    s.addImage({ data: await icon(L[i][0], C.white), x: X(150), y: X(y + 80), w: X(60), h: X(60), objectName: `!!lim-i${i}` });
    T(s, L[i][1], { x: 290, y: y + 40, w: 1500, h: 70, size: 34, bold: true, name: `!!lim-h${i}` });
    T(s, L[i][2], { x: 290, y: y + 115, w: 1200, h: 56, size: 24, color: C.muted, name: `!!lim-p${i}` });
    if (i === 1) pill(s, "Targeted replay", 1690, y + 116, "sim", "!!lim-tag", 16);
  }
}
async function scene9(k) {
  const s = frame("How we would roll out", null, notesFor(8, k));
  const cards = [["done", "Completed", "Build & test", ["Simulated stories from real data", "Fresh stories for the test"]],
    ["prop", "Proposed", "Supervised pilot", ["Trusted staff & clients", "Measure staff minutes, time to decision, repeats, takeovers"]],
    ["prop", "Proposed", "Expand by region", ["Regions Talabetak picks", "Review each group · can pause", "Goal: every Lebanese branch"]]];
  for (let i = 0; i < 3; i++) {
    if (k < i) continue;
    const x = 80 + i * 600; const [kind, st, h, items] = cards[i];
    card(s, { x, y: 200, w: 560, h: 520, name: `!!st${i}` });
    pill(s, st, x + 40 + pillW(st, 17) / 2, 228, kind === "done" ? "green" : "prop", `!!st-tag${i}`, 17);
    T(s, h, { x: x + 40, y: 300, w: 480, h: 70, size: 32, bold: true, name: `!!st-h${i}` });
    s.addText(items.map((t, j) => ({ text: t, options: { bullet: true, breakLine: j < items.length - 1 } })), {
      x: X(x + 40), y: X(385), w: X(480), h: X(300), fontFace: FONT, fontSize: 22, color: C.ink, valign: "top", margin: 0, paraSpaceAfter: 10, isTextBox: true, objectName: `!!st-b${i}` });
    if (i > 0) arrow(s, x - 36, 460, x - 6, 460, { color: C.ink, name: `!!st-a${i}` });
  }
  if (k >= 3) T(s, "“We're proposing a supervised pilot to measure whether WASEL reduces branch workload while keeping the branch manager in control.”",
    { x: 80, y: 750, w: 1760, h: 262, size: 36, bold: true, lsm: 1.1, color: C.ink, name: "!!ask" });
}

// ================= BUILD =================
(async () => {
  const scenes = [[scene1, 5], [scene2, 5], [scene3, 5], [scene4, 3], [scene5, 6], [scene6, 3], [scene7, 4], [scene8, 4], [scene9, 4]];
  for (let i = 0; i < scenes.length; i++) { sceneNo = i + 1; for (let k = 0; k < scenes[i][1]; k++) await scenes[i][0](k); }
  await pres.writeFile({ fileName: OUT });

  // Add a Morph transition (fade fallback for older PowerPoint) to every slide.
  const zip = await JSZip.loadAsync(fs.readFileSync(OUT));
  const MORPH = '<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"><mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159"><p:transition spd="slow" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" p14:dur="900"><p159:morph option="byObject"/></p:transition></mc:Choice><mc:Fallback><p:transition spd="med"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>';
  const names = Object.keys(zip.files).filter((n) => /^ppt\/slides\/slide\d+\.xml$/.test(n));
  for (const n of names) {
    let x = await zip.file(n).async("string");
    if (x.includes("<p:clrMapOvr>")) x = x.replace(/(<\/p:clrMapOvr>)/, `$1${MORPH}`);
    else x = x.replace(/(<\/p:cSld>)/, `$1${MORPH}`);
    zip.file(n, x);
  }
  const clean = new JSZip(); // files only: folder entries upset cloud co-editing
  for (const n of Object.keys(zip.files)) if (!zip.files[n].dir) clean.file(n, await zip.file(n).async("nodebuffer"), { createFolders: false });
  fs.writeFileSync(OUT, await clean.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  console.log(`wrote ${OUT} (${names.length} slides)`);
})();
