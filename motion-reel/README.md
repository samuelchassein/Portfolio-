# Maison Sensa — Motion Reel (30 s)

A 30-second motion-design showreel built around the brand of
[maison-sensa.netlify.app](https://maison-sensa.netlify.app/).

**Version 45 s (recommandée) :** [`maison-sensa-motion-reel-45s.mp4`](./maison-sensa-motion-reel-45s.mp4) — same first 24 s, then an 18-second web section built from real captures of the site.

![poster 45s](./poster-45s.jpg)

| Time | Web section (45 s cut) | What it shows |
|---|---|---|
| 24–27 s | Navigation & hero | typed URL, nav hover underlines, CTA highlight, animated callouts |
| 27–31.5 s | Scroll storytelling | real scroll footage of the home page, chapters (hero parallax, manifesto, deux espaces), scroll rail |
| 31.5–35.5 s | Pinned section | the 400 vh families section stepping through Frais → Floral → Boisé → Ambré, focus brackets |
| 35.5–38.5 s | 6-page tour | Diagnostic, Atelier, Boutique, product page, 360° visit, gift card, with beat-synced clicks and page wipes |
| 38.5–40.6 s | Responsive | desktop + phone mock-up scrolling in sync |
| 40.6–42 s | System | wall of pages: "Un site, un système." |
| 42–45 s | Signature | logo lock-up and credits |

**Version 30 s:** [`maison-sensa-motion-reel.mp4`](./maison-sensa-motion-reel.mp4) — 1920×1080, 30 fps, H.264 + AAC, original synthesized soundtrack (120 BPM, cuts locked to the beat).

![poster](./poster.jpg)

| Time | Scene | Techniques shown |
|---|---|---|
| 0–3 s | Intro — a perfume drop falls and ripples into the logo | physics easing, letter-tracking, mask reveal |
| 3–7 s | Manifesto — "Une odeur peut faire revenir un souvenir…" | kinetic typography, word staggers, iris wipe |
| 7–11 s | La Maison — storefront → boutique | photo motion (Ken Burns), shutter and split reveals |
| 11–17 s | Les familles olfactives — Frais, Floral, Boisé, Ambré | color system, diagonal wipes, fake-3D bottle turn, rolling counter, particles |
| 17–21 s | L'Atelier Signature | arch mask (from the site's arches), line draw-on, animated data counters, button fill |
| 21–24 s | La Boutique | product choreography with overshoot springs, price count-ups, marquee |
| 24–27 s | Web | browser mock, typed URL, scroll storytelling with motion blur, cursor click |
| 27–30 s | Signature | logo lock-up and credits |

A HUD frame runs through the whole reel: corner ticks, section labels, timecode and a progress bar.

## Re-rendering

Everything is drawn in code on a single `<canvas>` (`src/reel.html`, which exposes `renderAt(t)`).

```bash
cd src
python3 -m http.server 8765 &        # serve the page so the canvas can export frames
python3 music.py                     # -> music.wav (numpy only)
node render.js full                  # -> video.mp4 (Playwright + ffmpeg), 45 s cut
# the 30 s cut is reel-30s.html + music-30s.py (set the frame count in render.js to 900)
ffmpeg -i video.mp4 -i music.wav -c:v copy -c:a aac -b:a 256k -shortest out.mp4
```

To change the credit name, edit `AUTHOR` / `AUTHOR_DISPLAY` at the top of `reel.html`.
