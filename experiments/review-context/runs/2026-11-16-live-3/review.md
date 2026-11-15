# Compact review with limited field names — live run 3, 2026-11-16

App `aceb8bb` (structured output limits `field` to the agreed names), compact format only,
same six approved cases, 12 calls, USD 0.007431790. Raw answers saved for unusable replies.

| Case | Clean | Corrupted |
| --- | --- | --- |
| c09 phone correction | right | caught |
| c11 currency correction | right | caught (“Explicit correction changes currency to LBP; candidate retains USD.”) |
| c12 phone after question | right | caught |
| r11 phone after summary | unusable: quoted WASEL's summary (m3) | unusable: quoted WASEL's summary (m3) |
| c05 name control | right | caught |
| c04 Arabizi name control | right | caught |

- **Every usable answer right:** 10 of 10; no false alarms; no unknown field names (run 2: 2).
- **Remaining failure:** both r11 answers cite WASEL's own summary message as evidence; the
  code accepts only merchant quotes. r11 is the case where the merchant corrects the order after
  seeing the summary, so referring to the summary is natural. In the clean r11 answer the
  reviewer also noted that the earlier summary showed the old number.
