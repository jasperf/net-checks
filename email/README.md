# Email checks

Save a message's full headers to `private/` (Proton Mail: open the message,
**... > View headers**), then run:

    python3 email/check-email.py private/message.txt [linked-domain ...]

It reports the SPF/DKIM/DMARC results, the sending server, and the registration
date and MX, DMARC and SPF records of every domain involved. Add domains linked
in the body as extra arguments. Needs Python 3 and `dig`.

It never opens links from the message and never prints the recipient. It does
send the domain names to public DNS and to rdap.org.

## Reading the result

- A pass on SPF, DKIM and DMARC means the sending domain authorized the mail. It
  says nothing about whether that domain is trustworthy.
- Look for recently registered domains, and for a sender, Reply-To and linked
  site that do not match.
- Do not click unsubscribe or reply to unsolicited mail: the link often carries a
  token identifying you.

Only `Authentication-Results` headers added by the first (receiving) server are
read. The registrable domain is taken as the last two labels, so names such as
`example.co.uk` need checking by hand.

## How bulk cold email is usually set up

General practice, not a claim about any sender in the cases below.

1. **Domains.** One for the website and lookalikes (`try…`, `get…`, `…hq`) for
   sending, so a blocklisted sending domain can be dropped.
2. **Authentication.** A cheap mailbox host with SPF, DKIM and DMARC, which
   large providers require from bulk senders. DMARC is often `p=none`, which
   asks receivers to enforce nothing.
3. **Warm-up.** For a few weeks a new mailbox sends small, growing volumes,
   often to accounts that open and reply automatically.
4. **List.** Crawlers pick sites by the software they run, then collect role
   addresses and names from public profiles.
5. **Template.** Merge fields add the name, domain and a "finding". Wrong or
   mismatched details give it away.
6. **Personal page.** A generated report with a unique ID. Opening it shows the
   sender that the address is live and the reader interested.
7. **Follow-ups.** A sequence keeps sending. A reply or unsubscribe can confirm
   that someone reads the inbox.

A finished-looking website is quick to make and says little about how
established a company is.

Before acting on such a mail, check how old the domains are, whether the sending
domain matches the linked one, whether links carry an ID or your domain, and
whether the details about you are right. Marking it as spam counts against the
sending domain.

## Domain setups

The point of using several domains is to keep complaints away from the one the
sender cares about.

| Role | What it does | Plugin pitch | Bulk outreach |
|---|---|---|---|
| Sending (From, Return-Path, DKIM) | takes the spam complaints | `tryprotocolcart.com` | `un2.rowshield.dev` |
| Reply-To | collects answers if sending is blocked | not set | `teamveristria.com` |
| Linked site | what the reader clicks | `protocolcart.com` | `stacksolutions.dev` |
| Company | the name in the footer | `protocolcart.com` | `veristria.com` |

Two patterns:

- **Lookalike pair** (plugin pitch): a main domain and a `try` copy, registered a
  day apart at the same registrar, mail hosted there too.
- **Unrelated set** (bulk outreach): every role on a different domain, mail from
  a subdomain through a sending service.

### The routes

Bulk outreach: a sending service, with replies and clicks on other domains.

```mermaid
flowchart LR
    S[Sender] --> U["Sending service<br>mail.unosend.co"]
    U -->|"From: un2.rowshield.dev"| I[Your inbox]
    I -->|reply| R[teamveristria.com]
    I -->|click| L[stacksolutions.dev]
    R --> S
    L --> S
```

Plugin pitch: a mail host, with replies on the sending domain.

```mermaid
flowchart LR
    S[Sender] --> M["Mail host<br>mout.perfora.net (IONOS)"]
    M -->|"From: tryprotocolcart.com"| I[Your inbox]
    I -->|reply| R[tryprotocolcart.com]
    I -->|click| L[protocolcart.com]
    R --> S
    L --> S
```

### DNS findings: bulk outreach sender

Looked up on 2026-12-27; records can change.

| Record | Name | What it says |
|---|---|---|
| SPF | `un2.rowshield.dev` | `include:unosend.co`: the service may send for it |
| DKIM | `unosend._domainkey.un2.rowshield.dev` | public key that verifies the signature |
| DMARC | `_dmarc.un2.rowshield.dev` | `p=none`: monitor only |
| MX | `un2.rowshield.dev` | none returned, so replies need the Reply-To domain |
| SPF | `rowshield.dev` | allows Unosend, Mailgun, Brevo, Mailjet and two others |
| TXT | `rowshield.dev` | forwards incoming mail to an address at `teamveristria.com` |

The forwarding record links the parent of the sending domain to the Reply-To
domain, so one operator very likely controls both. The long SPF list suggests
they can switch sending services.

### DNS findings: the Reply-To domain

`teamveristria.com`, looked up on 2026-12-27.

| Record | Result | Meaning |
|---|---|---|
| A, `www` | none | no website |
| NS | `launch1/2.spaceship.net` | DNS hosted at Spaceship |
| MX | `mx1/mx2.spacemail.com` | replies go to Spaceship's mail service |
| SPF | `spf.spacemail.com`, `sendersrv.com` | the mail host and one other service may send |
| DMARC | `p=none` | monitor only, reports to a mailbox on the domain |

It is a mail-only domain. To check one:

```sh
dig +short A teamveristria.com
dig +short MX teamveristria.com
```

`NOERROR` with no answer in full `dig` output means the domain exists without
that record type. A domain that does not exist gives `NXDOMAIN`.

DNS records on a sending domain:

- **MX** lets it receive replies and bounces.
- **SPF** lists the servers allowed to send for it.
- **DKIM** publishes the key that verifies the signature.
- **DMARC** says what to do when those fail. `p=none` means only monitor.

Someone who owns a new domain can set all of these up correctly, so a pass
proves control of the domain and nothing about intent.

## Cases

- [2026-12-27: bulk sales outreach](cases/2026-12-27-bulk-outreach.md)
- [2026-12-27: WooCommerce plugin pitch](cases/2026-12-27-woocommerce-plugin-pitch.md)
