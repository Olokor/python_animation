# Transformers and Attention Explained With Animations

A Manim Community Edition project that renders two versions of an educational video about how
ChatGPT-style models process text (tokens, embeddings, positional information, self-attention,
Query/Key/Value, multi-head attention, Transformer blocks, next-token prediction).

| Edition | Aspect | Size | FPS | Runtime | Entry point |
|---|---|---|---|---|---|
| YouTube | 16:9 | 1920 x 1080 | 30 | 480 s | `landscape_video.py` / `TransformerLandscape` |
| Short-form (TikTok, Reels) | 9:16 | 1080 x 1920 | 30 | 120 s | `vertical_video.py` / `TransformerVertical` |

The portrait edition is a separately designed video (vertical flows, large type, platform-safe
margins), not a crop of the landscape render. It ends with a call to action for the full YouTube video.

## Files

| File | Purpose |
|---|---|
| `edge_tts_service.py` | `EdgeTTSService` for manim-voiceover. Voice `en-US-GuyNeural`, rate `+5%`, volume `+0%`, 3 attempts, cached, raises on failure. Replace with your own implementation if you prefer; keep the constructor arguments used in `video_config.make_speech_service()`. |
| `video_config.py` | Palette, font selection, 16:9 and 9:16 layouts and safe areas, quality mapping. |
| `narration.py` | All voice-over text and section deadlines (single source of truth). |
| `transformer_scenes.py` | Reusable helpers (token boxes, vectors, neural nets, data packets, attention matrices, bar sets, formula, safe-area checks) and the `TransformerBase` scene (narration timing, transitions, progress bar, timing report). |
| `landscape_sections.py` | The 10 landscape sections (storyboard scenes 1-10). |
| `vertical_sections.py` | The 6 portrait sections. |
| `landscape_video.py`, `vertical_video.py` | Manim scene classes. |
| `preflight.py` | Synthesizes all narration and checks real clip lengths against section budgets before rendering. |
| `render_landscape.py`, `render_vertical.py` | One-command render: preflight, render, finalize audio, validate. |
| `validate_output.py` | Measures the finished MP4 (size, fps, runtime, audio, silence, safe area, section timing). |
| `make_thumbnail.py` | Generates `output/thumbnail.png` (1280 x 720). |
| `sfx.py` | Tiny generated sound effects (quiet, optional). |
| `dev_timing_stub.py` | Silent timing stub for offline layout tests ONLY (never for final renders). |

## Install (Windows)

1. Install Python 3.11 or newer from python.org (tick "Add python.exe to PATH").
2. Install FFmpeg (for example `winget install Gyan.FFmpeg`) and confirm `ffmpeg -version` works in a new terminal.
3. Install MiKTeX (https://miktex.org) for LaTeX. Formulas use `MathTex`. Let MiKTeX install missing packages on the fly.
4. Create the environment and install packages:

```
cd transformer_video
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

5. Optional: SoX is only needed for manim-voiceover's `global_speed` feature, which this project does not use. The "SoX could not be found" warning is harmless.

Fonts: the project picks the first installed font among Arial, Aptos, Segoe UI (then Linux fallbacks) and
Consolas / Courier New for numbers. Override with `set TV_FONT=Aptos` and `set TV_MONO=Consolas`.

## Render

Always run the preview first. Preview uses a low resolution and frame rate; it still uses the real narration.

```
python render_landscape.py                       :: preview
python render_landscape.py --quality final       :: 1920x1080, 30 fps -> output\Transformers_and_Attention_16x9.mp4
python render_vertical.py                        :: preview
python render_vertical.py --quality final        :: 1080x1920, 30 fps -> output\Transformers_and_Attention_9x16.mp4
```

What the scripts do: (1) `preflight.py` synthesizes every narration beat through Edge TTS and stops with a table
if the narration cannot fit the runtime, (2) Manim renders with synchronized audio, (3) the audio is padded with
silence (never trimmed, stretched or sped up) to the exact video length, (4) `validate_output.py` measures the file.

The plain Manim commands also work (they skip preflight and finalizing):

```
manim -pqh landscape_video.py TransformerLandscape
manim -pqh vertical_video.py TransformerVertical
```

Re-render only part of a video while you iterate:

```
python render_landscape.py --sections s05,s06
python render_vertical.py --sections p3
```

Partial renders skip preflight, padding and validation, and are not exact-length.

Useful switches: `--no-sfx` (or `set TV_SFX=0`) disables sound effects. `set TV_STRICT_SAFE=1` makes any object
that leaves the safe area an error instead of a warning.

## Voice-over and timing

Every beat is one `with self.say(text) as tracker:` block. Animation run times inside a beat come from
`self.split(tracker, w1, w2, ...)`, which divides the REAL remaining clip duration, so visuals follow the narrator.
Section deadlines are cumulative: a section that finishes early holds on its last frame, a section that runs
long borrows from later holds. The last section ends 0.25 s before the end with a short audio-synchronized tail,
and the scene raises an error if the total would exceed the target.

If `preflight.py` reports a failure, shorten that section's text in `narration.py`. Do not speed up the voice.
If Edge TTS cannot be reached, rendering stops with the exact error. There is no silent fallback and no
voice substitution.

After rendering, `media/timing/TransformerLandscape.json` and `TransformerVertical.json` list start/end,
deadline, narration seconds and word count for every section.

## Validation

`python validate_output.py landscape output\Transformers_and_Attention_16x9.mp4` reports PASS/FAIL for:
dimensions, frame rate, runtime (+/- 0.1 s), audio stream, audio duration vs video duration, narration coverage
(silence analysis), safe-area warnings from the render, and per-section overruns.

Manual checklist: watch the preview once with sound; check that no label is clipped; scrub the formula section;
confirm the vertical CTA text is readable on a phone; run both validations on the final files.

## Thumbnail concept

`python make_thumbnail.py` writes `output/thumbnail.png`. Concept: "HOW CHATGPT" in white and "UNDERSTANDS TEXT"
in amber over the deep-navy gradient, a row of token boxes ("The bank was crowded") with a thick amber attention
arc from "bank" to "crowded", and a small violet/cyan neural network on the right with one amber output node.
Three bold words, high contrast, one visual idea.

## Accuracy notes built into the video

Token splits and IDs are labelled illustrative; embeddings are shown as 4 numbers with the real size stated;
no single coordinate is claimed to be meaningful; positional encodings are described as varying by model;
scores vs softmax weights are shown separately; the heatmap is labelled one head, one layer, and the causal mask is
shown; multi-head behaviors are labelled illustrative; logits and probabilities are labelled illustrative; and the
model-versus-product distinction (ChatGPT adds systems around the Transformer) is stated.

## Troubleshooting

| Problem | Fix |
|---|---|
| `latex` / `dvisvgm` not found | Install MiKTeX and reopen the terminal. |
| `Edge TTS synthesis failed` | Check your internet connection and that `edge-tts` is up to date (`pip install -U edge-tts`). Rendering never continues without narration. |
| Preflight says narration too long | Shorten the named sections in `narration.py`. |
| Fonts look different | Set `TV_FONT` / `TV_MONO` to an installed font. |
| Render is slow | Use `--sections` while iterating; final renders of the 8-minute edition can take a long time at 1080p. |
| `SoX could not be found` | Harmless; SoX is not used. |
| Validation: `narration coverage` fails | The render has silent or missing narration. Do not publish; check TTS output. |

## Voice-over scripts

### Landscape (YouTube, 480 s)

### s01 - The hook (0:00 to 0:35)

1. The bank was crowded because people needed money.
2. Send this sentence to ChatGPT, and it does not see words the way you do. So how can a computer turn these words into mathematical operations, and still work out what they mean?
3. Is this bank a building full of money, or the side of a river? By the end of this video, you will know how a Transformer decides.
4. Welcome to Transformers and Attention, explained with animations.

### s02 - What happens to text? (0:35 to 1:15)

1. A language model does not read like a person. It pushes text through a pipeline of computations.
2. Step one is tokenization. A tokenizer cuts the cat sat on the mat into tokens. Real tokenizers depend on their vocabulary, so one word may become several tokens, or a token may be only part of a word.
3. Each token then gets an ID. These example numbers are not real ChatGPT vocabulary IDs. An ID is only a lookup index, not a measurement, so ID two thousand forty three is not more meaningful than ID seventeen.

### s03 - Embeddings: turning tokens into vectors (1:15 to 2:00)

1. Token IDs are not enough for a neural network, so the model looks up an embedding for each token.
2. An embedding is a vector, a list of numbers. In this simplified example, cat becomes four numbers, and mat becomes a different four.
3. Real models use hundreds or thousands of numbers per token, and no single number has a simple human meaning. The meaning lives in the pattern across all of them, learned during training.
4. Note that the embedding for bank is the same in every sentence. Attention will turn it into a contextual representation that depends on the surrounding words.

### s04 - Position matters (2:00 to 2:35)

1. Order matters. The dog chased the boy, and the boy chased the dog, use the same words, but they mean different things.
2. A Transformer looks at all tokens at once, so it needs position information added.
3. Different Transformers encode position in different ways. Some add position vectors, and some rotate vectors by position. The idea is the same: each token vector receives a signal about where it sits in the sequence.

### s05 - Self-attention: words influence one another (2:35 to 4:03)

1. Now the centerpiece: self-attention. In the sentence, the animal did not cross the street because it was tired, what does it refer to?
2. You know it means the animal. A model has no hand-written pronoun rule. Attention computes data-dependent relationships between tokens.
3. Every token produces three vectors. A query: what this token is looking for. A key: what it offers for matching. And a value: the information it contributes.
4. Compare the query for it with every key. Each dot product gives a score. Bigger scores mean stronger matches, shown as thicker lines.
5. Here is the formula: attention of Q, K, V equals softmax of Q K transpose over root d k, times V.
6. Step one, compare queries with keys. Step two, divide by the square root of the key dimension, which keeps scores from growing too large. Step three, softmax turns scores into weights that sum to one. Step four, the weights blend the value vectors.
7. Here, scores of two, one, and point one become weights of about point six six, point two four, and point one. Weight each value, add them up, and you get the new representation of it.

### s06 - The attention heatmap (4:03 to 4:47)

1. Now let's see attention as a heatmap. For the cat chased the ball, each row is a token deciding where to look, and each column is a token it can look at.
2. Brighter cells mean larger attention weights, and each row sums to one.
3. This one is causal, like a decoder-only language model. A token cannot look at future positions, so the upper triangle is masked.
4. Remember, this is one head in one layer, an illustration. It is not a complete map of what a model understands, and real patterns vary by head, layer, and prompt.

### s07 - Multi-head attention and Transformer blocks (4:47 to 5:38)

1. One head is not enough, so multi-head attention runs several attention computations in parallel.
2. In this illustration, one head favors nearby tokens, one links a repeated word, and one follows a longer-range relationship. These are illustrative behaviors, not guaranteed roles for real heads.
3. The head outputs are concatenated and passed through an output projection.
4. That attention sublayer sits inside a Transformer block. A residual connection adds the input back to the output, and layer normalization steadies the values. Then a feed-forward network transforms each token's representation on its own, followed by a second residual connection and normalization.
5. Real implementations may arrange normalization differently. Stack many blocks, and the representations are refined again and again.

### s08 - From representations to the next token (5:38 to 6:33)

1. Now, how does the model choose the next token? Take the prompt, the capital of France is.
2. The representation at the final position goes through an output projection that produces one score for every token in the vocabulary. These scores are called logits.
3. Here are four illustrative candidates. Paris gets a high score, London and Berlin get lower scores, and banana gets a very low one.
4. Softmax turns logits into probabilities. Generation can add decoding choices, such as temperature, top-k, or top-p sampling.
5. Suppose we pick Paris. It is appended to the prompt, and the longer sequence runs through the model again.
6. Note that a language model predicts tokens. A product like ChatGPT adds more systems around the Transformer.

### s09 - Putting everything together (6:33 to 7:27)

1. Let's put everything together, following one sentence through the whole pipeline.
2. Text is split into tokens. Tokens become embeddings, with positional information added. Self-attention and multi-head attention mix information between positions. Feed-forward layers refine each position. Finally, the output layer scores the next token.
3. Keep five things apart. Token IDs are lookup indices. Embeddings are vectors. Attention weights say how much one token draws from another. Contextual representations are the refined vectors. Output probabilities are a distribution over next tokens.
4. Tokens give the model pieces to process.
5. Embeddings turn those pieces into vectors.
6. Attention lets each position combine information from other positions.
7. Transformer layers repeatedly refine those representations.
8. And the output layer produces scores used to predict the next token.

### s10 - Closing (7:27 to 8:00)

1. Back to where we started: the bank was crowded because people needed money.
2. ChatGPT does not read text the way you do. It transforms text into numbers, uses learned neural-network operations to build contextual representations, and predicts what token should come next.
3. Real models are far larger, but the core ideas are the same.
4. Now you know how Transformers process text. Subscribe for more AI, Python, and machine learning animations.

### Portrait (Reels / Shorts, 120 s)

### p1 - Hook (0:00 to 0:10)

1. How does ChatGPT turn words into mathematics? The secret is a neural network architecture called the Transformer.

### p2 - Tokens and embeddings (0:10 to 0:28)

1. First, text is split into tokens, small pieces of words, not always whole words.
2. Each token gets an ID, a lookup number.
3. Then every ID becomes an embedding, a vector of numbers the network can compute with.

### p3 - Self-attention (0:28 to 1:02)

1. Now the key idea. In this sentence, what does it refer to? Self-attention lets each token look at every other token.
2. Each token makes a query, a key, and a value. The query for it is compared with every key, giving scores.
3. Softmax turns scores into weights. Here, animal matters most.
4. Self-attention calculates how information from different tokens can contribute to each token's updated representation.

### p4 - The Transformer network (1:02 to 1:26)

1. A Transformer stacks blocks. Each block runs multi-head attention, adds a residual connection, normalizes, and passes everything through a feed-forward network.
2. The same block repeats many times. Block after block, the model repeatedly refines contextual representations.

### p5 - Next-token prediction (1:26 to 1:38)

1. Finally, the model scores every possible next token. After the capital of France is, Paris scores highest, so it comes next.

### p6 - Call to action (1:38 to 2:00)

1. That is the core idea: text becomes tokens, tokens become vectors, attention combines context, and the model predicts what comes next.
2. Want the full eight-minute breakdown, with the formulas and neural network animations? Watch it on YouTube. Search for Transformers and Attention Explained With Animations on my channel.
