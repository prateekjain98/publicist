# Publicist

**Your AI social media manager.** Tell it what happened at work this week. It turns that into posts, carousels, charts and short videos for every platform, in your own voice. Then it tracks what worked and gets better every week.

You stay in control. Nothing goes live until you hit post.

## What it does for you

| You want to | Publicist |
|---|---|
| Post regularly without it eating your week | Asks you a few questions and writes the week's posts from your answers |
| Sound like yourself, not like AI | Builds every post from your own sentences and flags anything that reads as filler |
| Never be caught with a wrong number | Checks each claim against your facts before you see the draft |
| Look professional | Designs stat cards, infographics, charts and carousels in your brand colours |
| Do video without an editor | Cuts your recording into a captioned vertical clip |
| Be on every platform | Adapts one idea for LinkedIn, X, Instagram, YouTube, Threads, newsletters and ten more |
| Know what is working | Records results a week after each post and uses them to plan the next ones |
| Decide what to be known for | Runs a fair test between topics using real posts |

## The team

You talk to one manager. It runs eight specialists and brings you finished work.

| Agent | Job |
|---|---|
| **Publicist** (manager) | Talks to you, interviews you, decides who does what, shows you the result |
| Strategist | What to post about, where and when, based on your results |
| Writer | Builds each post from your own sentences |
| Fact-checker | Checks every claim and can block a draft. Nobody on the team can overrule it |
| Designer | Stat cards, infographics, charts and carousels in your brand |
| Video editor | Cuts your recording into captioned clips |
| Platform adapter | A native version for each platform |
| Publisher | Packages each post for you to publish, or leaves a draft in your scheduler |
| Analyst | Records what you published, reads the results, updates what the team has learned |

Each specialist has its own instructions and its own limits in `agents/`, and they pass work to each other through one folder per post. The skills in `skills/` are what the specialists know.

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

You need Claude Code (or another agent that reads this format), Python 3.9+, Chrome or Chromium for images, and FFmpeg for video.

```bash
git clone https://github.com/prateekjain98/publicist && cd publicist
```

Then open the folder in Claude Code and say what you want, or type `/publicist`:

- "Set me up" (it asks for your facts, voice and brand colours)
- "Here's my week: we shipped the new inbox and one thing surprised us"
- "Turn that into posts for LinkedIn, X and Instagram"
- "Cut this recording into a 40-second clip with captions"
- "I posted it, here's the link" and later "here are the numbers"
- "What should I post next week?"

For a session that is only the manager, run `claude --agent publicist` in the folder. Plugin install files are in `.claude-plugin/`; they have not been validated yet, so cloning is the supported route.

## Skills

| Group | Skills |
|---|---|
| Entry point | `publicist` |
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
agents/<name>.md            the manager and eight specialists
skills/<name>/SKILL.md      what the specialists know, one skill per folder
strategy/                   rules shared by every persona
personas/_template/         copy this to start
personas/<name>/
  strategy/active/          persona, facts, brand kit, plans
  feedback/                 posts.csv, posts/, learnings.md
  content/<date>-<slug>/    one packet per post: brief, draft, check, media
scripts/check_skills.py     validate skills and agents, refresh links
AGENTS.md                   instructions agents read first
```

`.claude/skills/`, `.claude/agents` and `.agents/skills/` hold links so agents find them. After adding a skill or agent:

```bash
python3 scripts/check_skills.py --link
```

## Privacy

If this repo is public, so are your persona, facts and results. Keep confidential details, contact lists and private messages out, or keep your copy private.
