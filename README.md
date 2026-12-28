# Publicist

Your AI publicist, as agent skills. It interviews you, drafts in your words, checks every claim, designs the images, cuts the video and measures what worked, on every major platform. You publish.

Works with Claude Code and other agents that read the [Agent Skills](https://agentskills.io) format.

## How it works

```
facts + brand kit + learnings -> draft -> images and video -> hand-over packet -> you publish -> results after 7 days -> learnings
```

Every draft reads `learnings.md`, and every published post feeds it. That loop is the point of the repo.

## What this repo does not do

It does not post, reply, like, follow or message for you, and it does not automate any social platform in a browser. X and LinkedIn prohibit that in writing, whatever tool is used. If you connect a scheduler such as Buffer or Typefully, it can leave a draft there for you to review, and nothing more. It never hides that AI helped, and it renders words and numbers from HTML and SVG instead of asking an image model to draw them. See `strategy/_platform-rules.md`.

Earlier versions of this repo did the opposite. Those files are in git history only.

## Start

Requirements: an agent that supports skills, Python 3.9+, Chrome or Chromium for images, and FFmpeg for video. No paid API is needed.

```bash
cp -r personas/_template personas/yourname
```

Fill in `personas/yourname/strategy/active/facts.md` and `_persona.md`. Then ask your agent, for example:

- "Set up my brand kit"
- "Make a stat card for this post" or "Turn this into a LinkedIn carousel"
- "Cut this recording into a 40-second vertical clip with captions"
- "Package this for Instagram and Threads"
- "Draft a LinkedIn post for yourname about last week's outage"
- "I posted it, here's the link and final text"
- "Here are the numbers for last week's posts. What's working?"
- "Set up a test between these three topics"

## Skills

| Group | Skills |
|---|---|
| Core loop | `create-post`, `claim-check`, `feedback-loop`, `topic-test`, `outreach-prep` |
| Images and video | `brand-kit`, `post-image`, `infographic`, `chart`, `carousel`, `video-edit`, `video-generate`, `media-disclosure` |
| Publishing | `publish-handoff` |
| Platforms | `x`, `linkedin`, `instagram`, `facebook`, `threads`, `tiktok`, `youtube`, `youtube-shorts`, `reddit`, `pinterest`, `bluesky`, `mastodon`, `newsletter`, `medium`, `google-business-profile`, `broadcast-channels` |
| Writing | `hooks`, `thread`, `caption`, `video-script`, `ad-copy`, `repurpose`, `response` |
| Planning | `content-pillars`, `content-calendar`, `brand-voice`, `bio-optimizer`, `hashtag-strategy`, `trend-analysis`, `competitor-analysis` |
| Reporting | `kpi-framework`, `social-report`, `strategy-audit` |
| Community | `community-guidelines`, `crisis-response`, `influencer-brief` |

Details are in `skills/README.md`.

## Layout

```
skills/<name>/SKILL.md      one skill per folder
strategy/                   rules shared by every persona
personas/_template/         copy this to start
personas/<name>/
  strategy/active/          persona, facts, plans
  feedback/                 posts.csv, posts/, learnings.md
  content/                  drafts and images
scripts/check_skills.py     validate skills and refresh agent links
AGENTS.md                   instructions agents read first
```

`.claude/skills/` and `.agents/skills/` hold links to `skills/` so agents find them. After adding a skill:

```bash
python3 scripts/check_skills.py --link
```

## Privacy

If this repo is public, so are your persona, facts and results. Keep confidential details, contact lists and private messages out, or keep your copy private.
