---
name: publish-handoff
description: "Package a finished post for the account owner to publish: text, media, alt text, AI-label flag and the right route for the platform. Use as the last step of any post, image, carousel or video, on any platform, or when asked how to schedule or publish something."
---

# Publish hand-over

The agent prepares. The owner publishes. This skill is the line between the two.

## Three tiers

1. **Hand-over packet (default, always allowed).** A folder with the final text, media, alt text and notes. The owner copies it into the platform's own app.
2. **Draft in a tool the owner connected (optional).** Create a draft only, in a scheduler or an API that has a real unpublished state. The owner reviews and publishes inside that tool.
3. **Never.** Driving a browser on a social platform; calling any publish, send or schedule-now operation; liking, following, commenting, connecting or messaging; scraping metrics; unofficial gateways.

A scheduler's connector can usually publish as well as draft. The tool will not stop you, so this rule has to: call only the operation that creates a draft. If the only operation available publishes immediately, stop and use tier 1. LinkedIn's own API publishes at once and has no draft state, so never post through it directly.

## Steps

1. **Create the packet:**
   ```bash
   python3 skills/publish-handoff/scripts/handoff.py new <persona> <platform> <slug>
   ```
   It writes `personas/<persona>/content/<date>-<slug>/post.md`. Put the media files in the same folder.
2. **Fill `post.md`:** the final text exactly as it should appear; one table row per media file with alt text and origin (`own`, `rendered`, `stock`, `generated`, `generated-realistic`); notes for a first comment, link or stock credit.
3. **Run `claim-check`** on the text and every number on the media. Write the date it passed into `claim_check`. If the check passes only until a date (for example the text says "last month"), put that date in `publish_by`.
4. **Run `media-disclosure`** if any file is generated. Set `ai_label`.
5. **Pick the route** from `skills/publish-handoff/references/routes.md` and set `route` to `manual` or `draft:<tool>`.
6. **Check the packet:**
   ```bash
   python3 skills/publish-handoff/scripts/handoff.py check personas/<persona>/content/<date>-<slug>
   ```
   Fix everything it reports. Do not hand over a packet that fails.
7. **Hand over.** Tell the owner where the packet is, what to paste where, which label to switch on, and anything the platform needs that you could not verify (for example a character limit). For a draft route, say which tool holds the draft and that nothing is scheduled.
8. **After they publish,** run `feedback-loop` to record it.

## One post, several platforms

Make one packet per platform, with text and media cut for that platform (see `repurpose`). Never carry another platform's watermark, and do not paste identical text everywhere.
