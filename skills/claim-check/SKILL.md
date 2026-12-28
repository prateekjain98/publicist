---
name: claim-check
description: "Check every factual claim in a draft against the persona's facts file and cited sources before it is published. Use before handing over any post, bio, thread or article written for a named person or brand, or when asked to fact-check a draft."
---

# Claim check

A single false claim costs more trust than a post can earn.

## Steps

1. List every checkable claim in the draft: numbers, dates, names, job titles, events, quotes, and anything written as personal experience.
2. Match each claim to a source:
   - `personas/<name>/strategy/active/facts.md`
   - a link the person can cite
   - something the person said in this conversation
3. Mark each claim:
   - **ok:** matches a source
   - **differs:** the source says something else. Show both.
   - **no source:** nothing supports it
4. Check that quotes are exact and attributed, and that other people's data names its source.
5. Check confidentiality: does it reveal an employer's or customer's private information? If unsure, mark it for the person.
6. Check that interests are disclosed.

## Output

A short table of claim, status and source, then a corrected draft. Rewrite or remove every "differs" and "no source" claim, or leave a `[check: ...]` gap and ask.

When the person confirms a new fact, add it to `facts.md` with the date. Never add a fact they haven't confirmed.
