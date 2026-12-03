# Alert drill on the local simulator — 2026-12-03

Operations monitoring plan step 6 (owner approved, 2026-12-03). Run 2026-12-03T16:43:25+00:00 UTC by haf330's
session, app `0c17ecb`. Script: `experiments/alert-drill/test_alert_drill.py` (offline: scripted
models, a stand-in judge, no paid call).

**What was checked.** Each alert was caused once on purpose on a local simulator service. Then
every rule in `deploy/grafana/monitoring.toml` was checked against the numbers the service sends
to Grafana each minute (`monitoring.local_alerts`). **No email was sent.** The new rules are not
loaded into the Grafana stack: loading replaces the stack's alert setup, and the morning-summary
rules only email at 08:00 Beirut. Sending real emails needs `grafana-load` with the owner's yes,
then the drill again against the real stack (the 2026-11-22 check did this for two alerts).

**Result.** Every rule that can be worked out locally fired when caused: 13 of the 17 rules, plus
"consider going back", which the broken-rule step also set off (a safety break after a release
is one of the release watch's reasons). In Grafana a rule would fire within its `for` wait plus
about a minute (numbers are sent every minute). Already firing before the drill: **judge trust**
(13 of 15 plays agree, below 90%). It will email every morning once alerts are on, until the
judge is re-measured.

| Step | Cause | Fired | Checked in | Page shows |
| --- | --- | --- | --- | --- |
| worker stopped | service built but its workers not started | worker-stopped | 0.042 s | —: — |
| baseline | workers counted as running | — | 0.036 s | —: — |
| needs you waiting | flagged a case 3 hours ago | needs-you-waiting | 0.039 s | /operations: DRILL-1 |
| checks overdue | a check due 45 minutes ago | checks-overdue | 0.042 s | /operations: Overdue |
| rule broken | a sent message with a system label | rule-broken | 0.045 s | /operations/quality: DRILL-3 |
| cases stuck | a case flagged as stalled | cases-stuck | 0.046 s | /operations/quality: DRILL-4 |
| messages unsent | a message claimed and not sent | messages-unsent | 0.048 s | —: — |
| targets burning | slow replies over 6 hours and in the last hour | target-burning, target-fast-burn, target-missed | 0.045 s | —: — |
| quality drift | stand-in judge failed 6 sampled cases | quality-drift | 0.094 s | /operations/quality: More than 10 points below |
| judge trust | the last measured agreement (13 of 15) | judge-trust | 0.094 s | /operations/quality: 87% agreement |
| case mix moved | tuning set read without delay stories | case-mix-moved | 0.094 s | /operations/quality: Not in tuning |
| cost per solved | every case charged USD 0.50 | cost-per-solved | 0.102 s | /operations/outcomes: Cost per solved case |

**Not caused here.** "Service stopped", "provider failing" and "spend spike" read Grafana's
history (a missing heartbeat, rates over 10 minutes or an hour), so only Grafana can show them.
They were checked against a real stack on 2026-11-22 (service stopped) or are covered by the
app's tests. Four steps used stand-ins, and the record says so: the slow replies were written as
spans, quality drift used a stand-in judge, case mix read the tuning set without its delay
stories, and cost per solved case charged every case USD 0.50.

**Grafana on the Azure host (read-only check of config and docs).** Not wired. In
`deploy/azure/compose.yml` the container gets no `GRAFANA_*` keys. `scripts/deploy-azure.sh`
copies only the OpenRouter and Langfuse keys. `deploy/playground.toml` leaves
`service.monitoring_alerts` off. So the hosted app sends no numbers, and no alert can fire from
it. To wire it: add the three `GRAFANA_OTLP_*` keys to the VM's `.env` and to the compose file,
turn the alerts switch on, and run `grafana-load`. That is a deploy, so it waits for both
partners.
