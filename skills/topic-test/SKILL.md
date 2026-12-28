---
name: topic-test
description: "Plan and judge a test of two to four candidate topics by publishing real posts and comparing results. Use when someone is unsure what to be known for, wants to A/B test topics or formats, or asks which topic won."
---

# Topic test

Posts on a social feed can't be shown to matched audiences, so this is a structured comparison, not a true A/B test. It can reveal a clear favourite, not a small difference.

The plan lives in `personas/<name>/strategy/active/topic-test.md`. Results live in `personas/<name>/feedback/posts.csv`, kept by the `feedback-loop` skill.

## Set up

1. Agree 2–4 topics. Write each as a question the persona would answer.
2. Use one platform, the one where the audience already is.
3. Give every topic the same number of posts, at least four. Fewer shows nothing.
4. Give every topic the same formats, so topic and format don't blur together.
5. Rotate topics across posting days. Keep length, images and posting time similar.
6. Write the schedule as a table: date, topic, format, status.
7. Write down, before starting, how the winner is chosen.

## Choosing the winner

Default order:

1. Thoughtful responses from the people the persona wants to reach
2. Saves and sends per 1,000 impressions
3. Followers gained per 1,000 impressions
4. Which topic the person had most left to say about

Likes are logged and not used.

## During the test

- The topic label in `posts.csv` must match the plan exactly.
- Don't change the rules midway. If something must change, note it in the plan with the date.
- A post that spreads for an unrelated reason, such as a famous reshare, is noted and excluded.

## Judge

Run `python3 skills/feedback-loop/scripts/review.py personas/<name>/feedback` and read "By topic".

- **Clear winner:** it leads on measures 1 and 2 in its middle result, not only its best post. Record it in `learnings.md` and update `_persona.md`.
- **Two close:** run only those two for four more weeks.
- **All flat:** the topics or the writing are the problem. Change one and run again.

Report the result with its uncertainty: how many posts, what was close, what remains unknown.
