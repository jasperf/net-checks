# 2026-12-27: WooCommerce plugin pitch

A cold email, sent Dec 25, offering a paid WooCommerce plugin and agency
dashboard, with a link to a personalized "readiness" score. The link was not
opened and the claims were not tested. Verdict: mark as spam, do not reply or
unsubscribe. This was not established to be phishing or a scam.

| Check | Result |
|---|---|
| SPF, DKIM, DMARC | pass, for the sending domain |
| Sent through | `mout.perfora.net` (74.208.4.196), an IONOS mail server |

| Domain | Used as | Registered |
|---|---|---|
| `tryprotocolcart.com` | From, Return-Path, DKIM | 2026-12-11 |
| `protocolcart.com` | linked site | 2026-12-10 |

## Signals

- Both domains were about two weeks old when the mail was sent.
- Mail comes from a `try` domain while the links point to the main one.
- The subject led with a 0/100 score, but the body gave it for a store name
  unrelated to the recipient.
- The report link carried an ID and a parameter naming the recipient's domain.
