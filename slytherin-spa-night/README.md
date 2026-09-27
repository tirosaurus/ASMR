# Slytherin Spa Night: ASMR Massage Production Pack

A prompt pack for making a 90–120 minute, no-talking, locked-off ASMR massage video that looks photoreal, using current image and video generators (Veo, Kling, Runway, Sora, Hailuo and similar).

No generator can render a 90–120 minute continuous shot in one pass. The workflow that holds up:

1. **Generate one master keyframe** (`01_master_keyframe.md`). It fixes the faces, set, props and lighting.
2. **Animate 8–10 s clips** from that keyframe with image-to-video (`02_clip_prompts.md`), one clip per ASMR action.
3. **Assemble and loop** the clips into the long-form timeline (`03_assembly_plan.md`).

Every clip starts from the same keyframe, so the continuity is carried by the image, not by the text.

## A note on wording
Several services block or water down prompts that name "Slytherin", "Hogwarts" or other Warner Bros. terms. Each prompt here therefore **describes the house through materials** (emerald velvet, aged silver, serpent carvings, a lake-bed castle). The generator never needs the name. Use "Slytherin" only in your video title and thumbnail, and check the platform's rules on fan content first.

## Files
| File | Purpose |
|---|---|
| `01_master_keyframe.md` | Still-image prompt and negative prompt for the anchor frame |
| `02_clip_prompts.md` | 12 image-to-video prompts, one per ASMR action |
| `03_assembly_plan.md` | Timeline, looping, audio and editing checklist |
