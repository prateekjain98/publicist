# Skills

Each folder is one skill in the Agent Skills format: `SKILL.md` with `name` and `description`, plus optional `scripts/`, `references/` and `assets/`. Agents load a skill when a request matches its description, or when you name it.

All skills follow `strategy/_core-principles.md` and `strategy/_platform-rules.md`.

## Core loop

| Skill | Use it to |
|---|---|
| `create-post` | Draft a post in a persona's voice, with an optional rendered image |
| `claim-check` | Check a draft's claims against the facts file |
| `feedback-loop` | Record posts, collect results, review, update learnings |
| `self-improve` | Change the team's own rules, skills and agents from results after every post, with tests side by side whose predictions are scored and reverted if wrong |
| `topic-test` | Compare candidate topics with real posts |
| `outreach-prep` | Build a short list of people and draft personal notes |

## Images and video

| Skill | Use it to |
|---|---|
| `brand-kit` | Set colours, fonts, logo rules and AI-media rules once per persona, with a contrast check |
| `post-image` | Render a stat card, quote card or thumbnail from HTML at the platform's size |
| `infographic` | Build an infographic from sourced numbers |
| `chart` | Draw an exact bar or line chart from a CSV |
| `carousel` | Write slides, then render PNGs or a LinkedIn PDF |
| `video-edit` | Cut the owner's footage by transcript, reframe and caption it |
| `explainer-video` | Make a short animated explainer or demo video from HTML, with no footage and no paid tool |
| `video-generate` | Storyboard and cost a generated or motion-graphics video before any paid call |
| `media-disclosure` | Decide which AI label the owner must switch on |

## Publishing

`publish-handoff` builds a packet per post and checks it. The owner publishes by hand, or reviews a draft in a scheduler they connected.

## Platforms

`x`, `linkedin`, `instagram`, `facebook`, `threads`, `tiktok`, `youtube`, `youtube-shorts`, `reddit`, `pinterest`, `bluesky`, `mastodon`, `newsletter`, `medium`, `google-business-profile`, `broadcast-channels`

What was verified on each platform's own page, and what was not, is in `publish-handoff/references/routes.md`. Character limits and hashtag guidance were not verified for any platform.

## Writing

`hooks`, `thread`, `caption`, `video-script`, `ad-copy`, `repurpose`, `response`

## Planning and reporting

`content-pillars`, `content-calendar`, `brand-voice`, `bio-optimizer`, `hashtag-strategy`, `trend-analysis`, `competitor-analysis`, `kpi-framework`, `social-report`, `strategy-audit`

## Community

`community-guidelines`, `crisis-response`, `influencer-brief`

## Scripts

| Script | Purpose |
|---|---|
| `feedback-loop/scripts/review.py` | Lists posts awaiting results and compares results by topic and format |
| `self-improve/scripts/improve.py` | Ledger of tests and predictions: lanes, running numbers against controls, what is due, score, hit rate |
| `brand-kit/scripts/kit.py` | Validates a brand kit and measures colour contrast |
| `post-image/scripts/render.py` | Renders HTML or SVG to PNG, per-slide PNGs or PDF with local Chrome |
| `post-image/scripts/check_media.py` | Checks an image or video against a platform's limits |
| `chart/scripts/svg_chart.py` | Draws bar and line charts from CSV |
| `video-edit/scripts/video_cut.py` | Cuts and reframes video from an edit list with FFmpeg |
| `video-edit/scripts/captions.py` | Makes SRT captions that follow the cut |
| `publish-handoff/scripts/handoff.py` | Creates and checks a hand-over packet |
| `../scripts/check_skills.py` | Validates all skills and refreshes agent links |
