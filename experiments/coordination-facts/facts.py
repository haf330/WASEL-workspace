"""Experimental, literal evidence projection. Standard library only; no runtime imports."""

import json
from dataclasses import dataclass, fields, is_dataclass
from datetime import datetime
from itertools import combinations


class Invalid(ValueError):
    """An input was rejected; the caller's previous immutable state is intact."""


@dataclass(frozen=True)
class Scope:
    merchant: str
    order: str
    case: str


@dataclass(frozen=True)
class Fact:
    predicate: str
    subject: str
    event: str | None
    time: str | None = None  # Literal supplied time/interval label; never inferred.
    holder_step: str | None = None


@dataclass(frozen=True)
class Source:
    id: str
    scope: Scope
    kind: str  # message, tool, or question_event (literal external event record)
    actor: str
    received_at: str
    text: str = ""
    snapshot: tuple[tuple[str, str | bool | int | None], ...] = ()


@dataclass(frozen=True)
class Binding:
    source: str
    excerpt: str | None = None
    start: int | None = None
    end: int | None = None
    field: str | None = None


@dataclass(frozen=True)
class Assertion:
    id: str
    scope: Scope
    fact: Fact
    value: str | bool | int | None
    speaker: str
    binding: Binding
    reported_speaker: str | None = None
    corrects: tuple[str, ...] = ()
    ambiguous: bool = False


@dataclass(frozen=True)
class QuestionEvent:
    id: str
    scope: Scope
    question: str
    fact: Fact
    recipient: str
    status: str
    reason: str
    binding: Binding
    answers: tuple[str, ...] = ()
    dependencies: tuple[str, ...] = ()
    deadline_ref: str | None = None


@dataclass(frozen=True)
class State:
    scope: Scope
    inputs: tuple[Source | Assertion | QuestionEvent, ...] = ()


TYPES = {
    "record.holder_at_step": str,
    "record.reason": str,
    "record.phone.current": str,
    "record.phone.original": str,
    "account.possession": bool,
    "account.loaded": bool,
    "account.location": str,
    "account.phone.merchant": str,
    "account.want": str,
    "account.details_confirmed": bool,
    "account.limit": str,
    "attempt.kind": str,
    "attempt.result": str,
    "attempt.count": int,
    "attempt.phone.called": str,
    "attempt.phone.origin": str,
    "attempt.new_result": str,
}


def require(condition, message):
    if not condition:
        raise Invalid(message)


def nonempty(value):
    return type(value) is str and bool(value.strip())


def scalar(value):
    return value is None or type(value) in (str, bool, int)


def same(left, right):
    """Replay equality must distinguish bool from int, including snapshot values."""
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            same(getattr(left, f.name), getattr(right, f.name)) for f in fields(left)
        )
    if type(left) is tuple:
        return len(left) == len(right) and all(same(a, b) for a, b in zip(left, right))
    return left == right


def check_fact(fact):
    require(type(fact) is Fact, "fact must be a Fact")
    require(
        nonempty(fact.predicate) and fact.predicate in TYPES and nonempty(fact.subject),
        "invalid predicate/subject",
    )
    for value in (fact.event, fact.time, fact.holder_step):
        require(value is None or nonempty(value), "invalid event/time/step")
    require(
        fact.predicate != "record.holder_at_step" or fact.holder_step is not None,
        "record holder requires a step",
    )


def bound(state, binding):
    require(type(binding) is Binding, "binding must be a Binding")
    require(nonempty(binding.source), "invalid source reference")
    source = next(
        (x for x in state.inputs if type(x) is Source and x.id == binding.source), None
    )
    require(source is not None, "missing source")
    if source.kind == "tool":
        require(
            binding.excerpt is None and binding.start is None and binding.end is None,
            "tool binding must name only a snapshot field",
        )
        require(
            nonempty(binding.field) and binding.field in dict(source.snapshot),
            "missing snapshot field",
        )
    else:
        require(
            binding.field is None and nonempty(binding.excerpt), "missing exact excerpt"
        )
        require(
            type(binding.start) is int and type(binding.end) is int,
            "excerpt requires offsets",
        )
        require(0 <= binding.start < binding.end <= len(source.text), "invalid offsets")
        require(
            source.text[binding.start : binding.end] == binding.excerpt,
            "excerpt mismatch",
        )
    return source


def reduce(state, item):
    """Append one validated input or no-op on exact replay; never mutate state."""
    require(type(state) is State and type(state.inputs) is tuple, "invalid state")
    require(
        type(state.scope) is Scope
        and all(
            nonempty(x)
            for x in (state.scope.merchant, state.scope.order, state.scope.case)
        ),
        "invalid scope",
    )
    require(type(item) in (Source, Assertion, QuestionEvent), "unsupported input")
    require(
        nonempty(item.id) and item.scope == state.scope,
        "invalid id or cross-case scope",
    )
    existing = next((x for x in state.inputs if x.id == item.id), None)
    if existing is not None:
        require(same(existing, item), "id reused with different content")
        return state
    if type(item) is Source:
        require(
            item.kind in ("message", "tool", "question_event") and nonempty(item.actor),
            "invalid source kind/actor",
        )
        require(nonempty(item.received_at), "missing received/read time")
        try:
            require(
                datetime.fromisoformat(item.received_at).tzinfo is not None,
                "received time needs timezone",
            )
        except ValueError as exc:
            raise Invalid("invalid received/read time") from exc
        require(
            type(item.text) is str and type(item.snapshot) is tuple,
            "invalid source body",
        )
        require(
            all(
                type(pair) is tuple
                and len(pair) == 2
                and nonempty(pair[0])
                and scalar(pair[1])
                for pair in item.snapshot
            ),
            "invalid snapshot",
        )
        require(
            len(dict(item.snapshot)) == len(item.snapshot), "duplicate snapshot field"
        )
        require(
            bool(item.snapshot) if item.kind == "tool" else nonempty(item.text),
            "empty source",
        )
        require(
            not item.text if item.kind == "tool" else not item.snapshot,
            "source must have exactly one body kind",
        )
    else:
        check_fact(item.fact)
        source = bound(state, item.binding)
        if type(item) is Assertion:
            require(
                scalar(item.value)
                and (
                    item.value is None or type(item.value) is TYPES[item.fact.predicate]
                ),
                "invalid typed value",
            )
            require(
                item.value is None
                or type(item.value) is not str
                or nonempty(item.value),
                "empty fact value",
            )
            require(
                item.fact.predicate != "attempt.count"
                or item.value is None
                or item.value > 0,
                "attempt count must be positive",
            )
            require(item.speaker == source.actor, "speaker differs from source actor")
            require(
                item.reported_speaker is None or nonempty(item.reported_speaker),
                "invalid reported speaker",
            )
            require(
                source.kind in ("message", "tool"), "event records cannot assert facts"
            )
            if source.kind == "tool":
                require(
                    item.value == dict(source.snapshot)[item.binding.field]
                    and type(item.value)
                    is type(dict(source.snapshot)[item.binding.field]),
                    "snapshot value mismatch",
                )
                require(
                    item.fact.predicate.startswith("record."),
                    "tool is a record, not an account",
                )
            else:
                require(
                    not item.fact.predicate.startswith("record."),
                    "record needs tool snapshot",
                )
            require(
                type(item.corrects) is tuple and type(item.ambiguous) is bool,
                "invalid correction metadata",
            )
            require(
                all(nonempty(x) for x in item.corrects), "invalid correction reference"
            )
            require(
                len(set(item.corrects)) == len(item.corrects),
                "duplicate correction target",
            )
            require(
                not item.ambiguous or bool(item.corrects),
                "ambiguous correction needs candidates",
            )
            require(
                len(item.corrects) <= 1 or item.ambiguous,
                "multiple targets need ambiguity flag",
            )
            superseded = superseded_ids(state)
            for target_id in item.corrects:
                target = next(
                    (
                        x
                        for x in state.inputs
                        if type(x) is Assertion and x.id == target_id
                    ),
                    None,
                )
                require(target is not None, "missing correction target")
                require(
                    source.kind == "message"
                    and target.speaker == item.speaker
                    and target.reported_speaker == item.reported_speaker
                    and target.fact == item.fact,
                    "correction crosses account/fact/event",
                )
                require(
                    target_id not in superseded,
                    "correction target is already superseded",
                )
                require(
                    source.id != target.binding.source,
                    "correction needs a new explicit source",
                )
        else:
            require(
                nonempty(item.question)
                and nonempty(item.recipient)
                and nonempty(item.reason),
                "question needs id, recipient and reason/action relevance",
            )
            require(
                type(item.answers) is tuple and type(item.dependencies) is tuple,
                "question references must be tuples",
            )
            require(
                all(nonempty(x) for x in item.answers + item.dependencies),
                "invalid question reference",
            )
            require(
                len(set(item.answers)) == len(item.answers)
                and len(set(item.dependencies)) == len(item.dependencies),
                "duplicate question reference",
            )
            require(
                item.deadline_ref is None or nonempty(item.deadline_ref),
                "invalid deadline",
            )
            prior = [
                x
                for x in state.inputs
                if type(x) is QuestionEvent and x.question == item.question
            ]
            if prior:
                first = prior[0]
                require(
                    (first.fact, first.recipient, first.dependencies)
                    == (item.fact, item.recipient, item.dependencies),
                    "question identity changed",
                )
            transitions = {
                None: {"eligible", "blocked", "not_needed"},
                "eligible": {"pending", "blocked", "not_needed"},
                "pending": {"reminder", "answered", "timed_out"},
                "reminder": {"answered", "timed_out"},
                "timed_out": {"answered"},  # History still contains the timeout.
                "answered": set(),
                "blocked": set(),
                "not_needed": set(),
            }
            require(
                nonempty(item.status)
                and item.status
                in transitions.get(prior[-1].status if prior else None, set()),
                "invalid question transition",
            )
            require(
                item.status not in ("pending", "reminder", "timed_out")
                or item.deadline_ref is not None,
                "wait event needs external deadline reference",
            )
            for dependency in item.dependencies:
                require(
                    dependency != item.question
                    and any(
                        type(x) is QuestionEvent and x.question == dependency
                        for x in state.inputs
                    ),
                    "missing dependency",
                )
            require(
                bool(item.answers) == (item.status == "answered"),
                "answered needs assertion references",
            )
            for answer_id in item.answers:
                answer = next(
                    (
                        x
                        for x in state.inputs
                        if type(x) is Assertion and x.id == answer_id
                    ),
                    None,
                )
                require(
                    answer is not None
                    and answer.fact == item.fact
                    and answer.speaker == item.recipient
                    and answer.binding.source == source.id,
                    "answer must cite this recipient's same-fact reply",
                )
    return State(state.scope, state.inputs + (item,))


def replay(scope, inputs):
    return apply(State(scope), inputs)


def apply(state, inputs):
    """Atomic batch from the caller's perspective: failures return no replacement."""
    for item in inputs:
        state = reduce(state, item)
    return state


def superseded_ids(state):
    return {
        target
        for x in state.inputs
        if type(x) is Assertion and not x.ambiguous
        for target in x.corrects
    }


def plain(value):
    if is_dataclass(value):
        return {f.name: plain(getattr(value, f.name)) for f in fields(value)}
    if type(value) is tuple:
        return [plain(x) for x in value]
    return value


def scope_comparisons(state):
    """Detached notices about literal scope gaps, in active combination order."""
    superseded = superseded_ids(state)
    active = [
        x for x in state.inputs if type(x) is Assertion and x.id not in superseded
    ]
    notices = []
    for left, right in combinations(active, 2):
        a, b = left.fact, right.fact
        if (
            left.scope != right.scope
            or a.predicate != b.predicate
            or a.subject != b.subject
            or a.holder_step != b.holder_step
        ):
            continue
        reasons = []
        for field in ("event", "time"):
            if getattr(a, field) is None or getattr(b, field) is None:
                reasons.append("missing_" + field)
        for field in ("event", "time"):
            av, bv = getattr(a, field), getattr(b, field)
            if av is not None and bv is not None and av != bv:
                reasons.append("different_" + field + "_labels")
        if reasons:
            notices.append(
                {
                    "scope": plain(left.scope),
                    "predicate": a.predicate,
                    "subject": a.subject,
                    "holder_step": a.holder_step,
                    "assertions": [left.id, right.id],
                    "overlap": "undetermined",
                    "reasons": reasons,
                    "fact_keys_equal": a == b,
                }
            )
    return notices


def evidence(state):
    """Data-only evidence view; no cause, next action, readiness or delivery conclusion."""
    assertions = [x for x in state.inputs if type(x) is Assertion]
    superseded = superseded_ids(state)
    active = [x for x in assertions if x.id not in superseded]
    facts = list(
        dict.fromkeys(
            [x.fact for x in assertions]
            + [x.fact for x in state.inputs if type(x) is QuestionEvent]
        )
    )
    views = []
    for fact in facts:
        group = [x for x in active if x.fact == fact]
        known = [x for x in group if x.value is not None]
        ambiguous = any(x.ambiguous for x in group)
        pairs = [(a.id, b.id) for a, b in combinations(known, 2) if a.value != b.value]
        relationship = "single" if len(group) <= 1 else "compatible"
        if pairs:
            # Opposing booleans are mechanically incompatible. Unequal free text
            # may describe compatible details; preserve it without interpreting it.
            relationship = (
                "conflicting"
                if fact.event is not None and TYPES[fact.predicate] is bool
                else "unresolved"
            )
        if ambiguous:
            relationship = "unresolved"
        views.append(
            {
                "fact": plain(fact),
                "coverage": "present" if known else "unknown",
                "relationship": relationship,
                "active": [x.id for x in group],
                "history": [x.id for x in assertions if x.fact == fact],
                "differences": [list(pair) for pair in pairs],
            }
        )
    questions = []
    for qid in dict.fromkeys(
        x.question for x in state.inputs if type(x) is QuestionEvent
    ):
        history = [
            x for x in state.inputs if type(x) is QuestionEvent and x.question == qid
        ]
        questions.append(
            {
                "id": qid,
                "status": history[-1].status,
                "timed_out": any(x.status == "timed_out" for x in history),
                "history": plain(tuple(history)),
            }
        )
    return {
        "experimental": True,
        "scope": plain(state.scope),
        "active_assertions": plain(tuple(active)),
        "corrections": plain(tuple(x for x in assertions if x.corrects)),
        "assertion_history": plain(tuple(assertions)),
        "sources": plain(tuple(x for x in state.inputs if type(x) is Source)),
        "facts": views,
        "scope_comparisons": scope_comparisons(state),
        "unresolved_differences": [
            v for v in views if v["relationship"] in ("conflicting", "unresolved")
        ],
        "missing_information": [v["fact"] for v in views if v["coverage"] == "unknown"],
        "questions": questions,
    }


def report(state):
    """Plain evidence ledger. Values are attributed inputs, not generated conclusions."""
    view = evidence(state)
    sources = {s.id: s for s in state.inputs if type(s) is Source}
    lines = [
        "EXPERIMENTAL REPORT EVIDENCE",
        json.dumps(plain(state.scope), sort_keys=True),
    ]

    def assertion_line(a):
        binding = a["binding"]
        source = sources[binding["source"]]
        location = (
            f"field={binding['field']}"
            if binding["field"] is not None
            else f"offsets={binding['start']}:{binding['end']} excerpt={json.dumps(binding['excerpt'])}"
        )
        relay = (
            f"; reported speaker={a['reported_speaker']}"
            if a["reported_speaker"]
            else ""
        )
        value = (
            "unknown"
            if a["value"] is None
            else json.dumps(a["value"], ensure_ascii=False)
        )
        return (
            f"{a['id']}: {json.dumps(a['fact'], sort_keys=True)} = {value}; "
            f"speaker={a['speaker']}{relay}; source={source.id} {location}; read/received={source.received_at}"
        )

    lines.append("ACTIVE ASSERTIONS")
    lines.extend(assertion_line(a) for a in view["active_assertions"])
    lines.append("CORRECTIONS AND RETAINED HISTORY")
    history = {a["id"]: a for a in view["assertion_history"]}
    for correction in view["corrections"]:
        relation = (
            "ambiguous candidates (none superseded)"
            if correction["ambiguous"]
            else "supersedes"
        )
        lines.append(
            f"{correction['id']} {relation}: {', '.join(correction['corrects'])}"
        )
        lines.append(assertion_line(correction))
        lines.extend(
            assertion_line(history[target]) for target in correction["corrects"]
        )
    lines.append("UNRESOLVED DIFFERENCES")
    lines.extend(json.dumps(v, sort_keys=True) for v in view["unresolved_differences"])
    lines.append("MISSING INFORMATION (only supplied fact/question slots)")
    lines.extend(json.dumps(f, sort_keys=True) for f in view["missing_information"])
    lines.append("QUESTION PROGRESS (independent of knowledge)")
    for q in view["questions"]:
        lines.append(f"{q['id']}: {q['status']}; historical timeout={q['timed_out']}")
        for event in q["history"]:
            lines.append(
                f"  {event['id']}: {event['status']}; recipient={event['recipient']}; "
                f"source={event['binding']['source']}; answers={event['answers']}; "
                f"reason={event['reason']}; deadline={event['deadline_ref']}"
            )
    if view["scope_comparisons"]:
        lines.append("SCOPE COMPARISONS — OVERLAP UNDETERMINED")
        for comparison in view["scope_comparisons"]:
            lines.append(json.dumps(comparison, sort_keys=True))
            lines.extend(assertion_line(history[id]) for id in comparison["assertions"])
    return "\n".join(lines)
