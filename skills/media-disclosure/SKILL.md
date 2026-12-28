---
name: media-disclosure
description: "Decide whether an image or video needs an AI label and tell the account owner exactly which label to switch on for each platform. Use before handing over any post that contains generated or AI-edited media."
---

# Media disclosure

Never hide AI use. This skill makes the disclosure specific.

## Steps

1. **List every media file** in the packet with its origin: `own`, `rendered`, `stock`, `generated` or `generated-realistic`.
2. **Apply one test** to each generated file: could a reasonable person take it for a real photo or recording of a real scene, person or product? If yes, it is `generated-realistic`.
3. **For anything `generated-realistic`:** set `ai_label: yes` in the packet and write, in Notes, the label to switch on for that platform (see `skills/media-disclosure/references/ai-label-rules.md`).
4. **For generated but clearly not realistic** media (an abstract background, a cartoon): no platform label is required by the rules read, but say in the post or alt text that the image was generated if the person's brand kit asks for that.
5. **Refuse** to generate or use a real person's likeness or voice without the consent record in `brand-kit.md`, to remove a watermark, or to strip provenance metadata.
6. **Keep the log.** Rendering a generated background into an HTML screenshot, or re-encoding video with FFmpeg, drops provenance metadata as a side effect. The origin column in the packet is the record.

This is not legal advice. For paid or regulated content, the owner should check the rules that apply to them.
