# Publicist

**Your AI social media manager.** Tell it what happened at work this week. It turns that into posts, carousels, charts and short videos for every platform, in your own voice. Then it tracks what worked and gets better after every post.

You stay in control. Nothing goes live until you hit post.

https://github.com/user-attachments/assets/359a73d6-65a6-4f35-bc51-78fde95a4451

A 36-second demo with sound. It was made with this repo's `explainer-video` skill; the narrator is a synthetic voice. The file is also at [assets/publicist-demo.mp4](assets/publicist-demo.mp4).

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
4. **It learns.** A week after each post it asks for the numbers and adjusts what it writes next.

## It improves itself

Every time a post's results come in, the team checks its running tests and opens new ones. Each test changes one thing about how it works and says in advance what should happen.

- **Tests run side by side.** Up to three at once, each on a different part of a post (the opening, the format, the timing), compared with posts that did not carry the change. Posts on a feed can't be shown to matched audiences, so this is a structured comparison, not a laboratory A/B test.
- **One change, one prediction.** For example: "posts that open with something you decided get 1.5 times the saves of posts that open with a topic, over the next six posts."
- **Scored on your real results.** If the prediction fails, the change is undone and the rule is retired with the numbers.
- **It scores itself.** The team tracks how many of its own predictions held. Under 40% means it is guessing, and it has to fix its own method.
- **Outside evidence.** `strategy/_what-works.md` lists patterns seen in posts that went very viral, each marked as seen or tested.

The loop can rewrite skills and agents, on a branch you approve. It cannot change the trust rules below.

## Why you can trust it with your name

- **It never posts, likes, follows or messages for you.** X and LinkedIn ban accounts for that. Publicist prepares; you publish.
- **It never invents a story or a number about you.**
- **It never hides that AI helped**, and it tells you when an image needs an AI label.
- **Text and numbers on images are always exact**, because they are laid out as a page and photographed, not drawn by an image model.

The rules behind this are in `strategy/_platform-rules.md`. Earlier versions of this repo automated posting; those files are in git history only.

Works with Claude Code and other agents that read the [Agent Skills](https://agentskills.io) format. It is free and needs no paid API.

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
| Core loop | `create-post`, `claim-check`, `feedback-loop`, `self-improve`, `topic-test`, `outreach-prep` |
| Images and video | `brand-kit`, `post-image`, `infographic`, `chart`, `carousel`, `video-edit`, `explainer-video`, `video-generate`, `media-disclosure` |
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
personas/prateek/           example: a person, built from his public website
personas/atomsai/           example: a company, built from its public website
personas/demo/              a made-up persona for trying the fact-checker
personas/<name>/
  strategy/active/          persona, facts, brand kit, plans
  feedback/                 posts.csv, posts/, learnings.md, changes.csv
  content/<date>-<slug>/    one packet per post: brief, draft, check, media
scripts/check_skills.py     validate skills and agents, refresh links
AGENTS.md                   instructions agents read first
```

`.claude/skills/`, `.claude/agents` and `.agents/skills/` hold links so agents find them. After adding a skill or agent:

```bash
python3 scripts/check_skills.py --link
```

## Contributing

Publicist is mostly plain Markdown, so you can improve it without writing much code. Fix a platform rule that changed, report a draft that sounded wrong, or add a platform that is missing.

- Start with a [good first issue](https://github.com/prateekjain98/publicist/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
- Read the [contributing guide](CONTRIBUTING.md): what gets merged, how to check a change, and how to add a skill.
- AI-assisted pull requests are welcome when you say so and have run the change yourself.

## Privacy

If this repo is public, so are your persona, facts and results. Keep confidential details, contact lists and private messages out, or keep your copy private.

## License

[MIT](LICENSE).
