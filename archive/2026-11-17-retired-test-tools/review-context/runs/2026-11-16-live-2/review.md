# Compact review after the parcel-size rule — live run 2, 2026-11-16

App `7c0509b` (reviewer told that an unmentioned parcel size is supported, source absent),
compact format only, same six approved cases, 12 calls, USD 0.007250465. Explanations saved.

| Case | Clean | Corrupted |
| --- | --- | --- |
| c09 phone correction | right | caught (“Explicit correction supersedes the saved phone number.”) |
| c11 currency correction | right | unusable answer (unknown field name) |
| c12 phone after question | right | caught |
| r11 phone after summary | unusable answer (unknown field name) | unusable answer (quote not from the merchant) |
| c05 name control | right | caught (“Candidate says Haddad; merchant supplied Daher.”) |
| c04 Arabizi name control | right | caught |

- **False alarms:** none (run 1: 5 of 6 clean flagged `parcel_service`).
- **Every usable answer was right:** 9 of 9. Run 1 old format: 7 of 9 usable answers right.
- **Unusable answers:** 3 of 12 (run 1: old 3 of 12, compact 1 of 12). Two used a field name
  outside the agreed list; the reviewer's output format lets it write any name and code rejects
  unknown ones afterwards. One quoted text that is not the merchant's. The playground retries
  once with a backup in real use; this runner does not.
- Raw answers of unusable replies were not saved; save them next time.

Compared with run 1's old format: equal at catching real mistakes, fewer false alarms, about
half the cost and size. Open: the unusable-answer rate, in both formats.
