# Platform rules

Checked 28 December 2026. Rules change: re-read the linked page before relying on a detail.

## What the platforms allow

No skill hides automation.

| Platform | Rule | Source |
|---|---|---|
| X | Automating the site outside the API, including browser automation and scraping, can lead to permanent suspension. Likes must be directly started by the user. Bulk or automated following is banned. Automated accounts must be labelled. | [Developer guidelines](https://docs.x.com/developer-guidelines) |
| LinkedIn | Bans unauthorised bots, extensions and AI agents that copy data or automate activity. Using AI to help you write is fine. | [Prohibited software](https://www.linkedin.com/help/linkedin/answer/a1341387) |
| Reddit | Each subreddit has its own rules on promotion and AI content. Read them before drafting. | The subreddit's rules page |
| Instagram | Business and creator accounts can publish through Meta's official API. | [Content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing/) |
| Every other platform | Routes, draft steps and what was and was not verified are in `skills/publish-handoff/references/routes.md`. AI-label rules are in `skills/media-disclosure/references/ai-label-rules.md`. | |

## Using a scheduler or official API

If a scheduler or official API is wanted, use one the person connected. LinkedIn's own API has no draft state: it publishes at once.

## What the platforms say about reach

**X**, from its [published recommendation code](https://github.com/xai-org/x-algorithm) (2026):

- Replies and reposts from accounts you don't follow are filtered out of For You, so replies to strangers are mostly seen under the original post.
- Predicted replies between people who follow each other get a large boost.
- A predicted copied-link share weighs far more than a like. Reports, blocks, mutes and "not interested" weigh heavily against a post.
- Several posts from one author in a row are progressively discounted.
- Newer accounts and posts with few impressions get some extra exposure.

The weights apply to predicted probabilities, not raw counts, and can change. Don't turn them into formulas.

**LinkedIn**, from its 2026 posts on [the feed](https://news.linkedin.com/2026/ImprovingTheFeed) and [AI content](https://news.linkedin.com/2026/keeping-conversations-real-on-linkedin):

- It limits the spread of generic AI-sounding content that lacks a clear perspective.
- It acts against automated comments.

Treat any other "algorithm" claim, including best posting times and format multipliers, as a guess to test on your own account.
