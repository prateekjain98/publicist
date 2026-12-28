# Brand kit

Every image, chart, carousel and video reads this file first. Fill it in with the `brand-kit` skill, then run `python3 skills/brand-kit/scripts/kit.py check` on it.

```kit
# Who
name: Your Name
handle: @yourhandle
tagline:

# Colours (hex). Each text pairing must pass the contrast check.
bg: #0E1116
surface: #171B22
text: #F2F4F7
muted: #A6AEBB
accent: #5FC9A8
on-accent: #08130F

# Fonts. A family installed on this computer, or a CSS font stack.
font-heading: Inter, "Helvetica Neue", Arial, sans-serif
font-body: Inter, "Helvetica Neue", Arial, sans-serif

# Logo files, relative to this file. Leave empty if there is none.
logo-light:
logo-dark:
```

## Look

- **Tone words:** (three to five, for example: plain, technical, warm)
- **Style paragraph:** (two or three sentences reused word for word in every image or video prompt)
- **Reference images:** (paths to three to five images that look right)
- **Never show:** (for example: stock handshakes, robots, customer data)

## Logo rules

The logo is always placed from its file. A model never draws it. Keep clear space of at least the logo's height around it.

## Per platform

| Platform | Name shown | Handle | Default image size |
|---|---|---|---|
| LinkedIn | | | portrait |
| X | | | landscape |
| Instagram | | | portrait |

## Words on media

- **Alt text style:** say what the image shows and repeat any number on it, in one or two sentences.
- **Video captions:** always on, sentence case, two lines at most.

## AI media

- **Disclosure:** say plainly when an image or video was generated. Switch on the platform's AI label for anything that could pass as a real photo or recording.
- **Likeness and voice:** only the account owner's, and only with a consent record here: who, date, scope.
- **Music:** (sources this brand is licensed to use)

## Spending

- **Paid generation allowed:** no
- **Limit per run / per month:** (the owner sets these; ask before every paid call)
