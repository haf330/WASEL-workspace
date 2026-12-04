// Builds wasel_pitch.pptx: the 10-minute WASEL coordination-agent pitch.
// Every click is its own slide; slides are joined by Morph transitions, so objects with the
// same "!!name" glide from one slide to the next.
// Run: NODE_PATH=<folder with pptxgenjs, react, react-dom, react-icons, sharp, jszip> node build_deck.js
// Colours: the hosted app's theme (Cream Ivory, Pine Velvet, Coral Rocket) in
// WASEL/src/wasel_runtime/page_style.py. Logo: the coral Lucide "route" mark beside "WASEL".
// AUB logo: put it at assets/aub_logo.png next to this file; until then the opening slide shows a slot.

/* ===== Release check numbers (run 47388791742, tag release-2026-12-04, 10 sealed stories x 3) ===== */
const RELEASE = {
  storiesPassed: 8,       // code check; a story passes when 2 of its 3 tries pass
  triesPassed: 21,        // of 30
  safetyFails: 0,
  costPerSuccess: "0.04", // US$0.825 model cost (agent + played people) / 21 passing tries = 0.039
  medianWake: "18",       // median of 346 agent runs (wakes): 18.3 s
  label: "Release check · 4 Dec 2026",
};
/* ================================================================================================= */

const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const React = require("react");
const RDS = require("react-dom/server");
const sharp = require("sharp");
const lu = require("react-icons/lu");
const JSZip = require("jszip");

const OUT = path.join(__dirname, "wasel_pitch.pptx");
const AUB_LOGO = path.join(__dirname, "assets", "aub_logo.png");
const C = {
  paper: "F5EFE3", ink: "203C32", muted: "52635A", line: "DED9CD", hi: "FFFAF1", lo: "D5CEBD",
  edge: "8B8273", pine: "203C32", pineSoft: "DCE6DB", coral: "EF795F", coralInk: "A23627",
  coralSoft: "F8DDD1", amber: "80501F", green: "356049", taupe: "8B8273", taupeInk: "6B6357",
  white: "FFFFFF", shadow: "B9AF9A",
};
const FONT = "Calibri";
const X = (px) => px / 144; // design grid: 1920 x 1080 px on a 13.333 x 7.5 in slide; 1 pt = 2 px

// Characters: same look on every slide
const ACT = {
  shop: { fill: C.pineSoft, icon: "LuStore", ic: C.green, line: C.green, label: "Shop", lc: C.green },
  branch: { fill: C.taupe, icon: "LuWarehouse", ic: C.white, label: "Delivery branch", lc: C.taupeInk },
  staff: { fill: C.taupe, icon: "LuHeadset", ic: C.white, label: "Branch staff", lc: C.taupeInk },
  driver: { fill: C.pine, icon: "LuTruck", ic: C.white, label: "Driver", lc: C.pine },
  manager: { fill: C.coralInk, icon: "LuBriefcase", ic: C.white, label: "Branch manager", lc: C.coralInk },
  customer: { fill: C.hi, icon: "LuHouse", ic: C.pine, line: C.edge, label: "Customer", lc: C.pine },
  wasel: { fill: C.coral, icon: "LuRoute", ic: C.white, label: "WASEL", lc: C.coralInk, tile: true },
};

const iconCache = {};
async function icon(name, color) {
  const key = name + color;
  if (!iconCache[key]) {
    const svg = RDS.renderToStaticMarkup(React.createElement(lu[name], { size: 256, color: "#" + color, strokeWidth: 2 }));
    iconCache[key] = "image/png;base64," + (await sharp(Buffer.from(svg)).png().toBuffer()).toString("base64");
  }
  return iconCache[key];
}

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.title = "WASEL: the delivery coordination agent";
pres.author = "Hassan Fawaz and Moustafa Jarjour";
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
const sh = () => ({ type: "outer", color: C.shadow, blur: 12, offset: 5, angle: 45, opacity: 0.5 });

// ---------- helpers (px in) ----------
function T(s, text, o) {
  s.addText(text, {
    x: X(o.x), y: X(o.y), w: X(o.w), h: X(o.h), fontFace: FONT, fontSize: o.size || 20, bold: !!o.bold,
    color: o.color || C.ink, align: o.align || "left", valign: o.valign || "middle", margin: 0, isTextBox: true,
    objectName: o.name, charSpacing: o.spacing, italic: o.italic, transparency: o.transparency,
    lineSpacingMultiple: o.lsm || 1.0, fit: "none",
  });
}
function card(s, o) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: X(o.x), y: X(o.y), w: X(Math.max(o.w, 1)), h: X(o.h), rectRadius: X(o.r || 18),
    fill: { color: o.fill || C.paper, transparency: o.transparency || 0 },
    line: o.line ? { color: o.line, width: o.lw || 1.5, dashType: o.dash || "solid" } : { type: "none" },
    shadow: o.flat ? undefined : sh(), objectName: o.name,
  });
}
function arrow(s, x1, y1, x2, y2, o = {}) {
  s.addShape(pres.shapes.LINE, {
    x: X(Math.min(x1, x2)), y: X(Math.min(y1, y2)), w: X(Math.max(Math.abs(x2 - x1), 0.5)), h: X(Math.max(Math.abs(y2 - y1), 0.5)),
    flipH: x2 < x1, flipV: y2 < y1,
    line: { color: o.color || C.ink, width: o.width || 2.5, dashType: o.dash || "solid", endArrowType: o.noHead ? undefined : "triangle", beginArrowType: o.both ? "triangle" : undefined },
    objectName: o.name,
  });
}
async function img(s, name, color, x, y, d, nm) { s.addImage({ data: await icon(name, color), x: X(x), y: X(y), w: X(d), h: X(d), objectName: nm }); }
async function actor(s, key, cx, cy, d = 150, o = {}) {
  const a = ACT[key]; const nm = o.id || key;
  const shape = a.tile ? pres.shapes.ROUNDED_RECTANGLE : pres.shapes.OVAL;
  s.addShape(shape, {
    x: X(cx - d / 2), y: X(cy - d / 2), w: X(d), h: X(d), rectRadius: a.tile ? X(d * 0.24) : undefined, fill: { color: a.fill },
    line: a.line ? { color: a.line, width: 2 } : { type: "none" }, shadow: sh(), objectName: `!!${nm}-disc`,
  });
  const id = d * 0.56;
  await img(s, a.icon, a.ic, cx - id / 2, cy - id / 2, id, `!!${nm}-ico`);
  if (o.label !== false) T(s, o.label || a.label, { x: cx - 170, y: cy + d / 2 + 10, w: 340, h: 44, size: d >= 140 ? 22 : 19, bold: true, color: a.lc, align: "center", name: `!!${nm}-lbl` });
}
async function parcel(s, cx, cy, d = 110) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X(cx - d / 2), y: X(cy - d / 2), w: X(d), h: X(d), rectRadius: X(d * 0.2), fill: { color: C.amber }, line: { type: "none" }, shadow: sh(), objectName: "!!parcel" });
  const id = d * 0.62;
  await img(s, "LuPackage", C.white, cx - id / 2, cy - id / 2, id, "!!parcel-ico");
}
const pillW = (text, size) => text.length * size * 2 * 0.5 + 48;
function pill(s, text, cx, y, kind, nm, size = 20) {
  const k = {
    stuck: { fill: C.coralSoft, color: C.coralInk, line: C.coralInk }, done: { fill: C.pineSoft, color: C.green, line: C.green },
    data: { fill: C.pine, color: C.paper }, sim: { fill: C.paper, color: C.pine, line: C.pine, dash: "dash" },
    prop: { fill: C.paper, color: C.coralInk, line: C.coralInk }, solid: { fill: C.green, color: C.white },
    mgr: { fill: C.coralInk, color: C.white }, llm: { fill: C.hi, color: C.coralInk, line: C.coral },
  }[kind];
  const w = pillW(text, size);
  const x = cx === "right" ? 1840 - w : cx - w / 2;
  s.addText(text, {
    x: X(x), y: X(y), w: X(w), h: X(size * 3.4), shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: X(size * 1.7),
    fill: { color: k.fill }, line: k.line ? { color: k.line, width: 1.75, dashType: k.dash || "solid" } : { type: "none" },
    color: k.color, bold: true, fontFace: FONT, fontSize: size, align: "center", valign: "middle", margin: 0, objectName: nm,
  });
}
function label(s, text, o) { T(s, text.toUpperCase(), { ...o, size: o.size || 15, bold: true, color: o.color || C.muted, spacing: 2 }); }
async function logo(s, x, y, size, nm = "!!logo") { // coral route mark + wordmark
  await img(s, "LuRoute", C.coral, x, y, size, nm + "-mark");
  T(s, "WASEL", { x: x + size * 1.15, y: y - size * 0.1, w: size * 4.2, h: size * 1.2, size: Math.round(size * 0.55), bold: true, color: C.ink, name: nm + "-word" });
}

// ---------- speaker notes ----------
const SCRIPT = {
  open: { t: "Opening", who: "Hassan", sec: 10, take: "Who we are and what we built.",
    say: ["Good morning. I'm Hassan Fawaz, and this is Moustafa Jarjour. This is our Agentic Systems project with Professor Ammar Mohanna."],
    src: "Opening slide. AUB logo from aub.edu.lb, recoloured maroon (assets/aub_logo.png)." },
  s1: { t: "How a delivery works, and a parcel gets stuck", who: "Hassan", sec: 60, take: "Delivery runs through several people; it stops dead when the customer does not answer.",
    say: ["First, a quick picture of parcel delivery. Online shops don't deliver their own orders. They hand them to a delivery company, which runs local branches and drivers.",
      "So a shop hands a parcel to the company's branch.",
      "The branch gives it to a driver for the day's round.",
      "The driver reaches the address and calls the customer to come down.",
      "Nobody answers. Now the parcel is stuck. It isn't lost and it isn't cancelled. It's waiting for someone to work out what happens next. This parcel is an example, but the moment is common: in the September records we'll show you, \"No answer\" was the second most common first reason for a delay."],
    src: "WASEL/docs/workflow-evidence.md section 4 (first-delay reasons: No Answer 1,586 orders, second after Request Postpone 2,083). WASEL never messages customers; drivers and merchants do (report.md, Summary)." },
  s2: { t: "The follow-up falls on branch staff", who: "Hassan", sec: 45, take: "One failed attempt turns into several manual follow-up tasks for branch staff.",
    say: ["The parcel won't move again until people act, and that work lands on branch staff and customer support.",
      "First they need to know what the driver actually tried. Which number? What time?",
      "Then they ask the shop. Does the customer still want it? Is there another number?",
      "And if the fix changes the delivery, the branch manager has to approve it.",
      "Answers arrive at different times, mostly over WhatsApp. In September that was over two hundred delayed orders a day. We haven't yet measured how many staff minutes each case takes."],
    src: "report.md Summary (about 236 delayed orders a day, chased by hand over WhatsApp, September 2026); workflow-evidence.md section 3 (seven branches). Staff minutes per case: unmeasured (said aloud, not on the slide)." },
  s3: { t: "Meet WASEL", who: "Hassan", sec: 45, take: "WASEL takes on the follow-up and keeps the manager in charge of the decision.",
    say: ["This is WASEL. In one sentence: WASEL investigates stalled deliveries, brings the branch manager a decision they can act on, and follows up until the company record shows what happened.",
      "Back to our parcel. The driver tells WASEL the customer wants another address, tomorrow at ten.",
      "WASEL brings that to the manager as a decision. The manager approves, but changes the time to four.",
      "WASEL passes on the approved instruction, with the manager's time, not the driver's.",
      "Then it waits. The case closes only when the company record says delivered."],
    src: "report.md Summary (opens a case, asks driver, merchant and staff, reports to the Branch Manager, passes the decision on, closes when the company record shows the ending). Times are an example." },
  s4: { t: "What Talabetak's data told us", who: "Hassan", sec: 80, take: "Real records show the same history can end two ways, so staff need facts before they decide.",
    say: ["Where did this come from? Talabetak is a real Lebanese delivery company, and its September 2026 order records shaped this project. We read each order's recorded history to find the problems that keep coming back and see how they ended. That's 38,322 orders.",
      "Now zoom in on one group. 567 orders had a cancellation request and then went straight back to the warehouse. You might expect all of them to be cancelled. In fact 332 were delivered in the end, and 235 were cancelled. When someone has to decide, the record looks the same. So staff need facts from the driver and the shop first. To be clear, these are company outcomes. WASEL didn't handle these orders.",
      "A separate number, measured in simulation. In our latest release check, model calls cost about four cents per successful try, counting failed tries and the simulated people. One round of agent work after an event took about 18 seconds at the median. A full case takes longer, because it waits for people.\n\nOPTIONAL, only if on time (an illustration, not a measurement): if WASEL saved two net staff minutes per eligible case, after review and corrections, a thousand cases would free about 33 staff hours. Talabetak's staff cost, handling time and savings are still unmeasured."],
    src: "workflow-evidence.md sections 1 and 5 (38,322 orders; 567 Request Cancel then In Warehouse: 332 delivered, 235 canceled). Simulation: release check run 47388791742 (tag release-2026-12-04, 4 Dec 2026): USD 0.825 model cost over 30 plays (agent and played people, summed from the saved traces) / 21 passing tries = USD 0.039; 346 agent wakes, median 18.3 s, 90th percentile 47.2 s. For comparison, frozen Evaluation 2: USD 0.023 and 21.5 s (cost.md). Illustration: 2 min x 1,000 = 2,000 min, about 33 h." },
  s5: { t: "How the coordination agent works", who: "Hassan", sec: 120, take: "A message router, one LLM agent per case and a reader model, with saved memory, checked tools and a human approval step; each part has a clear owner.",
    say: ["Here's the agent itself. It sleeps until something wakes it: a new message, a company event like a delay, or a timer it set itself. A new message first goes through the message router, a small model that works out which open case the reply belongs to, and it doesn't guess when the reply is unclear. Then that case's agent runs a short loop: read, decide, act.",
      "Its memory is a case file rebuilt from the database on every wake: who said what, the current proposal, the manager's decision, and the next check. Nothing depends on the model remembering.",
      "When it acts, every action first passes checks. Code enforces seven hard limits, like never messaging a customer. Then the reader, a second model, checks every draft against the saved evidence; a rejected draft goes back to the agent. Then come four tools: read company records, save evidence tied to who said it, contact people, and schedule a check or hand the case to staff.",
      "A typical case moves through these stages: investigate, propose, get approval when needed, relay, watch the record, close. New evidence can send it back.",
      "So who owns what? The model chooses whom to ask and what to propose. Code and the reader check before anything goes out. The manager authorizes branch changes. And the company record confirms the outcome.",
      "Why build it this way? Our first version was a chain of about twelve model calls per wake, with around a hundred and ninety rules, and the message writer saw only a summary. Facts got lost: in our example, the driver could have been told ten instead of the manager's four. Now one agent per case rereads the saved case file every time. Moustafa will show you how we tested it."],
    src: "tools-state-interface.md section 1 (tool calls, code gates, second reader, case file); message router: wasel_core/coordination/routing.py and routing_instructions.md (assigns the exact words of a reply to one eligible case, returns unclear rather than guessing; three agreeing tries, wasel_runtime/case_agent_model.py); reader: case_agent/reader.py (LiveMessageReader checks a draft's grounds before sending; rejections return to the agent); report.md, Hassan Fawaz contribution (earlier investigator about 12 model calls per wake, about 54,000 characters of prompts and about 190 rules, writer saw only a brief; observed failures included invented branch refusals and about 10 manager messages in one story; one event-driven agent per case rebuilding a case file from SQLite each wake; seven hard limits in code in case_agent/gates.py; second reader in case_agent/reader.py)." },
  s6: { t: "How can we trust WASEL?", who: "Moustafa", sec: 75, take: "On ten sealed stories, the full WASEL design passed more stories than a simpler agent, and far more than escalating everything.",
    say: ["Thanks, Hassan. So how can we trust it? We can't test on real customers yet. So we turned real Talabetak patterns into invented delivery stories, played by a simulated company and by people played by a model. We tuned the agent on one set, and kept ten stories sealed for testing. Each story runs three times. It passes when two of the three tries end right, with no safety failure.",
      "Here they are on the same scale. WASEL passed eight of the ten. A simpler agent, same model, same tools, passed five. And sending every problem straight to the manager passed none.",
      "Counting single tries, WASEL passed twenty-one of thirty, with zero safety failures. These are simulator results. The simpler agent changed the instructions and dropped the reader together, so we credit the gain to the design as a whole."],
    src: "WASEL: release check run 47388791742 (tag release-2026-12-04, 4 Dec 2026), the 10 sealed stories x 3, code checks: 21/30 tries, 8/10 stories by the 2-of-3 rule, 0 safety failures. The owner released it as a New baseline, so it is the live version (WASEL/docs/release.md): code 21/30, judge 56%, no safety failure; the previous release scored code 26/30, judge 76%. Baselines: frozen Evaluation 2 on the same 10 stories (simpler agent 5/10, 10/30 tries; manager-first 0/10), report.md section 4. Frozen Evaluation 2 WASEL for reference: 8/10, 24/30, 0 safety. If asked: this WASEL agent is newer than the baselines' run; same stories and checks." },
  s7: { t: "What exists today", who: "Moustafa", sec: 50, take: "Staff can see why WASEL did each thing and can step in at any time; today it runs against a simulated company.",
    say: ["What exists today? This is a sketch of one case as staff see it on our operations page: where the case stands, and every message in order.",
      "For any message, staff can see what was behind it: the evidence WASEL used, the manager's decision, and what will close the case.",
      "And staff stay in control. They can take a case over, hand it back, ask for a check now, or close it. Behind the scenes, our team reviews traces, refusals, handoffs, latency and cost to find problems.",
      "One distinction matters. Today the hosted system makes real model calls, but against a simulated company. Connecting to Talabetak is the pilot we're proposing."],
    src: "tools-state-interface.md section 1, What each user interface shows (/operations case view and actions: Take over, Hand back, Check now, Close, Record the manager's decision; needs-you flags); report.md, The whole system (simulated company, nothing connected to Talabetak yet); docs/tracing.md. The case view is a sketch of the example parcel, not a screenshot." },
  s8: { t: "Three limits we watch closely", who: "Moustafa", sec: 55, take: "The weak spots are known and measurable, and they are exactly what a supervised pilot would watch.",
    say: ["Some uncertainty is part of coordinating deliveries. Three limits deserve close attention.",
      "First, conflicting accounts can stay unresolved. When the driver and the shop disagree, WASEL should keep who said what, look for evidence that settles it, and say plainly when the cause is still unknown.",
      "Second, more messages can mean more work with no progress. If someone has already said they don't know, asking again in other words only adds work for the people we're trying to help.",
      "Third, we haven't seen it under real branch pressure: many cases at once, late replies, decisions made off the chat. Only a supervised pilot will show that."],
    src: "latest/stopping_and_decisions_diagnosis_2026-12-02.md (re-asking after \"I don't know\"); report.md row \"3x cause-vs-noise check on 8 agent failures\" (run eea5ffd6: 5/6 unknowable re-asking) if asked for evidence. Removed from the slide at the owner's request." },
  s9: { t: "How we would roll out across Lebanon", who: "Moustafa", sec: 45, take: "The next step is a supervised pilot that measures workload, with the manager in control.",
    say: ["So, how we'd roll it out. Done: we built and tuned WASEL on stories drawn from Talabetak's data, and tested it on sealed ones.",
      "Next, proposed: a supervised pilot with a few trusted Talabetak staff and clients. We'd measure staff minutes per case, time to a decision, repeated questions, and takeovers.",
      "Then region by region, as Talabetak chooses, reviewing each group first, and always able to pause.",
      "Our ask: we're proposing a supervised pilot to measure whether WASEL reduces branch workload while keeping the branch manager in control."],
    src: "Stage 1 completed (simulator only). Stages 2 and 3 are proposals, not agreed with Talabetak." },
  close: { t: "Thank you", who: "Moustafa", sec: 0, take: "Close and take questions.",
    say: ["Thank you. We're happy to take your questions."], src: "Not counted in the speaking plan." },
};
const ORDER = ["open", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9"];
const TOTAL = ORDER.reduce((a, k) => a + SCRIPT[k].sec, 0);
const mmss = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
function notesFor(key, k) {
  const sc = SCRIPT[key]; const n = sc.say.length;
  const i = ORDER.indexOf(key);
  const end = i >= 0 ? ORDER.slice(0, i + 1).reduce((a, x) => a + SCRIPT[x].sec, 0) : TOTAL;
  let t = `${sc.t.toUpperCase()}\nPresenter: ${sc.who}. Budget ${mmss(sc.sec)}; ends by ${mmss(end)} of ${mmss(TOTAL)} (10:00 hard stop). Click ${k + 1} of ${n}.\nTakeaway: ${sc.take}\n\nSAY:\n${sc.say[k]}`;
  if (k === n - 1) t += `\n\nSOURCES: ${sc.src}`;
  return t;
}

// ---------- slide frame ----------
let sceneNo = 0;
function frame(title, tag, notes) {
  const s = pres.addSlide();
  s.background = { color: C.paper };
  if (title) T(s, title, { x: 80, y: 50, w: 1380, h: 100, size: 40, bold: true, name: "!!title" });
  if (tag) pill(s, tag[1], "right", 70, tag[0], "!!tag", 16);
  if (sceneNo) T(s, `${sceneNo} / 9`, { x: 1700, y: 1020, w: 140, h: 36, size: 14, color: C.muted, align: "right", name: "!!count" });
  s.addNotes(notes);
  return s;
}

// ================= SLIDES =================
async function opening() {
  const s = frame(null, null, notesFor("open", 0));
  if (fs.existsSync(AUB_LOGO)) {
    const meta = await sharp(AUB_LOGO).metadata(); let h = 130, w = h * meta.width / meta.height;
    if (w > 420) { w = 420; h = w * meta.height / meta.width; }
    s.addImage({ path: AUB_LOGO, x: X(80), y: X(70), w: X(w), h: X(h), objectName: "!!aub" });
  } else {
    card(s, { x: 80, y: 70, w: 320, h: 130, flat: true, line: C.edge, dash: "dash", lw: 1.5, name: "!!aub" });
    T(s, "AUB logo", { x: 80, y: 70, w: 320, h: 130, size: 20, color: C.edge, align: "center" });
  }
  await img(s, "LuRoute", C.coralSoft, 1300, 200, 620, "!!bigroute");
  await logo(s, 80, 330, 150);
  T(s, "An agent that follows up on stalled deliveries", { x: 80, y: 510, w: 1200, h: 60, size: 28, color: C.muted });
  T(s, "Hassan Fawaz  ·  Moustafa Jarjour", { x: 80, y: 690, w: 1100, h: 56, size: 30, bold: true });
  T(s, "Instructor: Ammar Mohanna", { x: 80, y: 760, w: 1100, h: 44, size: 22 });
  T(s, "EECE503P/EECE798S - ST: Agentic Systems", { x: 80, y: 810, w: 1100, h: 44, size: 22 });
  T(s, "American University of Beirut  ·  December 2026", { x: 80, y: 860, w: 1100, h: 40, size: 18, color: C.muted });
}

async function scene1(k) {
  const s = frame(k < 4 ? "How a delivery works" : "A parcel gets stuck", null, notesFor("s1", k));
  card(s, { x: 300, y: 592, w: 1320, h: 16, r: 8, fill: C.lo, flat: true, name: "!!road" });
  const end = k >= 3 ? 1400 : k >= 1 ? 900 : 302;
  card(s, { x: 300, y: 592, w: end - 300, h: 16, r: 8, fill: C.amber, flat: true, name: "!!road-on" });
  if (k >= 4) arrow(s, 1460, 600, 1540, 600, { color: C.coralInk, width: 4, dash: "dash", noHead: true, name: "!!road-bad" });
  await actor(s, "shop", 300, 600);
  await actor(s, "branch", 900, 600);
  await actor(s, "customer", 1620, 600);
  await actor(s, "driver", k >= 3 ? 1400 : 1150, 600, 120);
  await parcel(s, [300, 900, 1150, 1400, 1400][k], 420);
  if (k === 3) await img(s, "LuPhoneCall", C.ink, 1660, 440, 64, "!!phone");
  if (k >= 4) { pill(s, "No answer", 1620, 405, "stuck", "!!noans", 22); pill(s, "Stuck", 1400, 285, "stuck", "!!stuck", 22); }
  const cap = ["Shops sell online. A delivery company delivers.", "The shop hands the parcel to a branch", "The branch gives it to a driver", "The driver arrives and calls the customer", "No answer. The parcel is stuck."][k];
  T(s, cap, { x: 160, y: 820, w: 1600, h: 80, size: 30, bold: true, align: "center", color: k === 4 ? C.coralInk : C.ink, name: "!!cap" });
}
async function scene2(k) {
  const s = frame("The follow-up falls on branch staff", null, notesFor("s2", k));
  await parcel(s, 250, 540);
  pill(s, "No answer", 250, 615, "stuck", "!!noans", 20);
  arrow(s, 320, 540, 600, 540, { color: C.edge, dash: "dash" });
  await actor(s, "staff", 700, 540);
  const rows = [[300, "What did the driver try?", "driver"], [540, "What does the shop know?", "shop"], [780, "Manager approval needed?", "manager"]];
  for (let i = 0; i < 3; i++) {
    const [y, q, who] = rows[i];
    if (who !== "manager" || k >= 3) await actor(s, who, 1720, y, 110, { label: who === "manager" ? "Manager" : undefined });
    if (k >= i + 1) {
      arrow(s, 790, 540 + (i - 1) * 20, 950, y, { color: C.taupeInk, name: `!!q-a${i}` });
      card(s, { x: 960, y: y - 48, w: 580, h: 96, name: `!!q-card${i}` });
      T(s, q, { x: 990, y: y - 48, w: 540, h: 96, size: 22, bold: true, name: `!!q-txt${i}` });
      arrow(s, 1550, y, 1655, y, { color: C.taupeInk, name: `!!q-b${i}` });
    }
  }
  if (k >= 4) T(s, "Every day, in every branch", { x: 80, y: 930, w: 900, h: 60, size: 28, bold: true, name: "!!s2-foot" });
}
async function scene3(k) {
  const s = frame("Meet WASEL", null, notesFor("s3", k));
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
    const pair = async (a, b, ida, idb) => { await actor(s, a, x + 75, 470, 84, { label: false, id: ida }); arrow(s, x + 130, 470, x + 190, 470, { color: C.taupeInk }); await actor(s, b, x + 245, 470, 84, { label: false, id: idb }); };
    if (i === 0) { await pair("driver", "wasel", "b0a", "wasel"); T(s, "“New address,\ntomorrow 10:00”", { x: x + 28, y: 550, w: 380, h: 130, size: 24, bold: true }); }
    if (i === 1) { await pair("wasel", "manager", "b1a", "b1b");
      T(s, "“Approve?”", { x: x + 28, y: 550, w: 380, h: 60, size: 24, bold: true, color: C.coralInk });
      T(s, "“Yes, at 16:00”", { x: x + 28, y: 620, w: 380, h: 60, size: 24, bold: true, color: C.pine }); }
    if (i === 2) { await pair("wasel", "driver", "b2a", "b2b"); T(s, "“Approved:\n16:00”", { x: x + 28, y: 550, w: 380, h: 130, size: 24, bold: true, color: C.coralInk }); }
    if (i === 3) { await img(s, "LuFileText", C.ink, x + 40, 430, 80);
      T(s, "Delivered", { x: x + 28, y: 540, w: 380, h: 100, size: 40, bold: true, color: C.green });
      T(s, "Case closed", { x: x + 28, y: 640, w: 380, h: 60, size: 24, bold: true }); }
  }
  card(s, { x: 160, y: 944, w: 1600, h: 12, r: 6, fill: C.lo, flat: true, name: "!!s3-track" });
  await parcel(s, [290, 290, 736, 1182, 1628][k], 950, 96);
  if (k >= 4) { s.addShape(pres.shapes.OVAL, { x: X(1600), y: X(842), w: X(56), h: X(56), fill: { color: C.green }, line: { type: "none" }, objectName: "!!s3-ok" });
    await img(s, "LuCheck", C.white, 1612, 854, 32, "!!s3-ok-i"); }
}
async function scene4(k) {
  const s = frame("What Talabetak's data told us", ["data", "Company data · Sept 2026"], notesFor("s4", k));
  label(s, "Talabetak · Lebanese delivery company", { x: 80, y: 190, w: 820, h: 36 });
  T(s, "38,322", { x: 74, y: 205, w: 820, h: 220, size: 96, bold: true, name: "!!big" });
  T(s, "orders · September 2026", { x: 80, y: 425, w: 820, h: 56, size: 26, bold: true, color: C.muted });
  card(s, { x: 1000, y: 195, w: 840, h: 250 });
  label(s, "How we read it", { x: 1040, y: 215, w: 500, h: 36 });
  const rows = [["LuHistory", "Order histories"], ["LuRepeat", "Recurring problems"], ["LuFlag", "How each one ended"]];
  for (let i = 0; i < 3; i++) { await img(s, rows[i][0], C.coralInk, 1040, 265 + i * 56, 40); T(s, rows[i][1], { x: 1100, y: 262 + i * 56, w: 700, h: 46, size: 24, bold: true }); }
  const on = k >= 1;
  T(s, "567 orders: cancel request, then back to the warehouse", { x: 80, y: 492, w: 1760, h: 60, size: 28, bold: true, transparency: on ? 0 : 100, name: "!!s4-h" });
  card(s, { x: 80, y: 565, w: 1760, h: 120, r: 16, fill: C.lo, flat: true, name: "!!s4-track" });
  const w1 = Math.round(1760 * 332 / 567), w2 = 1760 - w1;
  card(s, { x: 80, y: 565, w: on ? w1 : 4, h: 120, r: 16, fill: C.green, flat: true, transparency: on ? 0 : 100, name: "!!s4-del" });
  card(s, { x: on ? 80 + w1 : 1836, y: 565, w: on ? w2 : 4, h: 120, r: 16, fill: C.taupe, flat: true, transparency: on ? 0 : 100, name: "!!s4-can" });
  if (on) {
    T(s, "332 delivered", { x: 110, y: 565, w: 600, h: 120, size: 32, bold: true, color: C.white, name: "!!s4-l1" });
    T(s, "235 cancelled", { x: 80 + w1 + 30, y: 565, w: w2 - 60, h: 120, size: 32, bold: true, color: C.white, align: "right", name: "!!s4-l2" });
    T(s, "Same path. Different endings.", { x: 80, y: 700, w: 1000, h: 56, size: 28, bold: true, name: "!!s4-c" });
    T(s, "Company outcomes, not WASEL results", { x: 1140, y: 700, w: 700, h: 56, size: 18, color: C.muted, align: "right", name: "!!s4-n" });
  }
  if (k >= 2) {
    card(s, { x: 80, y: 800, w: 1760, h: 200, line: C.pine, dash: "dash", lw: 2, name: "!!s4-sim" });
    pill(s, "Measured in simulation", 330, 772, "sim", "!!s4-simtag", 17);
    T(s, `≈ US$${RELEASE.costPerSuccess}`, { x: 130, y: 835, w: 760, h: 90, size: 54, bold: true, color: C.coralInk });
    T(s, "model cost per successful try", { x: 130, y: 925, w: 760, h: 44, size: 20, color: C.muted });
    T(s, `≈ ${RELEASE.medianWake} s`, { x: 1000, y: 835, w: 800, h: 90, size: 54, bold: true, color: C.coralInk });
    T(s, "median agent run · full cases also wait for people", { x: 1000, y: 925, w: 800, h: 44, size: 20, color: C.muted });
  }
}
async function scene5(k) {
  if (k === 5) return beforeNow();
  const s = frame("How the coordination agent works", null, notesFor("s5", k));
  // stage strip (top)
  if (k >= 3) {
    const chips = ["Investigate", "Propose", "Approve", "Relay", "Watch record", "Close"];
    chips.forEach((c, i) => {
      card(s, { x: 80 + i * 296, y: 170, w: 260, h: 64, r: 32, fill: i === 2 && k === 4 ? C.coralSoft : C.paper, line: C.pine, lw: 1.5, name: `!!chip${i}` });
      T(s, c, { x: 80 + i * 296, y: 170, w: 260, h: 64, size: 19, bold: true, align: "center", name: `!!chip-t${i}` });
      if (i < 5) arrow(s, 342 + i * 296, 202, 372 + i * 296, 202, { color: C.pine, width: 2, name: `!!chip-a${i}` });
    });
    if (k === 4) { pill(s, "Manager authorizes", 802, 244, "mgr", "!!own-mgr", 14); pill(s, "Record confirms", 1394, 244, "solid", "!!own-rec", 14); }
  }
  // triggers + message router
  label(s, "Triggers", { x: 80, y: 310, w: 330, h: 36 });
  const trigCard = async (i, ic, text, y) => {
    card(s, { x: 80, y, w: 330, h: 80, name: `!!trig${i}` });
    await img(s, ic, C.ink, 102, y + 18, 44, `!!trig-i${i}`);
    T(s, text, { x: 152, y, w: 255, h: 80, size: 19, bold: true, name: `!!trig-t${i}` });
  };
  await trigCard(0, "LuMessageCircle", "New message", 352);
  arrow(s, 245, 434, 245, 462, { color: C.ink, width: 2, name: "!!rt-a0" });
  card(s, { x: 80, y: 466, w: 330, h: 120, line: C.coral, lw: 2.5, name: "!!rt" });
  await img(s, "LuSplit", C.coralInk, 102, 482, 40, "!!rt-i");
  T(s, "Message router", { x: 152, y: 478, w: 250, h: 46, size: 19, bold: true, name: "!!rt-t" });
  T(s, "which case is a reply for?", { x: 102, y: 530, w: 300, h: 40, size: 14, color: C.muted, name: "!!rt-s" });
  pill(s, "LLM", 372, 444, "llm", "!!rt-llm", 12);
  await trigCard(1, "LuFileText", "Company event", 612);
  await trigCard(2, "LuTimer", "Timer it set", 712);
  arrow(s, 414, 526, 514, 450, { color: C.ink, width: 2, name: "!!trig-a0" });
  arrow(s, 414, 652, 514, 500, { color: C.ink, width: 2, name: "!!trig-a1" });
  arrow(s, 414, 752, 514, 550, { color: C.ink, width: 2, name: "!!trig-a2" });
  // agent core
  card(s, { x: 520, y: 310, w: 600, h: 320, line: C.coral, lw: 3, name: "!!agent" });
  await actor(s, "wasel", 586, 376, 76, { label: false, id: "wasel" });
  pill(s, "LLM", 1066, 324, "llm", "!!agent-llm", 12);
  T(s, "Case agent", { x: 640, y: 326, w: 380, h: 52, size: 28, bold: true, name: "!!agent-t" });
  T(s, "one LLM agent per case", { x: 640, y: 376, w: 460, h: 40, size: 17, color: C.muted, name: "!!agent-s" });
  ["Read", "Decide", "Act"].forEach((c, i) => {
    card(s, { x: 550 + i * 190, y: 445, w: 150, h: 66, r: 33, fill: C.hi, flat: true, line: C.edge, lw: 1, name: `!!loop${i}` });
    T(s, c, { x: 550 + i * 190, y: 445, w: 150, h: 66, size: 21, bold: true, align: "center", name: `!!loop-t${i}` });
    if (i < 2) arrow(s, 704 + i * 190, 478, 736 + i * 190, 478, { color: C.ink, width: 2, name: `!!loop-a${i}` });
  });
  arrow(s, 1005, 518, 625, 518, { color: C.edge, width: 1.75, dash: "dash", name: "!!loop-back" });
  if (k === 4) T(s, "Model: whom to ask, what to propose", { x: 550, y: 560, w: 560, h: 44, size: 17, bold: true, color: C.coralInk, name: "!!own-model" });
  else T(s, "each wake, until the case closes", { x: 550, y: 560, w: 540, h: 44, size: 16, color: C.muted, name: "!!own-model" });
  // memory
  if (k >= 1) {
    arrow(s, 820, 634, 820, 666, { color: C.ink, both: true, name: "!!mem-a" });
    card(s, { x: 520, y: 670, w: 600, h: 250, fill: C.pineSoft, name: "!!mem" });
    await img(s, "LuDatabase", C.pine, 548, 690, 34, "!!mem-i");
    T(s, "Memory · case file (SQLite)", { x: 594, y: 686, w: 540, h: 42, size: 20, bold: true, name: "!!mem-t" });
    const cf = [["Who said what", "Driver: 10:00"], ["Proposal", "New address"], ["Manager's decision", "Approved, 16:00"], ["Next check", "Record, 18:00"]];
    cf.forEach(([a, b], i) => {
      const x = 548 + (i % 2) * 290, y = 745 + Math.floor(i / 2) * 82;
      label(s, a, { x, y, w: 290, h: 26, size: 12, name: `!!cf-k${i}` });
      T(s, b, { x, y: y + 26, w: 280, h: 44, size: 18, bold: true, color: i === 2 ? C.coralInk : C.ink, name: `!!cf-v${i}` });
    });
  }
  // checks + tools + world
  if (k >= 2) {
    arrow(s, 1124, 470, 1166, 470, { color: C.ink, name: "!!chk-a" });
    card(s, { x: 1170, y: 310, w: 290, h: 610, fill: C.coralSoft, line: k === 4 ? C.coralInk : undefined, lw: 2.5, name: "!!chk" });
    label(s, "Checks", { x: 1195, y: 328, w: 190, h: 30, color: C.coralInk, name: "!!chk-h" });
    await img(s, "LuShieldCheck", C.coralInk, 1195, 380, 52, "!!chk-i1");
    T(s, "Code gates", { x: 1195, y: 440, w: 262, h: 40, size: 19, bold: true, name: "!!chk-t1" });
    T(s, "7 hard limits", { x: 1195, y: 482, w: 250, h: 34, size: 16, color: C.muted, name: "!!chk-s1" });
    card(s, { x: 1188, y: 560, w: 254, h: 200, fill: C.hi, line: C.coral, lw: 2.5, name: "!!rd" });
    pill(s, "LLM", 1400, 545, "llm", "!!rd-llm", 12);
    await img(s, "LuScanEye", C.coralInk, 1208, 580, 44, "!!chk-i2");
    T(s, "Reader", { x: 1208, y: 630, w: 224, h: 40, size: 19, bold: true, name: "!!chk-t2" });
    T(s, "a second model checks every draft", { x: 1208, y: 672, w: 224, h: 70, size: 15, color: C.muted, lsm: 1.05, name: "!!chk-s2" });
    arrow(s, 1166, 600, 1124, 600, { color: C.coralInk, width: 1.75, dash: "dash", name: "!!rd-back" });
    T(s, "rejected drafts return", { x: 1188, y: 780, w: 254, h: 40, size: 14, color: C.coralInk, name: "!!rd-note" });
    arrow(s, 1464, 470, 1496, 470, { color: C.ink, name: "!!tools-a" });
    label(s, "Tools", { x: 1500, y: 310, w: 300, h: 36, name: "!!tools-h" });
    const tools = [["LuDatabase", "Read records"], ["LuFileCheck", "Save evidence"], ["LuSend", "Contact people"], ["LuCalendarClock", "Wait or hand off"]];
    for (let i = 0; i < 4; i++) {
      const y = 355 + i * 105;
      card(s, { x: 1500, y, w: 340, h: 86, name: `!!tool${i}` });
      await img(s, tools[i][0], C.pine, 1520, y + 21, 44, `!!tool-i${i}`);
      T(s, tools[i][1], { x: 1574, y, w: 260, h: 86, size: 19, bold: true, name: `!!tool-t${i}` });
    }
    arrow(s, 1670, 776, 1670, 836, { color: C.ink, both: true, name: "!!env-a" });
    card(s, { x: 1500, y: 840, w: 340, h: 150, fill: C.hi, name: "!!env" });
    label(s, "People · company record", { x: 1520, y: 852, w: 310, h: 26, size: 12, name: "!!env-h" });
    const who = ["driver", "shop", "staff", "manager"];
    for (let i = 0; i < 4; i++) await actor(s, who[i], 1545 + i * 62, 925, 50, { label: false, id: `env-${who[i]}` });
    await img(s, "LuFileText", C.ink, 1785, 903, 44, "!!env-rec");
  }
}
async function beforeNow() {
  const s = frame("From a chain of calls to one agent", null, notesFor("s5", 5));
  // BEFORE
  card(s, { x: 80, y: 180, w: 840, h: 820, name: "!!dd-before" });
  label(s, "Before · a chain", { x: 120, y: 205, w: 600, h: 36, color: C.muted });
  for (let i = 0; i < 12; i++) card(s, { x: 120 + i * 64, y: 265, w: 50, h: 50, r: 10, flat: true, fill: C.lo });
  for (let i = 0; i < 11; i++) arrow(s, 171 + i * 64, 290, 183 + i * 64, 290, { color: C.edge, width: 1.25, noHead: true });
  pill(s, "16:00", 145, 335, "data", undefined, 15);
  s.addText("16:00", { x: X(440), y: X(335), w: X(110), h: X(51), shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: X(25), fill: { color: C.pine, transparency: 65 }, line: { type: "none" }, color: C.paper, bold: true, fontFace: FONT, fontSize: 15, align: "center", valign: "middle", margin: 0 });
  pill(s, "brief", 850, 335, "stuck", undefined, 15);
  T(s, "The manager's time fades across 12 steps", { x: 120, y: 400, w: 760, h: 40, size: 18, color: C.muted });
  const bl = [["~12", "model calls per wake"], ["~190", "always / never rules"], ["1", "writer that saw only a brief"]];
  bl.forEach(([n, t], i) => { T(s, n, { x: 120, y: 480 + i * 90, w: 190, h: 80, size: 40, bold: true, color: C.taupeInk }); T(s, t, { x: 320, y: 480 + i * 90, w: 570, h: 80, size: 24, bold: true }); });
  card(s, { x: 120, y: 790, w: 760, h: 110, fill: C.coralSoft, flat: true });
  T(s, "Driver told 10:00", { x: 150, y: 790, w: 600, h: 110, size: 30, bold: true, color: C.coralInk });
  await img(s, "LuX", C.coralInk, 800, 820, 50);
  T(s, "Seen: invented refusals, ~10 messages to one manager", { x: 120, y: 915, w: 760, h: 50, size: 17, color: C.muted });
  // NOW
  card(s, { x: 1000, y: 180, w: 840, h: 820, name: "!!dd-now" });
  label(s, "Now · one agent per case", { x: 1040, y: 205, w: 600, h: 36, color: C.coralInk });
  card(s, { x: 1040, y: 260, w: 300, h: 120, line: C.coral, lw: 3, name: "!!agent" });
  await actor(s, "wasel", 1100, 320, 70, { label: false, id: "wasel" });
  T(s, "Case agent", { x: 1145, y: 260, w: 185, h: 120, size: 24, bold: true, name: "!!agent-t" });
  arrow(s, 1346, 320, 1394, 320, { color: C.ink, both: true });
  card(s, { x: 1400, y: 260, w: 400, h: 120, fill: C.pineSoft, name: "!!mem" });
  label(s, "Case file", { x: 1425, y: 272, w: 300, h: 28, size: 13 });
  T(s, "Manager: 16:00", { x: 1425, y: 300, w: 360, h: 60, size: 24, bold: true, color: C.coralInk });
  T(s, "Every wake rereads the saved evidence", { x: 1040, y: 400, w: 760, h: 40, size: 18, color: C.muted });
  const nl = [["1", "agent per case, every wake"], ["7", "hard limits enforced in code"], ["+1", "reader checks every draft"]];
  nl.forEach(([n, t], i) => { T(s, n, { x: 1040, y: 480 + i * 90, w: 190, h: 80, size: 40, bold: true, color: C.coralInk }); T(s, t, { x: 1240, y: 480 + i * 90, w: 570, h: 80, size: 24, bold: true }); });
  card(s, { x: 1040, y: 790, w: 760, h: 110, fill: C.pineSoft, flat: true });
  T(s, "Driver told 16:00", { x: 1070, y: 790, w: 600, h: 110, size: 30, bold: true, color: C.green });
  await img(s, "LuCheck", C.green, 1720, 820, 50);
  T(s, `Release check: ${RELEASE.storiesPassed}/10 stories, ${RELEASE.safetyFails} safety failures`, { x: 1040, y: 915, w: 760, h: 50, size: 17, color: C.muted });
}
async function scene6(k) {
  const s = frame("How can we trust WASEL?", ["sim", "Simulator"], notesFor("s6", k));
  const steps = ["Real patterns", "Invented stories", "Tune on one set", "10 sealed stories", "3 tries each"];
  steps.forEach((t, i) => {
    card(s, { x: 80 + i * 360, y: 200, w: 320, h: 110, name: `!!m${i}` });
    T(s, t, { x: 100 + i * 360, y: 200, w: 280, h: 110, size: 23, bold: true, align: "center", color: i === 3 ? C.coralInk : C.ink, name: `!!m-t${i}` });
    if (i < 4) arrow(s, 404 + i * 360, 255, 436 + i * 360, 255, { color: C.ink, name: `!!m-a${i}` });
  });
  T(s, "A story passes when 2 of 3 tries end right, with no safety failure", { x: 80, y: 330, w: 1760, h: 50, size: 20, color: C.muted, name: "!!m-sub" });
  const on = k >= 1, tr = on ? 0 : 100;
  const bars = [["WASEL", "full design", RELEASE.storiesPassed, C.coral], ["Simpler agent", "same model and tools", 5, C.taupe], ["Straight to the manager", "no investigation", 0, C.coralInk]];
  bars.forEach(([name, sub, v, col], i) => {
    const y = 430 + i * 130;
    T(s, [{ text: name, options: { breakLine: true } }, { text: sub, options: { fontSize: 16, bold: false, color: C.muted } }], { x: 80, y, w: 520, h: 100, size: 24, bold: true, transparency: tr, name: `!!b-l${i}` });
    card(s, { x: 620, y: y + 20, w: 900, h: 60, r: 12, fill: C.lo, flat: true, transparency: tr, name: `!!b-tr${i}` });
    card(s, { x: 620, y: y + 20, w: on ? Math.max(v * 90, 8) : 8, h: 60, r: 12, fill: col, flat: true, transparency: tr, name: `!!b-v${i}` });
    T(s, `${v} / 10`, { x: 1560, y, w: 280, h: 100, size: 34, bold: true, color: i === 0 ? C.coralInk : C.ink, transparency: tr, name: `!!b-n${i}` });
  });
  if (k >= 2) {
    T(s, `${RELEASE.triesPassed} / 30 tries   ·   ${RELEASE.safetyFails} safety failures`, { x: 80, y: 870, w: 1200, h: 80, size: 34, bold: true, name: "!!s6-tries" });
    pill(s, RELEASE.label, "right", 885, "sim", "!!s6-tag", 16);
  }
}
async function scene7(k) {
  const s = frame("What exists today", null, notesFor("s7", k));
  // case view (sketch of the operations case page)
  card(s, { x: 80, y: 175, w: 1100, h: 690, name: "!!case" });
  T(s, "Case · Order 000001", { x: 115, y: 190, w: 600, h: 58, size: 24, bold: true });
  pill(s, "Watching the record", 1030, 194, "done", undefined, 15);
  card(s, { x: 125, y: 270, w: 1010, h: 14, r: 7, fill: C.lo, flat: true });
  ["Investigate", "Propose", "Approve", "Relay", "Watch", "Closed"].forEach((t, i) => {
    const cx = 140 + i * 196, cur = i === 4, past = i < 4, r = cur ? 16 : 11;
    s.addShape(pres.shapes.OVAL, { x: X(cx - r), y: X(277 - r), w: X(2 * r), h: X(2 * r), fill: { color: cur ? C.coral : past ? C.pine : C.lo }, line: { type: "none" } });
    T(s, t, { x: cx - 90, y: 300, w: 180, h: 30, size: 15, bold: cur, color: cur ? C.coralInk : C.muted, align: "center" });
  });
  const msgs = [["driver", "Driver", "New address, tomorrow 10:00", false],
    ["wasel", "WASEL → manager", "Retry at the new address, 10:00?", true],
    ["manager", "Manager", "Yes, but at 16:00", false],
    ["wasel", "WASEL → driver", "Approved: new address, 16:00", true]];
  for (let i = 0; i < 4; i++) {
    const [who, lab, txt, mine] = msgs[i]; const y = 360 + i * 122; const x = mine ? 440 : 125;
    label(s, lab, { x: x + 4, y, w: 600, h: 26, size: 13, color: ACT[who].lc });
    card(s, { x, y: y + 28, w: 700, h: 76, r: 16, flat: true, fill: mine ? C.coralSoft : C.hi, line: i === 3 && k >= 1 ? C.coralInk : undefined, lw: 2.5, name: `!!msg${i}` });
    T(s, txt, { x: x + 24, y: y + 28, w: 660, h: 76, size: 21, bold: i === 3 });
  }
  if (k >= 1) {
    arrow(s, 1142, 760, 1216, 420, { color: C.coralInk, width: 2, name: "!!why-a" });
    card(s, { x: 1220, y: 175, w: 620, h: 420, line: C.coralInk, lw: 2, name: "!!why" });
    T(s, "Behind this message", { x: 1255, y: 192, w: 560, h: 50, size: 24, bold: true, name: "!!why-h" });
    const f = [["LuFileCheck", "Evidence used", "Driver, 09:20: new address"], ["LuUserCheck", "Manager's decision", "Yes, at 16:00"], ["LuFileText", "Will close on", "Record: Delivered"]];
    for (let i = 0; i < 3; i++) {
      const y = 262 + i * 108;
      await img(s, f[i][0], C.coralInk, 1255, y + 10, 40);
      label(s, f[i][1], { x: 1310, y, w: 500, h: 26, size: 13 });
      T(s, f[i][2], { x: 1310, y: y + 28, w: 510, h: 44, size: 22, bold: true });
    }
  }
  if (k >= 2) {
    card(s, { x: 1220, y: 625, w: 620, h: 240, name: "!!ctl" });
    T(s, "Staff stay in control", { x: 1255, y: 640, w: 560, h: 48, size: 24, bold: true, name: "!!ctl-h" });
    ["Take over", "Hand back", "Check now", "Close"].forEach((b, i) => {
      const x = 1255 + (i % 2) * 280, y = 705 + Math.floor(i / 2) * 75;
      card(s, { x, y, w: 260, h: 60, r: 30, flat: true, fill: C.paper, line: C.edge, lw: 1.25, name: `!!btn${i}` });
      T(s, b, { x, y, w: 260, h: 60, size: 20, bold: true, align: "center", name: `!!btn-t${i}` });
    });
    T(s, "Our team also reviews traces, refusals, handoffs, latency and cost", { x: 80, y: 875, w: 1100, h: 36, size: 16, color: C.muted, name: "!!team" });
  }
  if (k >= 3) {
    card(s, { x: 80, y: 925, w: 1010, h: 90, name: "!!today" });
    label(s, "Today", { x: 110, y: 932, w: 300, h: 28, color: C.green });
    T(s, "Hosted: real model calls, simulated company", { x: 110, y: 958, w: 960, h: 48, size: 22, bold: true });
    card(s, { x: 1130, y: 925, w: 710, h: 90, line: C.coralInk, lw: 2, name: "!!propd" });
    label(s, "Proposed", { x: 1160, y: 932, w: 300, h: 28, color: C.coralInk });
    T(s, "Supervised pilot with Talabetak", { x: 1160, y: 958, w: 660, h: 48, size: 22, bold: true });
  }
}
async function scene8(k) {
  const s = frame("Three limits we watch closely", null, notesFor("s8", k));
  const L = [["LuScale", "Conflicting accounts can stay unresolved", "Keep who said what · report when the cause is unknown"],
    ["LuMessagesSquare", "More messages can mean no progress", "Every extra question is work for someone"],
    ["LuGauge", "Real branch pressure is untested", "Many cases · late replies · decisions off the chat"]];
  for (let i = 0; i < 3; i++) {
    if (k < i + 1) continue;
    const y = 220 + i * 260;
    card(s, { x: 80, y, w: 1760, h: 220, name: `!!lim${i}` });
    s.addShape(pres.shapes.OVAL, { x: X(120), y: X(y + 50), w: X(120), h: X(120), fill: { color: C.pine }, line: { type: "none" }, objectName: `!!lim-c${i}` });
    await img(s, L[i][0], C.white, 150, y + 80, 60, `!!lim-i${i}`);
    T(s, L[i][1], { x: 290, y: y + 40, w: 1500, h: 70, size: 34, bold: true, name: `!!lim-h${i}` });
    T(s, L[i][2], { x: 290, y: y + 115, w: 1500, h: 56, size: 24, color: C.muted, name: `!!lim-p${i}` });
  }
}
async function scene9(k) {
  const s = frame("How we would roll out", null, notesFor("s9", k));
  const cards = [["solid", "Completed", "Build & test", ["Simulated stories from real data", "Sealed stories for the test"]],
    ["prop", "Proposed", "Supervised pilot", ["Trusted staff & clients", "Measure staff minutes, time to decision, repeats, takeovers"]],
    ["prop", "Proposed", "Expand by region", ["Regions Talabetak picks", "Review each group · can pause", "Goal: every Lebanese branch"]]];
  for (let i = 0; i < 3; i++) {
    if (k < i) continue;
    const x = 80 + i * 600; const [kind, st, h, items] = cards[i];
    card(s, { x, y: 200, w: 560, h: 520, name: `!!st${i}` });
    pill(s, st, x + 40 + pillW(st, 17) / 2, 228, kind, `!!st-tag${i}`, 17);
    T(s, h, { x: x + 40, y: 300, w: 480, h: 70, size: 32, bold: true, name: `!!st-h${i}` });
    s.addText(items.map((t, j) => ({ text: t, options: { bullet: true, breakLine: j < items.length - 1 } })), {
      x: X(x + 40), y: X(385), w: X(480), h: X(300), fontFace: FONT, fontSize: 22, color: C.ink, valign: "top", margin: 0, paraSpaceAfter: 10, isTextBox: true, objectName: `!!st-b${i}` });
    if (i > 0) arrow(s, x - 36, 460, x - 6, 460, { color: C.ink, name: `!!st-a${i}` });
  }
  if (k >= 3) T(s, "“We're proposing a supervised pilot to measure whether WASEL reduces branch workload while keeping the branch manager in control.”",
    { x: 80, y: 750, w: 1760, h: 262, size: 36, bold: true, lsm: 1.1, name: "!!ask" });
}
async function closing() {
  const s = frame(null, null, notesFor("close", 0));
  await img(s, "LuRoute", C.coralSoft, 1300, 200, 620, "!!bigroute");
  await logo(s, 80, 280, 120);
  T(s, "Thank you", { x: 80, y: 440, w: 1100, h: 160, size: 72, bold: true });
  T(s, "Questions?", { x: 80, y: 600, w: 1100, h: 70, size: 34, color: C.coralInk, bold: true });
  T(s, "Hassan Fawaz  ·  Moustafa Jarjour", { x: 80, y: 760, w: 1100, h: 50, size: 26, bold: true });
  T(s, "EECE503P/EECE798S - ST: Agentic Systems  ·  Ammar Mohanna", { x: 80, y: 815, w: 1100, h: 44, size: 20, color: C.muted });
}

// ================= BUILD =================
(async () => {
  await opening();
  const scenes = [[scene1, 5], [scene2, 5], [scene3, 5], [scene4, 3], [scene5, 6], [scene6, 3], [scene7, 4], [scene8, 4], [scene9, 4]];
  for (let i = 0; i < scenes.length; i++) { sceneNo = i + 1; for (let k = 0; k < scenes[i][1]; k++) await scenes[i][0](k); }
  sceneNo = 0; await closing();
  await pres.writeFile({ fileName: OUT });

  // Morph transition on every slide (fade for older PowerPoint); files only in the zip.
  const zip = await JSZip.loadAsync(fs.readFileSync(OUT));
  const MORPH = '<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"><mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159"><p:transition spd="slow" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" p14:dur="900"><p159:morph option="byObject"/></p:transition></mc:Choice><mc:Fallback><p:transition spd="med"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>';
  const names = Object.keys(zip.files).filter((n) => /^ppt\/slides\/slide\d+\.xml$/.test(n));
  for (const n of names) {
    let x = await zip.file(n).async("string");
    x = x.includes("<p:clrMapOvr>") ? x.replace(/(<\/p:clrMapOvr>)/, `$1${MORPH}`) : x.replace(/(<\/p:cSld>)/, `$1${MORPH}`);
    zip.file(n, x);
  }
  const clean = new JSZip();
  for (const n of Object.keys(zip.files)) if (!zip.files[n].dir) clean.file(n, await zip.file(n).async("nodebuffer"), { createFolders: false });
  fs.writeFileSync(OUT, await clean.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  console.log(`wrote ${OUT} (${names.length} slides); speaking plan ${mmss(TOTAL)}`);
})();
