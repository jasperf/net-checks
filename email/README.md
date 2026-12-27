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

## Cases

- [2026-12-27: bulk sales outreach](cases/2026-12-27-bulk-outreach.md)
- [2026-12-27: WooCommerce plugin pitch](cases/2026-12-27-woocommerce-plugin-pitch.md)
