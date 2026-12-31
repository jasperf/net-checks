# NL hosting market snapshot — 31 Dec 2026

Prompted by the Antagonist outage of 30 Dec 2026 (status event 1940) and the question of who owns the Dutch hosters.

## Comparison (December 2026)

| | Antagonist (Group.ONE) | Webreus (independent) | TransIP (team.blue) |
|---|---|---|---|
| Domains (DNS-based estimate, webhosting.today) | ~200,000 global; ~1.9% of NL market | ~41,000 global (#391); ~26,000 .nl (0.5% of .nl) | ~980,000 (#50 worldwide) |
| Domains (self-reported) | 320,000+ registered; registrar-side .nl count ~160,000+ | not published | not published separately |
| Websites | 100,000+ (self-reported) | not published | not published separately |
| .nl market share | ~1.9% | ~0.5% | 17.7% of all .nl together with sister brand Vimexx |
| Customers / group | 60,000+ hosting packages, 100,000+ customers; owner group Group.ONE | standalone (WebReus B.V., founded 1993, NL) | team.blue group: 6.7M domains, 41+ active brands (60+ total), 3.3M+ customers, 22+ countries, €850M+ ARR (2025) |
| Ownership | acquired by Group.ONE ~2021; portal migrated to oneHome (onehome.antagonist.nl) | still independent Dutch, no acquisition news as of Dec 2026 | acquired by team.blue ~2019 |

Ratios: TransIP alone ≈ 5x Antagonist and ≈ 24x Webreus in domains; team.blue group ≈ 34x Antagonist's footprint.

## How the info was obtained

1. Web search (31 Dec 2026, ~02:00 UTC) with queries like:
   - `webhosting.today antagonist.nl market insights domains .nl hosted December 2026`
   - `Webreus.nl aantal domeinen websites klanten 2026 webhosters.nl ranglijst cijfers`
   - `TransIP team.blue aantal domeinen websites 2026 webhosting.today market insights transip.nl`
   - `team.blue group number of domains websites customers 2026`
   - `"OneHome" hosting control panel software company antagonist.nl took over` (→ Group.ONE acquisition, oneHome = Group.ONE's portal replacing "Mijn Antagonist")
2. Sources used:
   - https://webhosting.today/market-insights/company/antagonist/ and /company/webreus/ and /company/transip/ (DNS-observable estimates, Dec 2026)
   - https://webhosting.today/market-insights/tld/nl/ and /country/NL/
   - https://www.webhosters.nl/blog/grootste-hostingbedrijf-nederland/ (NL ranking, self-reported updates Oct–Dec 2026)
   - https://www.antagonist.nl/ (self-reported 320k+ domains, 100k+ websites)
   - https://press.team.blue/267923-team-blue-surpasses-850-million-in-arr-in-2025/
   - https://www.group.one/news/group-one-acquires-dutch-web-hosting-company-antagonist
   - https://help.antagonist.nl/hc/nl/articles/24190408463505-Alles-wat-je-moet-weten-over-oneHome
3. Local DNS checks run in the same session (commands below use dummy domains; the real client domains stay in the gitignored `private/`) for two client domains' MX records, which started the ownership question.

Caveat: numbers differ by method — self-reported counts (registrations incl. non-hosted) vs DNS-observable hosted domains. Treat as orders of magnitude, not exact counts.

## Commands to reproduce / find out yourself

```bash
# MX / DNS of a domain (who handles its mail) — dummy domains below, use any real one
dig +short MX example.com
dig +short A mail.example.com

# DNS over HTTPS, no dig needed
curl -s "https://dns.google/resolve?name=example.com&type=MX"
curl -s "https://dns.google/resolve?name=antagonist.nl&type=NS"

# Who hosts a site's DNS (often reveals the group/brand)
dig +short NS transip.nl
dig +short NS webreus.nl

# Reachability + TLS from the terminal
curl -s -o /dev/null -w "%{http_code} %{time_total}s %{remote_ip}\n" -m 15 -L https://www.example.com

# Mail port probes (banner = service alive)
python3 -c "import socket; s=socket.socket(); s.settimeout(6); s.connect(('mail.example.com',587)); print(s.recv(256))"
```

Web sources to check ownership and size:

- https://webhosting.today/market-insights/company/<hoster>/ — DNS-based domain counts per hoster and per group (`/market-insights/group/team-blue/`)
- https://www.webhosters.nl/blog/grootste-hostingbedrijf-nederland/ and /hosting-groepen/ — NL rankings and "who owns which hoster" overviews
- https://hostingwijzer.nl/blog/onafhankelijke-hosting-providers/ — independent-provider lists
- https://www.sidn.nl/ — .nl zone stats and registrar data
- Group/owner news: https://press.team.blue/ , https://www.group.one/news/
