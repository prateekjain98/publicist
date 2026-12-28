# Image layouts

Ten 1080×1080 layouts. The text inside each file is sample content: replace all of it, including the handle and any source line, and never publish the sample figures.

| File | Layout | Use for |
|---|---|---|
| `01-leadership-quote.html` | Quote with 3 supporting points | One quotable line |
| `02-work-sustainability.html` | 4 stats with a takeaway | A few numbers from one source |
| `03-office-vs-remote.html` | 8-row comparison | Two things side by side |
| `04-chatgpt-distribution.html` | Hero stat, timeline, 4 steps | One big number plus a process |
| `05-salary-guide.html` | 8-cell data grid with 3 stats | Data across categories |
| `06-secret-websites.html` | 10-item list with badges | A list of tools or resources |
| `07-resignation-redflags.html` | 6 numbered items with descriptions | Signs, causes or steps |
| `08-resume-email.html` | 5 cards | Examples or templates |
| `09-interview-mistakes.html` | 2-column grid of 10 | Mistakes or tips |
| `10-ai-cheatsheet.html` | 8 categories, 3 items each | A categorised reference |

Each `.png` is a preview of the sample.

Render with:

```bash
python3 skills/post-image/scripts/render.py path/to/your-copy.html
```

The layouts load the Inter font from Google Fonts, so rendering needs a network connection. Design rules are in `../../references/design-system.md`.
