#!/usr/bin/env python3
"""Check the domains and authentication results in a saved set of email headers."""
import json
import re
import subprocess
import sys
import urllib.request
from email.parser import Parser
from email.utils import parseaddr

DOMAIN = re.compile(r"^(?=.{4,253}$)([a-z0-9_]([a-z0-9_-]*[a-z0-9])?\.)+[a-z]{2,}$")


def domain_of(value):
    address = parseaddr(value or "")[1]
    return address.rsplit("@", 1)[1].lower() if "@" in address else ""


def registrable(domain):
    return ".".join(domain.split(".")[-2:])


def dig(kind, name):
    out = subprocess.run(["dig", "+short", "+time=5", kind, name],
                         capture_output=True, text=True).stdout
    return " | ".join(out.split("\n")).strip(" |") or "none"


def registered(domain):
    try:
        with urllib.request.urlopen(f"https://rdap.org/domain/{domain}", timeout=20) as r:
            events = json.load(r).get("events", [])
    except (OSError, ValueError):
        return "no record"
    return next((e["eventDate"][:10] for e in events
                 if e.get("eventAction") == "registration"), "no record")


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: check-email.py HEADERS_FILE [linked-domain ...]")
    with open(sys.argv[1], errors="replace") as f:
        msg = Parser().parsestr(f.read(), headersonly=True)

    results = [" ".join(h.split()) for h in msg.get_all("Authentication-Results", [])]
    if results:
        server = results[0].split(";")[0]
        print(f"Authentication (as reported by {server}):")
        joined = " ".join(r for r in results if r.split(";")[0] == server)
        for check in ("spf", "dkim", "dmarc"):
            found = re.search(rf"\b{check}=(\w+)", joined)
            print(f"  {check.upper():6}{found.group(1) if found else 'not reported'}")
    else:
        print("Authentication: no results in these headers")

    received = msg.get_all("Received", [])
    if received:
        sender = re.search(r"from\s+(\S+)(?:\s+\(\S+\s+\[([0-9a-fA-F.:]+)\])?", received[0])
        if sender:
            print(f"Sending server: {sender.group(1)} {sender.group(2) or ''}".rstrip())

    roles = {}

    def add(domain, role):
        domain = domain.lower().strip(".")
        if DOMAIN.match(domain):
            roles.setdefault(domain, [])
            if role not in roles[domain]:
                roles[domain].append(role)

    for header in ("From", "Reply-To", "Return-Path"):
        add(domain_of(msg.get(header)), header)
    for signature in msg.get_all("DKIM-Signature", []):
        found = re.search(r"(?:^|;)\s*d=([^;\s]+)", signature)
        if found:
            add(found.group(1), "DKIM")
    for host in re.findall(r"https?://([^/>\s:?#]+)", msg.get("List-Unsubscribe", "")):
        add(host, "Unsubscribe")
    for extra in sys.argv[2:]:
        add(extra, "linked")

    seen = {}
    for domain, used_as in roles.items():
        base = registrable(domain)
        if base not in seen:
            seen[base] = registered(base)
        print(f"\n{domain} ({', '.join(used_as)})")
        print(f"  registered  {seen[base]}" + (f" ({base})" if base != domain else ""))
        print(f"  MX          {dig('MX', base)}")
        print(f"  DMARC       {dig('TXT', '_dmarc.' + base)}")
        spf = [p for p in dig("TXT", domain).split(" | ") if "v=spf1" in p]
        print(f"  SPF         {spf[0] if spf else 'none'}")


if __name__ == "__main__":
    main()
