# Maison Sensa — Motion Reel (30 s)

A 30-second motion-design showreel built around the brand of
[maison-sensa.netlify.app](https://maison-sensa.netlify.app/).

**Video:** [`maison-sensa-motion-reel.mp4`](./maison-sensa-motion-reel.mp4) — 1920×1080, 30 fps, H.264 + AAC, original synthesized soundtrack (120 BPM, cuts locked to the beat).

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
node render.js full                  # -> video.mp4 (Playwright + ffmpeg)
ffmpeg -i video.mp4 -i music.wav -c:v copy -c:a aac -b:a 256k -shortest out.mp4
```

To change the credit name, edit `AUTHOR` / `AUTHOR_DISPLAY` at the top of `reel.html`.
