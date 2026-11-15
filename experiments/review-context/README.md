# Semantic review context size

`measure.py` drives a scripted, invented 10-message order through the application's real
`SingleOrderConversation` (scripted proposals and reviewer, no model calls) and measures the
review request the playground would send, in the old format (per-revision state copies, all
past reviews, intake instructions; prompt from app `afca764`) and the compact one.

```bash
cd WASEL && uv run python ../experiments/review-context/measure.py
```

Result on app `92a2c48`, 2026-11-16 (bytes per review request):

| Merchant messages | Old | Compact |
| ---: | ---: | ---: |
| 6 | 35,042 | 15,581 |
| 7 | 39,316 | 19,206 |
| 8 | 40,076 | 19,613 |
| 9 | 40,639 | 19,803 |
| 10 | 41,152 | 19,944 |

The first review comes when the scripted order is complete (message 6). Scripted states are
smaller than live ones (the live CR-4a order reached 51,867 bytes after three messages), so
these show the ratio, not live sizes. Whether reviewer verdicts stay as good needs a live
old-versus-new comparison with its own go-ahead.
