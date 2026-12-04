# DNS and header checks

Replace `example.com` with the domain being checked. `dig` ships with macOS and most Linux systems; on Windows use `nslookup -type=TXT <name>`. Look records up through a normal public resolver (for example `@1.1.1.1` or `@8.8.8.8`) so you see what receivers see, not a local cache.

## Commands

```bash
# SPF: on the From domain and on the Return-Path (bounce) domain if different
dig +short TXT example.com
dig +short TXT bounce.example.com

# DMARC
dig +short TXT _dmarc.example.com
dig +short CNAME _dmarc.example.com     # a CNAME here alongside a TXT is a misconfiguration

# DKIM: needs the selector (the s= tag in the DKIM-Signature header of a real email)
dig +short TXT <selector>._domainkey.example.com
dig +short CNAME <selector>._domainkey.example.com   # many platforms publish DKIM as a CNAME

# MX (where replies and bounces go)
dig +short MX example.com

# Reverse DNS for a dedicated sending IP
dig +short -x 203.0.113.10
```

## Reading SPF

A healthy record:

```
v=spf1 include:_spf.google.com include:<platform-include> ~all
```

- **One record only.** Two `v=spf1` TXT records on the same name is a permanent error; merge them into one.
- **10-lookup limit.** Each `include`, `a`, `mx`, `ptr`, `exists` and `redirect` costs one lookup, and includes inside includes count too. Expand each include (`dig +short TXT _spf.google.com`) and add them up. Over 10 means SPF fails for everyone. Fixes: remove tools that no longer send, move a tool to its own subdomain, or replace an `include` with the platform's narrower one.
- **Ending**: `~all` (soft fail) is the usual choice on domains that send; `-all` on domains that never send; `?all` is weak; `+all` lets anyone send as you and must go.
- **Which domain**: SPF is checked against the Return-Path domain, not the visible From. If the platform uses its own Return-Path, SPF passes for the platform's domain and doesn't align with yours. A custom Return-Path (bounce) subdomain, where the platform supports it, fixes that.

## Reading DKIM

```
v=DKIM1; k=rsa; p=MIIBIjANBgkq...
```

- `p=` empty means the key was revoked.
- A key string around 400 characters long is 2048-bit; around 216 is 1024-bit. Move to 2048 where the platform allows.
- In the test email's headers, the `DKIM-Signature` line's `d=` must be your domain (or a subdomain of it) for DKIM to align. `d=` set to the platform's domain means the custom-domain DKIM setup wasn't finished.

## Reading DMARC

```
v=DMARC1; p=none; rua=mailto:dmarc@example.com; adkim=r; aspf=r
```

- **One record only** at `_dmarc`. With more than one, receivers ignore the policy.
- `p=none` monitors only; `quarantine` sends failures to spam; `reject` blocks them. Move up one step at a time, only after aggregate reports show every legitimate sender passing with alignment for several weeks.
- `rua=` must reach a mailbox or report service someone reads; reports are XML and easier through a DMARC report tool.
- `sp=` sets the policy for subdomains; check it when marketing sends from a subdomain.
- `adkim` and `aspf` at `r` (relaxed) allow subdomains to align with the organisational domain; `s` (strict) needs an exact match.
- A domain that never sends email: `v=DMARC1; p=reject;` plus `v=spf1 -all`, so nobody can send as it.

## Checking a real email's headers

1. Send a real marketing email from the platform (not a personal email from Gmail or Outlook) to a Gmail address.
2. In Gmail, open it, then the menu, then "Show original".
3. Read the summary at the top: SPF, DKIM and DMARC each say PASS or FAIL, with the domain they passed for.
4. Search the raw headers for:
   - `Authentication-Results`: `dkim=pass header.d=example.com` (aligned) and `dmarc=pass`.
   - `Return-Path`: whose domain the bounce address uses.
   - `List-Unsubscribe`: an HTTPS link (a `mailto:` alone isn't one-click).
   - `List-Unsubscribe-Post: List-Unsubscribe=One-Click`: required alongside the HTTPS link for one-click unsubscribe.
5. Repeat for each stream that matters (a transactional email, a CRM email).

## Common findings and their fixes

| Finding | Fix |
|---|---|
| No DMARC record | Publish `v=DMARC1; p=none; rua=mailto:<address>` and read reports for 2–4 weeks |
| DMARC fails though SPF passes | SPF passes for the platform's Return-Path; set up custom-domain DKIM (and a custom Return-Path if offered) |
| Two SPF records | Merge into one record with every include |
| SPF over 10 lookups | Remove unused senders; move a sender to a subdomain |
| DKIM `d=` is the platform's domain | Finish the platform's custom-domain authentication (usually two or three CNAME records) |
| One-click unsubscribe header missing | Turn on the platform's list-unsubscribe setting, or use a platform that supports it, for marketing email |
| Marketing and transactional on one domain | Send marketing from a subdomain (for example `news.example.com`), authenticated on its own |
| Listed on a blocklist | Follow the operator's delisting steps after fixing the cause (usually a list source or a compromised account) |
