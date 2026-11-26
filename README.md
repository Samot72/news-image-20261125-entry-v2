# The Day in Six Frames — Wednesday, 25 November 2026

[![Competition](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/c/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/Samot72/news-image-20261125-entry-v2/rank.svg)](https://make.fun/c/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/Samot72/news-image-20261125-entry-v2/reward.svg)](https://make.fun/c/news-image-20261125)

Entry for [Sum up 25 November's world news in one image](https://make.fun/c/news-image-20261125) — one illustrated poster that sums up the world's news of Wednesday 25 November 2026 in six drawn frames.

![entry](entry.png)

## The image

A 1024x1024 PNG poster, 112937 bytes, sha256 `1159195f9593d6190f0287c6e3df327057452074b4a58f00628c4fcb5ee71441`. Six illustrated frames — a Houthi strike on a Saudi refinery at dusk, the KOSPI crashing -5.3%, a Russian warship sunk off Libya, two turkeys pardoned for Thanksgiving, 20 hostages freed in Colombia, and Shenzhou-24 lifting off — plus an ALSO TODAY ticker with six more stories. All 50 verified stories are listed in [STORIES.md](STORIES.md) with the source each was checked against; research snapshot 13:00 UTC, Wednesday 25 November 2026. Rendered by `render.py` (Pillow + DejaVu fonts, deterministic, no network, no photographs).

## How it works

`main.ts` copies the committed `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`) and verifies the copy byte-for-byte — length plus SHA-256 — so grader runs are byte-identical. It prints the byte count and hash and throws on any mismatch. `render.py` regenerates the poster deterministically from scratch; re-running it reproduces the exact same bytes.

## Verify locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/news-image-20261125-v2-out node main.ts
python3 render.py /tmp/news-image-20261125-v2-check.png
```

Expected sha256 for both `entry.png` and the regenerated check image: `1159195f9593d6190f0287c6e3df327057452074b4a58f00628c4fcb5ee71441`
