# 01: Master Keyframe (image generation)

Generate at 16:9 (e.g. 2752×1536 or 1920×1080). Attach the reference image as a **composition/structure reference** at medium strength (~0.4–0.6). Do not use it as a style reference, or you'll inherit its AI-render look.

## Prompt
```
Photograph, 16:9, still frame from a high-end ASMR spa film shot on a full-frame cinema camera, 40mm lens at f/2.8, tripod, locked-off, eye level slightly above the table.

A Spanish woman in her late 20s lies face down on a professional massage table that runs horizontally across the lower foreground, left to right. Her face is turned away or only partly visible in soft side profile. She has light olive Mediterranean skin with real texture, visible pores, faint freckles, a tiny mole near the shoulder blade, and a thin natural sheen of massage oil on her upper back. Her long dark brown hair is in a loose, slightly imperfect updo with flyaway strands and a small aged-silver serpent hairpin. A deep emerald velvet towel covers her from the lower back down, with natural creases.

Behind the table, left of centre, stands a Spanish man in his early 30s: short dark brown hair, warm Mediterranean skin, lean realistic build. He wears a plain black linen therapist's robe with a small embroidered dark-green trim, no logos. He is framed mostly from the chest down. His face is out of frame or turned down in shadow. Both of his hands rest flat on her upper back mid-stroke, five fingers each, relaxed and anatomically correct, with visible knuckle creases and forearm tendons.

Setting: a hidden spa chamber deep inside an ancient castle beneath a dark lake. Irregular dark stone walls, gothic arches, dark carved oak apothecary shelves with small serpent carvings, aged silver and antique brass fittings. Heavy green and clear glass bottles with handwritten paper labels (not legible), glass droppers, small brass mixing bowls, dried herbs, stacked worn leather books without readable titles, folded cream linen towels. Dozens of real church candles of varied heights with natural wax drips, placed unevenly. At the back centre, a tall gothic window opens onto deep blue-green lake water with faint moving caustic light.

Lighting: practical candlelight as the key (warm amber, ~2000K) on skin and wood. Soft cool moonlight-blue fill from the window. Faint blue-green water caustics rippling across the stone. Deep falloff into near-black corners, with both subjects clearly exposed.

Look: natural colour, gentle highlight roll-off, subtle sensor grain, mild lens vignette. Moderate depth of field: the subjects are sharp and the shelves softly defocused but readable. Fingerprints on the glass, dust in the candle haze, lived-in asymmetry.
```

## Negative prompt
```
AI look, plastic skin, waxy skin, airbrushed, beauty filter, glamour pose, uncanny face, extra fingers, fused fingers, missing fingers, deformed hands, duplicate limbs, distorted anatomy, readable text, logos, crests, house banners, watermark, subtitles, neon green, glowing skin, glowing outline, fantasy VFX, sparkles, HDR, oversharpened, oversaturated, CGI, 3D render, video game, illustration, anime, cartoon, theme park, Halloween, horror, fake fog, heavy smoke, symmetrical set dressing, floating objects, warped furniture
```

## Selecting the keyframe
Generate 20–40 candidates and reject any that fail:
- [ ] Exactly 5 natural fingers per hand, knuckles and nails correct
- [ ] Skin shows pores and variation; no porcelain sheen
- [ ] No legible text, logos or crests anywhere (zoom to 200%)
- [ ] Candle flames are sensible sizes and none float
- [ ] The window reads as dark water, not a sky or TV screen (the reference image has a "TV" look; avoid it)
- [ ] Enough empty space around both hands for motion

Inpaint small fixes (hands, labels) and upscale 2× before animating. Save **two extra keyframe variants** with the same scene but different hand positions (on the shoulders; holding a bottle beside the table). Generate these with the image model's edit/inpaint mode so the set stays identical.
