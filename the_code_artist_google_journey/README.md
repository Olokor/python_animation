# What Happens When You Type Google.com?
### The Journey Behind Every Click · The Code Artist

A ~15 minute animated documentary built in Manim Community v0.22.0, narrated by Edge TTS
(`en-US-GuyNeural`, rate `+5%`, volume `+0%`) and synced word by word through manim-voiceover bookmarks.

---

## Project layout

```
the_code_artist_google_journey/
├── main.py               # imports all 10 scenes; render through this file
├── build.py              # render → join → music mix → loudness → final export
├── thumbnail.py          # thumbnail mock (still frame)
├── narration.py          # the full script, one entry per voiceover block, with bookmarks
├── theme.py              # palette, fonts (Windows first, safe fallbacks), type scale
├── audio_config.py       # voice lock, music bed, ducking, SFX slots, loudness target
├── manim.cfg             # 1920×1080, 60 fps, background colour
├── requirements.txt
├── services/
│   └── edge_tts_service.py   # EdgeTTSService: exact voice, retries, raises, never silent
├── components/
│   ├── core.py           # text, panels, glows, icons, Text based live counter
│   ├── browser.py        # BrowserWindow, URLComponent, CacheVault, GoogleLikePage
│   ├── network.py        # Computer, Router, NetworkPacket, ConnectionLine, DNSNode
│   ├── servers.py        # ServerRack, DataCenter
│   ├── diagrams.py       # CodePanel, Timeline, Certificate, ResponsePackage, ChapterTag, Logo
│   ├── globe.py          # 3D wireframe globe with dotted continents
│   └── handoff.py        # shared first/last frames so chapters cut together seamlessly
├── scenes/
│   ├── base.py           # CodeArtistScene (2D, moving camera) + CodeArtist3DScene
│   ├── opening.py        # 1  OpeningHook
│   ├── browser.py        # 2  BrowserNavigation
│   ├── dns.py            # 3  DNSResolution
│   ├── networking.py     # 4  InternetRouting (ThreeDScene globe → 2D topology)
│   ├── security.py       # 5  SecureConnection
│   ├── http_request.py   # 6  HTTPRequest
│   ├── servers.py        # 7  ServerInfrastructure
│   ├── response.py       # 8  HTTPResponse
│   ├── rendering.py      # 9  BrowserRendering
│   └── conclusion.py     # 10 FinalRecap
├── tools/script_report.py    # word counts + runtime estimate
└── assets/
    ├── audio/            # put licensed music / sfx here, then reference in audio_config.py
    └── images/thumbnail_mock.png
```

The chapter 6 file is `http_request.py` rather than `http.py` so it can never shadow Python's
`http` module, which aiohttp (used by edge-tts) imports.

---

## Install

You need Python 3.13, FFmpeg on PATH, and internet access the first time each narration block
is synthesised (audio is cached after that). **No LaTeX install is needed.** Every label, number
and countdown uses `Text`, not `MathTex`.

**Windows (PowerShell)**

```powershell
winget install Gyan.FFmpeg
cd the_code_artist_google_journey
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -r requirements.txt
```

**Ubuntu / Debian**

```bash
sudo apt install ffmpeg libpango1.0-dev libcairo2-dev pkg-config
cd the_code_artist_google_journey
python3.13 -m venv .venv && source .venv/bin/activate
pip install -U pip && pip install -r requirements.txt
```

`audioop-lts` is there because Python 3.13 removed `audioop`, which pydub (a manim-voiceover
dependency) still imports. A "SoX could not be found" warning at start up is harmless here.

Check the script length any time:

```bash
python tools/script_report.py
```

---

## Render

Always render through `main.py` so the project imports resolve.

**One chapter, quick preview (480p15):**

```bash
manim -pql main.py DNSResolution
```

**One chapter, final quality (1080p60):**

```bash
manim -qh main.py DNSResolution
```

Scene names: `OpeningHook`, `BrowserNavigation`, `DNSResolution`, `InternetRouting`,
`SecureConnection`, `HTTPRequest`, `ServerInfrastructure`, `HTTPResponse`, `BrowserRendering`,
`FinalRecap`.

**The whole film, joined, mixed and exported:**

```bash
python build.py                 # 1080p60 → build/the_code_artist_google_journey.mp4
python build.py -q m            # 720p30 preview of the full film
python build.py --scenes SecureConnection HTTPRequest   # re-render two, re-join all
python build.py --skip-render   # re-join + re-mix existing renders only
python build.py --music assets/audio/your_track.mp3     # one-off music override
```

What `build.py` does:

1. Renders each chapter with `python -m manim render`.
2. Refuses to continue if any chapter has no audio track (no silent video, ever).
3. Joins chapters with the FFmpeg concat demuxer. Video is stream-copied, audio re-encoded
   to AAC 192k so the seams are clean.
4. If music is configured, loops it under the narration, fades it in and out, and ducks it with
   `sidechaincompress` keyed off the voice.
5. Normalises loudness to −14 LUFS (YouTube's reference) and writes a fast-start MP4.

**Manual join, if you prefer doing it yourself:**

```bash
# concat.txt lists one line per chapter in order:  file 'media/videos/main/1080p60/OpeningHook.mp4'
ffmpeg -f concat -safe 0 -i concat.txt -c:v copy -c:a aac -b:a 192k narrated.mp4
ffmpeg -i narrated.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy -c:a aac -b:a 192k final.mp4
```

**Render one scene at a time.** All chapters share one voice cache index
(`media/voiceovers/cache.json`), and two Manim processes writing it at once can corrupt it.
`build.py` already renders sequentially.

**Render time.** 60 fps in Cairo is roughly twice the cost of 30. If a full build is too slow on
your machine, set `frame_rate = 30` in `manim.cfg`; nothing else needs to change.

**Thumbnail mock:**

```bash
manim -s -r 1280,720 thumbnail.py Thumbnail      # → media/images/thumbnail/
```

---

## Voiceover rules (enforced in code)

* `EdgeTTSService` refuses any voice other than `en-US-GuyNeural`.
* It retries network failures 5 times with backoff, then raises `EdgeTTSError` with the reason.
  It never swaps voices and never returns silence.
* Bookmarks are stripped before synthesis. Edge's word boundary events are mapped back onto the
  clean text, so `self.at("mark")` fires on the exact spoken word.
* Audio is cached in `media/voiceovers/`. Delete that folder to force fresh synthesis.
* Captions are not burned into the video (`create_subcaption=False`).

## Music and sound effects

Open `audio_config.py`:

* `MUSIC_PATH`: set to a licensed track in `assets/audio/`. `None` builds narration only.
* `MUSIC_VOLUME_DB`: bed level before ducking. −22 dB sits well under GuyNeural.
* `MUSIC_DUCK_RATIO`: how hard the music dips while the voice speaks.
* `SFX`: whoosh, keypress, ping, lock and pulse slots. Scenes already call
  `self.sfx("whoosh")` and friends at the right moments; a `None` slot is simply skipped.

Search terms that find the right mood in royalty-free libraries: *ambient tech documentary*,
*minimal electronic pulse*, *futuristic underscore*, *data flow ambient*.

---

## How the chapters connect

Each chapter ends on the exact frame the next one starts from (`components/handoff.py`), so the
hard cuts disappear:

| Ends with | Next chapter opens on |
|---|---|
| Camera pushed into the address bar | the same push, pulling out |
| `google.com` hostname, centred, purple | the hostname asking "where is it?" |
| The resolved `142.250.x.x`, centred | the IP becoming a point on the globe |
| Client and server, left and right | the TCP handshake between them |
| Glowing TLS tunnel | the request travelling through it |
| The server grown to fill the frame | the camera pulling back into the data hall |
| The response package, centred | the package travelling home |
| The HTML layer becoming a code panel | that HTML parsed into the DOM |
| The finished search page | the same page, typed again for the recap |

---

## Technical accuracy notes

Things the script deliberately gets right, so you can defend them in comments:

* DNS: browser and OS caches first; a recursive resolver; root → TLD → authoritative as
  referrals; A vs AAAA; TTL; and that most lookups are answered by caches without touching every
  tier. 142.250.x.x and 2607:f8b0:x::x are labelled illustrative on screen.
* `203.0.113.7` is from the RFC 5737 documentation range, so no real person's address appears.
* HSTS: Google is on browsers' built in preload list, so typing `google.com` goes straight to HTTPS.
* Typing `google.com` commonly gets a 301 to `www.google.com`; the script says "often".
* TLS: certificate checks (signature chain, name, dates), proof of private key possession, key
  agreement producing a shared secret that is never transmitted, symmetric session encryption,
  and integrity protection. It never claims every message is encrypted with the public key.
* TCP + TLS is presented as the traditional path; HTTP/3 over QUIC on UDP as the modern option;
  connection reuse can skip all of it.
* The HTTP/1.1 request is labelled illustrative; HTTP/2 and HTTP/3 binary framing is shown.
* Chapter 7 carries an on-screen disclaimer: a conceptual model, not Google's architecture.
* Rendering: DOM, CSSOM, render tree (HEAD excluded), layout, paint, compositing, with a note
  that engines overlap these stages and JavaScript can trigger them again.

---

## Quality-control checklist

Watch the final export once straight through, then scrub chapter by chapter.

**Audio**
- [ ] Every chapter has narration; no silent stretches over ~2 s except the logo outro.
- [ ] The voice is GuyNeural throughout (no Microsoft default voice anywhere).
- [ ] No sentence is cut off at a chapter boundary.
- [ ] Music (if used) never competes with the voice; ducking is audible but smooth.
- [ ] Integrated loudness ≈ −14 LUFS, true peak below −1 dBTP.

**Sync**
- [ ] Ch1: the ripple fires on "Enter"; each of the six steps appears on its verb.
- [ ] Ch2: each URL part lifts out as it's named (protocol, hostname, path, query).
- [ ] Ch3: root, TLD, authoritative and record appear on their words; TTL countdown on "time to live".
- [ ] Ch5: SYN, SYN-ACK, ACK arrows match the words; certificate fields highlight on cue.
- [ ] Ch6: method, path, version and each header highlight on cue.
- [ ] Ch9: each pipeline stage in the top strip lights as it's explained.

**Visuals**
- [ ] No overlapping labels, especially DNS cards, routing table and code annotations.
- [ ] Nothing clipped at frame edges at 1080p (check the right edge in ch6 and ch8).
- [ ] The chapter tag never collides with titles.
- [ ] Hand-off frames match across every cut (see table above).
- [ ] Globe continents read clearly while the camera turns.
- [ ] Code text is crisp and sits above its panel in every chapter.

**Accuracy and safety**
- [ ] "Illustrative" labels visible on example IPs, the HTTP request, and the response.
- [ ] Ch7 disclaimer visible for the whole infrastructure section.
- [ ] The search page is the original "Search" wordmark, not Google's logo or UI assets.

**Export**
- [ ] 1920×1080, 16:9, 60 fps (or 30 if you changed it), H.264 + AAC.
- [ ] Total runtime close to 15 minutes.
- [ ] Brand logo and subscribe card present at the end.

---

## Thumbnail concept

**The moment.** Pressing Enter. A giant white `google.com` address bar, tilted for energy, with a
glowing amber ENTER key at its end and a cursor slamming into it. An amber shockwave and light rays
explode from the keypress.

**The reveal.** Out of that burst fly the things the video explains, each with a speed streak:
a DNS card, numbered packets, a padlock, a `200 OK` badge, an envelope, a server rack and `</>`.
Objects near the burst are small, objects near the edges are big, so they feel like they're flying
at the viewer.

**Text.** "WHAT REALLY" in white over a huge "HAPPENS?" in amber, both with thick black outlines,
slightly tilted, top left. Nothing else.

**Why it works.** One focal point (the amber key, the brightest thing in frame), warm against cool
contrast, real depth, and a question the viewer already half asks. It still reads at phone size
because the bar, the key and the headline are all oversized.

**Upgrade path.** Add a real face reacting (wide eyes, lit amber from the burst) at the right edge,
in place of the server rack. `assets/images/thumbnail_mock.png` is the comp; `thumbnail.py` regenerates it.
