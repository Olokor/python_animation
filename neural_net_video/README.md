# I Built a Neural Network From Scratch in 29 Lines of Python

Two videos for The Code Artist, built from one training script (network.py).
Everything on screen (loss curves, decision maps, numbers) comes from real runs
in nn_lab.py. Nothing is faked.

## Run order (Windows, Python 3.10+)

    pip install -r requirements.txt
    python narrate.py                  voice-over + timings (needs internet)
    python render.py long --draft      fast preview, check it
    python render.py short --draft
    python render.py both              final: out/neural_net_long.mp4, out/neural_net_short.mp4

Fix one scene without redoing the rest:

    python render.py long --scene Scene05Downhill

Run `python network.py` to see the exact program the video shows on screen.
Manim needs ffmpeg on PATH. No LaTeX is needed.

## Files

- narration.py   every spoken line (edit the words here, then re-run narrate.py)
- core.py        theme, frame size, timing, CAScene base class
- parts.py       reusable visuals (code card, heat map, loss chart, ladder)
- nn_lab.py      the training runs that drive the visuals
- scenes_long.py 8 scenes, 16:9      scenes_short.py 1 scene, 9:16 with captions

## Publishing

Long form title ideas:
- I Built a Neural Network From Scratch in 29 Lines of Python
- Why One Neuron Fails at XOR (and the Fix)
- Neural Network From Zero: Watch It Learn

Short title: Why can't ONE neuron learn XOR? #python #ai #neuralnetwork

Thumbnail: the finished red/blue heat map on the left, big text "29 LINES" on the
right in amber. Keep the dots visible.

Description starts with the outcome, then chapters:
00:00 The result, 0:40 The puzzle, then one chapter per rung (get times from the
final file). Link the short in the pinned comment, and the long video in the short.

The short ends on the same blank map it starts with, so it loops cleanly.

## Things you can change

- The end-card teaser ("next: reading handwritten digits") in scenes_long.py,
  Scene08Payoff, and the matching words in narration.py (s8_d).
- Channel colours: set CA_CHANNEL=mindscope before rendering.
- Voice speed: RATE in narrate.py. Scenes follow the real audio length.
