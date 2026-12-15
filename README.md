# charcode — String ⇄ Integer

A tiny, fully client-side tool that turns ASCII text into one big integer (and back).
Each character's code point becomes one base-128 digit. Runs entirely in the browser
using `BigInt` — no backend, no build step, nothing is sent anywhere.

> charcode is not encryption. It's just positional number representation.

## Deploy on Render (Static Site)

**Option A — Blueprint:** push this repo to GitHub/GitLab, then in Render choose
**New → Blueprint** and select the repo. `render.yaml` does the rest.

**Option B — Manual:** **New → Static Site**, connect the repo, then set:

| Setting            | Value    |
| ------------------ | -------- |
| Build Command      | *(empty)* |
| Publish Directory  | `public` |

## Local preview

Just open `public/index.html`, or run `python3 -m http.server -d public 8000`.

## Notes

- ASCII only (code points 0–127).
- Leading NUL characters (`\x00`) can't be preserved, because leading zero digits vanish in an integer.
