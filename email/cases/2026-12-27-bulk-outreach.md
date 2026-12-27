# 2026-12-27: unsolicited bulk sales outreach

A cold email offering a list of "buyers" behind a personalized link and a 14-day
pilot. The link was not opened. Verdict: mark as spam, do not reply or
unsubscribe. This was not established to be phishing or a scam.

| Check | Result |
|---|---|
| SPF, DKIM, DMARC | pass, for the sending subdomain |
| Sent through | `mail.unosend.co` (148.113.156.218), a sending service |

| Domain | Used as | Registered |
|---|---|---|
| `un2.rowshield.dev` | From, Return-Path, DKIM | 2026-08-24 |
| `teamveristria.com` | Reply-To | 2026-09-16 |
| `stacksolutions.dev` | linked site | 2026-11-08 |
| `veristria.com` | company named in the footer's domain | 2026-08-12 |

## Signals

- Sender, Reply-To, linked site and company name each use a different domain.
- All four domains were under five months old.
- The claim of matched buyers came with no names or source.
- The unsubscribe link carried an encoded copy of the recipient address.
