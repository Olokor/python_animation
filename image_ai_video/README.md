# How ChatGPT Understands and Edits Images | Computer Vision Explained

Manim Community project for a ~25 minute 16:9 explainer (1920×1080, 30 fps) plus a separate ~2 minute 9:16 short (1080×1920). Every second is narrated with Edge TTS (`en-US-GuyNeural`, rate +5%, volume +0%) through manim-voiceover, and every animation is timed to the real audio length.

## Quick start

```bash
pip install -r requirements.txt
python assets/generate_assets.py        # already done once, re-run any time
python render_all.py --short            # full 1080p30 video + vertical short
```

Output lands in `output/`:

* `how_chatgpt_sees_images_16x9.mp4`
* `how_chatgpt_sees_images_short_9x16.mp4`

Fast preview of everything at 480p first (recommended):

```bash
python render_all.py --quality l --short
```

## System requirements

* Python 3.10+
* FFmpeg on your PATH
* LaTeX with `dvisvgm` for the formulas (MiKTeX on Windows, MacTeX on macOS, `texlive` + `dvisvgm` on Linux)
* Internet during the first render only. Edge TTS generates each line once, then everything is served from `media/voiceovers/`.

## Rendering commands

| What | Command |
|---|---|
| Whole main video, 1080p30, stitched | `python render_all.py` |
| Main video + short | `python render_all.py --short` |
| Short only | `python render_all.py --short-only` |
| 4K main video | `python render_all.py --quality k` |
| Re-render two parts, re-stitch | `python render_all.py --only S06Pipeline S12ClothesDiffusion` |
| One part, by hand | `manim -qh --fps 30 main.py S08Attention` |
| Short, by hand | `manim -qh short_video.py ShortVideo` |

Parts render sequentially on purpose. They share `media/voiceovers/cache.json`, and parallel renders corrupt it.

## Structure and timing

| # | Scene class | Topic | Approx. |
|---|---|---|---|
| 1 | `S01Hook` | The hook, USER → IMAGE → AI → RESPONSE, montage | 1:15 |
| 2 | `S02Pixels` | Pixels, RGB, matrices, NumPy, 150,528 values | 1:50 |
| 3 | `S03DeepLearning` | Neural nets, feature hierarchy, live convolution, real edge map | 1:50 |
| 4 | `S04VisionTransformer` | Patches as tokens, position, self attention | 1:45 |
| 5 | `S05Training` | Image and text pairs, contrastive learning, CLIP | 1:40 |
| 6 | `S06Pipeline` | The 7 step multimodal pipeline, red shirt Q&A | 2:00 |
| 7 | `S07VisualQA` | Kitchen VQA: detection, counting, relations, color, context | 1:25 |
| 8 | `S08Attention` | Q, K, V, softmax weights on real patches, attention map | 1:45 |
| 9 | `S09ReadingText` | OCR, receipt extraction, ambiguous characters | 1:05 |
| 10 | `S10UnderstandVsEdit` | Understanding ≠ editing, workflows A and B | 0:45 |
| 11 | `S11Segmentation` | Masks, layers, background swaps, rembg, 4 vision tasks | 1:45 |
| 12 | `S12ClothesDiffusion` | Clothing mask, 5 stage edit, conditioning, diffusion | 2:00 |
| 13 | `S13HoldObject` | Hand localization, inpainting, occlusion, flowers | 1:45 |
| 14 | `S14Generative` | Image to image, latent space walk, in and outpainting | 1:50 |
| 15 | `S15PythonDemo` | CLIP zero shot code, score ranking, edit pseudocode | 1:45 |
| 16 | `S16Failures` | Miscounts, hallucinations, misread text, bad hands | 1:05 |
| 17 | `S17Authenticity` | C2PA content credentials, watermarks, habits | 1:05 |
| 18 | `S18Conclusion` | 5 reminders, responsible use, montage, CTA | 1:30 |

Scenes 4, 5, 9, 16 and 17 are new sections added for the 25 minute cut. The others are expanded versions of the original 15 minute plan. Final length depends on Edge TTS pacing; `render_all.py` prints per-part and total durations when it finishes.

```
image_ai_video/
├── main.py                 scene order (SCENES list)
├── render_all.py           render + stitch
├── short_video.py          independent 9:16 composition
├── scenes/
│   ├── common.py           palette, narrate() timing engine, photo/box/mask helpers
│   └── s01_hook.py … s18_conclusion.py
├── services/
│   └── edge_tts_service.py
├── assets/
│   ├── generate_assets.py  builds every image, mask and meta.json offline
│   ├── meta.json           normalized coordinates for boxes, hands, faces
│   └── *.jpg / *.png
└── output/                 final videos (created on render)
```

## How sync works

Every narration line goes through `self.narrate(text, step1, step2, ...)` in `scenes/common.py`. It opens one `self.voiceover(...)` block, reads `tracker.duration`, and splits that time across the animation steps (`W(2, [...])` gives a step double weight). Animations therefore stretch or shrink to match the voice, nothing finishes early and leaves a dead screen, and manim-voiceover holds the last frame until the sentence ends.

## The TTS service

`services/edge_tts_service.py` implements `EdgeTTSService` with:

* five attempts per clip with increasing backoff
* a content-addressed cache (text + voice + rate + volume), so re-renders cost nothing
* a hard `EdgeTTSError` after the fifth failure, naming the voice and the failing text. There is no fallback voice.

If you already maintain your own `edge_tts_service.py`, drop it into `services/`. The scenes only use `EdgeTTSService(voice=..., rate=..., volume=...)`.

manim-voiceover writes an `.srt` next to each part. It's a sidecar file and is never burned into the video.

## Assets

The bundled images are illustrated stand-ins generated by `assets/generate_assets.py`. One character definition draws every before/after pair, so face, pose and background stay identical across edits, and `meta.json` stores exact coordinates so bounding boxes, masks and hand markers land precisely.

| File | Used for |
|---|---|
| `person.jpg` | Hook (outdoors, blue shirt, phone), CLIP demo |
| `person_background.jpg` + `_mask.png`, `person_cutout.png`, `person_on_*.jpg`, `person_transparent.jpg` | Pixels, ViT, segmentation, background swaps |
| `person_red_shirt.jpg` + `_cloth_mask.png`, `_masked.jpg`, `person_suit.jpg`, `diffusion_0..5.jpg` | Pipeline, clothing edit, diffusion |
| `person_empty_hand.jpg`, `person_hand_phone.jpg`, `person_hand_flowers.jpg` | Object insertion |
| `dog.jpg`, `kitchen.jpg`, `boy_ball.jpg`, `landscape.jpg`, `landscape_nocar.jpg`, `receipt.jpg`, `room*.jpg`, `person_cartoon.jpg`, `person_night.jpg` | CNN, VQA, attention, inpainting, OCR, style transforms |

**Swapping in real photos.** Keep the filenames and 4:3 framing, then update the boxes in `meta.json` (normalized 0 to 1, origin top-left). For the edit pairs, generate the "after" images from your "before" photo with an image editor so identity stays consistent. Rebuild the person mask with `rembg` (`pip install rembg`, then save `remove(img, only_mask=True)` as `person_background_mask.png`); the clothing mask needs a clothing segmentation model or a quick manual mask. Only use photos you have rights and consent to edit.

## Customizing

* Font: set `FONT` in `scenes/common.py` (defaults to the system sans).
* Colors: the palette constants at the top of `scenes/common.py`.
* Narration: edit the text inside any `self.narrate(...)`. Changed lines regenerate audio, unchanged ones stay cached.
