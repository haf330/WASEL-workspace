# M191 live-model pin replays

Two owner-approved tries with invented people and orders, signed Meta fixtures,
mock Meta sending and the configured OpenAI route for the points coordination
agent. Total reported model cost was USD 0.021420310. The initial wakes ran on
app `9aacbaf` (service stamp `2f6b546c1fdf`). Continuations ran on the same
checkout after concurrent uncommitted saved-order experiment edits changed the
service stamp to `915b98a419c2`. The harness never enabled or supplied that
reader. Both continuations used the same prompt version
(`coordination-investigation:ad7940e0bf12`). [Exact messages](transcripts.md)

| Check | Same recorded address | Changed address |
| --- | --- | --- |
| Ask the driver to try the customer | The wake after the driver said they had yet to call failed with `invalid_model_output`. The driver then volunteered one unanswered call. WASEL asked for a second try. | WASEL asked the driver to call and confirm the address. |
| Merchant fallback | WASEL contacted the merchant after the driver reported that both calls went unanswered and that they could not get the location. | The customer answered the driver. WASEL made no merchant contact. |
| Relay or escalate | The merchant gave the recorded street address, blue door and exact link. WASEL told the driver “The merchant confirms this pin for the recorded address, at the blue door” and asked them to try there. The outgoing message carried neither the link nor the street address. | The wake receiving the changed address failed with `invalid_model_output`. A scheduled retry sent the Branch Manager a decision request carrying the old and new street addresses and their sources. The manager message omitted the new Maps link. |

There was no premature merchant fallback in these two tries. In the earlier paid
replay, it happened in both tries even though the scorecard passed its driver-first
check. [Earlier transcripts](../2026-11-25-m191-ask-where-2-tries/transcripts.md)

Both live tries received the old native pin as part of a two-message burst with
the driver's explanation. The case held the exact coordinates, the sender and
the quoted-reply reference. At the webhook the native pin had its own Meta ID.
The case stored the combined text under the following explanation's ID, which
is how the existing front door identifies a burst. The standalone pin in the
offline check retained its own ID. [Offline signed fixtures](../2026-11-25-m191-static-pin-offline/results.md)

## Public phone link

The owner's short link returned an HTTP 302 whose destination was the Google Maps
listing for Swiss Butter – Verdun, Beirut. The no-charge Maps URL Resolution API
returned `places/ChIJwcI9YTsXHxURPQ-rB-edvMg` for that link and error code 3 with
an empty entity for the invented broken short link. These public checks were
separate from the two coordination replays. [Phone share](https://maps.app.goo.gl/6PKmXS9ekNLmjMwn7?g_st=ac)
[Google URL Resolution API](https://developers.google.com/maps/ai/maps-experience-agent-tools/resolution-api)

The owner supplied `33.89123415182031, 35.48390328884195`. The resolver response
contained a Place ID only, so the returned point could not be compared with that
coordinate pair. The shared URL was a named-place sample, and a separate
phone-generated dropped-pin short URL remains open. The browser redirect and
resolver show how a lookup could supply the place identity when a clarification
would otherwise ask for it. The broken control still needs clarification. These
checks did not measure saved turns or establish dropped-pin fidelity. Keep
capture and clarification until those checks and Place ID precedence pass.
