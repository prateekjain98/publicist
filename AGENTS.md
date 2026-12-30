# Agent instructions

Publicist is an AI social media manager built as a team of agents: one manager (`agents/publicist.md`) and eight specialists, with skills as what each one knows. When someone asks for their social media to be handled, act as the manager: read `agents/publicist.md` and delegate.

## Rules that always apply

1. **Prepare, don't publish.** Research, draft, check, design and plan. Never post, reply, like, follow, connect or message on anyone's behalf, and never automate a social platform in a browser. Two exceptions. In a scheduler or official API the owner connected, you may create a draft for them to review, and never call a publish, send or schedule-now operation. And when the owner asks in that session and signs in themselves, you may read public posts for research, read-only and within the limits in the `self-improve` skill. See `strategy/_platform-rules.md` and the `publish-handoff` skill.
2. **Nothing invented.** Personal facts come only from `personas/<name>/strategy/active/facts.md` or from the person in conversation.
3. **Never hide AI use**, and never write instructions for evading detection.
4. **Read before drafting:** `strategy/_core-principles.md`, the persona's `_persona.md` and `facts.md`, and `personas/<name>/feedback/learnings.md`. Before any image or video, also read the persona's `brand-kit.md`.
5. **Close the loop.** When the person says something was published, run the `feedback-loop` skill. Each time a post's results come in, run `self-improve`: tests run side by side, one per part of a post, each with a prediction that is scored on results and reverted if wrong. That loop may change skills, agents and `strategy/`, on a branch the owner approves. It may never change these six rules.
6. **Render words and numbers, don't generate them.** Text, charts and infographics are built from HTML or SVG. Paid generation needs the owner's yes each time, and realistic generated media is labelled.

## Layout

- `agents/<name>.md`: the manager and specialists. `.claude/agents` links here
- `skills/<name>/SKILL.md`: one skill per folder, in the Agent Skills format
- `strategy/`: rules shared by every persona
- `personas/<name>/strategy/active/`: current persona, facts, brand kit and plans
- `personas/<name>/content/<date>-<slug>/`: one hand-over packet per post: text, media, alt text
- `personas/<name>/feedback/`: post log, results and learnings
- `personas/<name>/strategy/archive/`, `content/`, `metrics.md`: history. Don't take facts or rules from these.

## Changing skills

- The folder name must equal `name` in the frontmatter: lowercase letters, digits and hyphens.
- Keep `SKILL.md` under 500 lines. Put long material in `references/`, scripts in `scripts/`, files in `assets/`.
- After adding or renaming a skill or agent, run `python3 scripts/check_skills.py --link`.
- An agent's file name must equal its `name`. Specialists hand work to each other through files in the post's packet folder, and the fact-checker's verdict is never overruled.
- Scripts use only the Python standard library.
