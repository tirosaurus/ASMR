# 02: Image-to-Video Clip Prompts

Use the master keyframe (or its variants, noted per clip) as the **first frame**. Where the model supports it, also set the **last frame to the same image**, so each clip returns to the start and loops or crossfades cleanly.

Settings: 1080p or 4K, 24 fps, 8–10 s, lowest motion/creativity setting that still moves, camera control set to **static / none**.

## Shared suffix (append to every prompt)
```
Static locked-off tripod shot, no camera movement, no zoom, no reframing. Real people filmed in camera. Slow, calm, deliberate, professional movement. Hands keep five fingers, constant size and shape, never pass through skin. The woman breathes slowly and naturally. Candle flames flicker gently. Faint blue-green water caustics drift slowly across the stone. All props, furniture, candles and lighting stay exactly the same. Natural colour, subtle film grain, photoreal.
```
## Shared negative (video)
```
camera movement, pan, tilt, zoom, dolly, shake, reframing, morphing hands, extra fingers, hands merging into skin, changing face, changing hair, changing clothes, objects appearing or disappearing, changing labels, flickering exposure, lighting jumps, fast motion, jerky motion, glowing effects, sparkles, text, logos, watermark, plastic skin, CGI
```

## Clips
| # | Keyframe | Action prompt (put before the shared suffix) |
|---|---|---|
| C01 | Master | Both hands glide slowly up the woman's upper back in long, even effleurage strokes with light pressure. The oiled skin shifts softly under the palms. The hands return to the start position. |
| C02 | Master | His palms move in slow circles over her shoulder blades. The thumbs press gently beside the spine and the muscle yields naturally beneath them. |
| C03 | Shoulders | His hands knead the tops of both shoulders slowly and rhythmically. The fingers stay relaxed, and small natural folds form in the skin. |
| C04 | Bottle | He lifts a heavy antique green glass bottle from the side table, slowly removes the glass stopper, pauses, then sets the stopper down on the wood. |
| C05 | Bottle | He taps a fingernail gently three times on the thick glass bottle, then turns it slowly in his hand so candlelight moves through the liquid. |
| C06 | Bottle | Holding a small glass dropper, he releases four slow drops of golden oil onto the centre of her upper back. The drops bead and spread slightly across the skin. |
| C07 | Master | He rubs his palms together slowly to warm the oil, then lowers both hands flat onto her back and begins one long, slow stroke. |
| C08 | Master | He sweeps a soft natural-bristle spa brush with a dark wooden, subtly serpent-carved handle in slow, light strokes across her shoulders. |
| C09 | Master | He slowly places a smooth, dark, warmed massage stone on her upper back, then glides a second stone in a slow line along her shoulder blade. |
| C10 | Bottle | In a small aged-brass bowl on the side table, he slowly stirs a pale green balm with a short wooden spatula, then lifts a little onto two fingertips. |
| C11 | Master | He unfolds a warm cream linen towel very slowly, lays it across her upper back, and smooths it with both flat palms. |
| C12 | Master | Near-stillness: his hands rest lightly on her shoulders. She breathes slowly. Only the candles and water light move. (Use as a breathing-space and transition clip.) |

## Tips
- Generate 4–6 takes of each clip and keep the best 1–2. Reject any take where a finger count changes, even for a single frame.
- The "Bottle" variant keeps his hands off her body, which is where video models are most stable. Lean on those clips for prop triggers.
- If faces drift, crop the output slightly (a 5% scale-up in the edit) to push the face further out of frame. It stays invisible if you apply it to every clip.
- Kling and Veo currently handle slow hand-on-skin contact best. Runway's "static camera" control is the most reliable way to kill drift.
