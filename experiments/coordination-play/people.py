"""Model-played people: moved into the app (`wasel_runtime.evaluation.people`, 2026-11-21).

Kept so the owner's play tool and older scripts keep importing `people`.
"""

from wasel_runtime.evaluation.people import MAX_REPLIES, PROMPT, SCHEMA, ModelPeople

__all__ = ["MAX_REPLIES", "PROMPT", "SCHEMA", "ModelPeople"]
