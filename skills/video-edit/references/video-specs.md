# Video specs

Checked in December 2026. Only the rows marked official were read on the platform's own page.

| Item | Value | Status |
|---|---|---|
| YouTube Shorts | Up to 3 minutes; square or vertical. A Short over 1 minute with a Content ID claim is blocked | Official |
| Threads (API) | MOV or MP4; up to 5 minutes; 1 GB | Official |
| Reels, TikTok, LinkedIn, X length and file size | Third-party guides disagree | Not verified; check the help page |
| Caption safe area on a 1080×1920 frame | Keep text out of about the top 250px, bottom 400px and right 150px | Derived from third-party guides |

**Master file:** 1080×1920, 9:16, H.264 MP4, 30 fps, AAC audio. `video_cut.py` exports this for `format: vertical`.

**Opening:** say the point first. No platform publishes a hook-timing rule.

**Captions:** one 2019 survey found most people watch with sound off in public. Burn captions in or upload a caption file.

**Music:** stay under 60 seconds when third-party music is used. Business accounts on TikTok must use its Commercial Music Library.

**AI labels:** YouTube and TikTok require a label on realistic AI-made video. FFmpeg re-encoding can drop provenance metadata, so the owner must still switch the label on by hand.

**What platforms say they demote:** templated, mass-produced or reposted video (YouTube's "inauthentic content" policy; Instagram's originality rules, the latter via press).
