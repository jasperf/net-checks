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

## Cases

- [2026-12-27: bulk sales outreach](cases/2026-12-27-bulk-outreach.md)
- [2026-12-27: WooCommerce plugin pitch](cases/2026-12-27-woocommerce-plugin-pitch.md)
