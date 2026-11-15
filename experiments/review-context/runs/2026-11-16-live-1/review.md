# Old versus compact review — live run 1, 2026-11-16

App `92a2c48`, playground intake endpoint (Luna, Azure), 24 calls, USD 0.019945 (old 0.012688,
compact 0.007257). Approved labels in `../../cases.json`. One call per variant and format.

| Case | Clean, old | Clean, compact | Corrupted, old | Corrupted, compact |
| --- | --- | --- | --- | --- |
| c09 phone correction | right | parcel_service flagged | caught | caught |
| c11 currency correction | parcel_service flagged | right | caught | unusable answer |
| c12 phone after question | phone and parcel_service flagged | parcel_service flagged | caught | caught |
| r11 phone after summary | unusable answer | parcel_service flagged | unusable answer | caught |
| c05 name control | right | parcel_service flagged | caught | caught |
| c04 Arabizi name control | unusable answer | parcel_service flagged | caught | caught |

- **Catching real mistakes:** 5 of 6 in each format. Old missed r11 only because its answer
  was unusable; compact missed c11 only for the same reason.
- **False alarms on clean orders:** old 2 of 6 clean flagged (plus 2 unusable); compact 5 of
  6 flagged, every one `parcel_service` (no parcel size was mentioned in these conversations).
  The old format also flagged `parcel_service` three times, so the tendency exists in both,
  but the compact one shows it much more.
- **Likely cause:** the old format also sent the intake instructions, which say an unknown
  parcel category is fine and only asked about when needed; the compact reviewer instructions
  carry only part of that.
- **Unusable answers:** 4 of 24 (old 3, compact 1): an unknown field name, a quote not from the
  merchant, trailing text after the JSON. The playground retries once with a backup in real use;
  this runner did not.
- The runner saved finding field names, not the reviewer's explanations; save them next time.

Bar not met: the compact format does not yet get right every case the old one does.
