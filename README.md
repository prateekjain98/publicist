# Publicist

**Your AI social media manager.** Tell it what happened at work this week. It turns that into posts, carousels, charts and short videos for every platform, in your own voice. Then it tracks what worked and gets better every week.

You stay in control. Nothing goes live until you hit post.

## What it does for you

| You want to | Publicist |
|---|---|
| Post regularly without it eating your week | Interviews you for ten minutes and writes the week's posts from what you said |
| Sound like yourself, not like AI | Builds every post from your own sentences and flags anything that reads as filler |
| Never be caught with a wrong number | Checks each claim against your facts before you see the draft |
| Look professional | Designs stat cards, infographics, charts and carousels in your brand colours |
| Do video without an editor | Cuts your recording into a captioned vertical clip |
| Be on every platform | Adapts one idea for LinkedIn, X, Instagram, YouTube, Threads, newsletters and ten more |
| Know what is working | Records results a week after each post and uses them to plan the next ones |
| Decide what to be known for | Runs a fair test between topics using real posts |

## How a week looks

1. **You talk.** "We shipped the new inbox on Tuesday and one thing surprised us."
2. **It writes, checks and designs.** A LinkedIn post, a carousel, an X thread and a short clip, each made for its platform.
3. **You review and hit post.** Paste it in, or approve the draft in your scheduler.
4. **It learns.** A week later it asks for the numbers and adjusts what it writes next.

## Why you can trust it with your name

- **It never posts, likes, follows or messages for you.** X and LinkedIn ban accounts for that. Publicist prepares; you publish.
- **It never invents a story or a number about you.**
- **It never hides that AI helped**, and it tells you when an image needs an AI label.
- **Text and numbers on images are always exact**, because they are laid out as a page and photographed, not drawn by an image model.

The rules behind this are in `strategy/_platform-rules.md`. Earlier versions of this repo automated posting; those files are in git history only.

Works with Claude Code and other agents that read the [Agent Skills](https://agentskills.io) format. Open source, and it needs no paid API.

## Start

You need an agent that supports skills, Python 3.9+, Chrome or Chromium for images, and FFmpeg for video.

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
