# Publishing routes by platform

Checked December 2026. **O** = the platform's or vendor's own page was opened. **S** = official page read through a search summary. **P** = press or third-party only. **U** = not verified. Re-read the platform's page before relying on a detail; character limits and hashtag guidance were not verified for any platform.

| Platform | What the platform says about automation | Draft or approval step | Recommended route |
|---|---|---|---|
| X | Browser automation and scraping lead to permanent suspension; no automated likes, follows or cold DMs (O). API is pay-per-use (O) | No API draft | Paste by hand, or a Typefully or Buffer draft |
| LinkedIn profile | No bots, extensions, scrapers or AI agents automating activity (O) | API cannot draft; it publishes at once (O) | Paste by hand, or a Buffer or Typefully draft. Never the API directly |
| LinkedIn page | Same; page API is for registered organisations (O) | API cannot draft (O) | Scheduler draft, or by hand |
| Instagram | Publishing API for professional accounts, 100 posts per 24 hours (O) | No API draft (O) | By hand, or a Buffer draft |
| Facebook Page | Pages API (O) | Yes: unpublished scheduled post (O) | Buffer draft, or an unpublished scheduled post |
| Threads | API needs app review for other users; 250 posts per 24 hours; 500 characters; 5 links (O) | No API draft (O) | Paste by hand, or a Buffer or Typefully draft |
| TikTok | Unaudited API apps post private-only (S). Reported unavailable in India (P) | Not verified | By hand, or a Buffer draft |
| YouTube | Uploads through the API default to public unless privacy is set (O) | Yes: upload as private, set explicitly (O) | By hand in Studio, or a private upload |
| Reddit | API by approval; public API reported to end March 2027 (P) | None | By hand only. Read the subreddit's rules first |
| Pinterest | API v5 (S) | Not verified | By hand, or a Buffer draft |
| Bluesky | Open protocol, rate-limited (S) | No draft found | Paste by hand, or a Buffer or Typefully draft |
| Mastodon | Per-server rules; some servers ban AI-only accounts (S) | Yes: scheduled status the owner can cancel (S) | Scheduled status, or by hand |
| WhatsApp Channels | No official posting API found (P) | None | By hand only |
| Telegram channel | Bot API exists; channel rules not verified (S, U) | Not verified | By hand |
| Substack | No publishing API found (P) | None | By hand |
| beehiiv | Create Post on higher plans; defaults to draft (S) | Yes | API draft, or by hand |
| Kit | Not verified | Not verified | By hand until verified |
| Medium | API status not verified; AI-generated writing cannot be paywalled (S) | None | By hand |
| Google Business Profile | API by application (S) | No draft state found | By hand, or a Buffer draft |

## Schedulers with an official agent connector

| Tool | Access | Drafts | Covers |
|---|---|---|---|
| Buffer | Official MCP server, on every plan including Free (O) | Yes. It can also publish, so call only draft creation | Instagram, LinkedIn, Facebook, TikTok, X, Threads, Pinterest, Bluesky, YouTube, Google Business Profile, Mastodon |
| Typefully | Official MCP server and API (O) | Yes, including threads. It can also publish | X, LinkedIn, Threads, Bluesky, Mastodon |
| Metricool, Publer, Hootsuite, Postiz | Vendor claims read through search only | Not confirmed | Not collected |

Whether each vendor is an approved partner of each platform was not verified. Whether a scheduler draft for Instagram, TikTok or Pinterest ends in automatic publishing or a phone reminder was not checked.

## Getting results back without scraping

- LinkedIn: the member's own analytics export (XLSX).
- Instagram: Insights in the app, or the Insights API.
- Any platform: numbers the owner types in or exports, or a connected scheduler's analytics.
- Never scrape a platform to collect metrics.
