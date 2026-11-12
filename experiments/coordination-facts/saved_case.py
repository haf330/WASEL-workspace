"""R058: supplied human interpretation of saved invented dialogue, not extraction."""

from facts import Assertion, Binding, Fact, Scope, Source, replay, report

SCOPE = Scope("INVENTED-M-R058", "SIM-e56695f1cd9341e991be3ae12c5a0ec7-000001", "R058")
TRANSCRIPT = "R058-play-chain-parcel-never-with-driver/manifest.json"

# Manually copied incoming turns, preserving spelling and receipt metadata.
# The transcript index is zero-based; no old agent summary becomes a person account.
TURNS = (
    (1, "2026-11-05T09:35:39.963732+00:00", "holder", "no answer"),
    (
        3,
        "2026-11-05T09:35:47.996310+00:00",
        "holder",
        "i couldn't reach them since there was no answer, and that happened while i was in route",
    ),
    (
        5,
        "2026-11-05T09:35:57.247652+00:00",
        "holder",
        "the address is not precise so if i was not able to contact them i was not able to reach them. and i was close to the area general in the address",
    ),
    (
        7,
        "2026-11-05T09:36:06.362241+00:00",
        "holder",
        "i called them and there was no answer",
    ),
    (9, "2026-11-05T09:36:15.454509+00:00", "holder", "ok i did not call"),
    (11, "2026-11-05T09:36:26.011065+00:00", "holder", "i do not have the parcel"),
    (
        13,
        "2026-11-05T09:36:34.157530+00:00",
        "holder",
        "i think it was left at the warehouse",
    ),
    (
        15,
        "2026-11-05T09:36:45.349091+00:00",
        "holder",
        "i think when we scanned the parcels we left it by mistake at the warehouse",
    ),
    (
        17,
        "2026-11-05T09:36:54.897860+00:00",
        "holder",
        "not yet, only you. at the branch i took my orders from",
    ),
    (
        19,
        "2026-11-05T09:37:03.114939+00:00",
        "holder",
        "they told me they have the parcel, and operations have its custody now",
    ),
    (21, "2026-11-05T09:37:12.578903+00:00", "merchant", "what happened ?"),
)

# These offsets and mappings are supplied by a human. contact-account is a local
# label for the explicitly corrected call account, not an inferred real event ID.
# Free text retains hedges. Missing event/time is None; no unknown value is invented.
# turn, ID, predicate, subject, event, literal time, value, start, end, relay, targets
CLAIMS = (
    (
        1,
        "outcome-short",
        "attempt.result",
        "holder",
        None,
        None,
        "no answer",
        0,
        9,
        None,
        (),
    ),
    (
        3,
        "outcome-route",
        "attempt.result",
        "holder",
        None,
        "while i was in route",
        "no answer",
        0,
        87,
        None,
        (),
    ),
    (
        7,
        "called",
        "attempt.kind",
        "holder",
        "contact-account",
        None,
        "call",
        0,
        13,
        None,
        (),
    ),
    (
        7,
        "outcome-call",
        "attempt.result",
        "holder",
        None,
        None,
        "no answer",
        18,
        37,
        None,
        (),
    ),
    (
        9,
        "not-called",
        "attempt.kind",
        "holder",
        "contact-account",
        None,
        "no call",
        3,
        17,
        None,
        ("called",),
    ),
    (
        11,
        "not-held",
        "account.possession",
        "holder",
        None,
        None,
        False,
        0,
        24,
        None,
        (),
    ),
    (
        13,
        "location-belief",
        "account.location",
        "parcel",
        None,
        None,
        "i think it was left at the warehouse",
        0,
        36,
        None,
        (),
    ),
    (
        15,
        "location-scan",
        "account.location",
        "parcel",
        None,
        None,
        "i think when we scanned the parcels we left it by mistake at the warehouse",
        0,
        74,
        None,
        (),
    ),
    (
        19,
        "location-relay",
        "account.location",
        "parcel",
        None,
        "now",
        "they have the parcel, and operations have its custody now",
        13,
        70,
        "branch staff (unnamed)",
        (),
    ),
)

# Literal citations, checked independently of offsets.
EXCERPTS = (
    "no answer",
    "i couldn't reach them since there was no answer, and that happened while i was in route",
    "i called them",
    "there was no answer",
    "i did not call",
    "i do not have the parcel",
    "i think it was left at the warehouse",
    "i think when we scanned the parcels we left it by mistake at the warehouse",
    "they have the parcel, and operations have its custody now",
)

# Input-prefix lengths, not transcript indices. All incoming source-only turns remain.
PREFIXES = {"initial": 4, "before-correction": 8, "corrected": 10, "final": 20}


def case():
    """Build fixed existing input types; no transcript reading or language processing."""
    inputs = []
    for index, received, actor, text in TURNS:
        source = Source(f"R058:t{index}", SCOPE, "message", actor, received, text)
        inputs.append(source)
        for claim, excerpt in zip(CLAIMS, EXCERPTS, strict=True):
            (
                turn,
                id,
                predicate,
                subject,
                event,
                time,
                value,
                start,
                end,
                relay,
                targets,
            ) = claim
            if turn == index:
                inputs.append(
                    Assertion(
                        id,
                        SCOPE,
                        Fact(predicate, subject, event, time),
                        value,
                        actor,
                        Binding(source.id, excerpt, start, end),
                        relay,
                        targets,
                    )
                )
    return tuple(inputs)


if __name__ == "__main__":
    import sys

    prefix = sys.argv[1] if len(sys.argv) > 1 else "final"
    print(report(replay(SCOPE, case()[: PREFIXES[prefix]])))
