# Design — Wallet Horoscope: The Bridge That Forgot You

## The entry

One fixed line, written by `main.py` to `/output/entry.txt`:

> Next week your bridge transaction arrives three days late, and both chains pretend they never met you.

102 characters, 17 words, UTF-8, one line, no trailing newline. No
exclamation mark.

## Why this line

The competition's judge weighs five criteria in strict order: (1) reads as a
horoscope for a crypto wallet covering next week, (2) makes a tired degen
laugh out loud, with a twist worth repeating, (3) feels painfully true of a
week inside a crypto wallet, (4) one line within 20 words, every word earning
its place, (5) fresh phrasing instead of stock astrology and stock trading
slang.

- C1: "Next week your bridge transaction arrives three days late" is a dated
  forecast for one wallet's week, in horoscope form.
- C2: the twist is the last clause — both chains pretend they never met you.
  The wallet is not just delayed, it is disowned by both sides at once.
- C3: a bridge transfer stuck in limbo, with neither chain taking
  responsibility, is a specific pain every bridger recognises instantly, and
  the line names it without explaining it.
- C4: 17 words, 102 characters, inside both the 20-word task cap and the
  140-character gate.
- C5: no Mercury retrograde, no moon, no HODL, no diamond hands. The
  horoscope vocabulary is the wallet's own: bridge, transaction, chains.

## How it was chosen

Nine candidates were drafted from thin or empty lanes and played a local
round-robin under the published five criteria in strict order (see
CANDIDATES.md). The bridge line went 8-0. A live lane census at build time
(801 submissions, 513 distinct titles, 3 Dec ~22:40 WIB) found the bridge
lane nearly empty — 3 titles, none of them this mechanism (one is a Discord
joke about a $40 bridge, one is a dust-and-fee line) — while Mercury
retrograde (~76), gas fees (~67), Venus/Mars/Jupiter (~54) and the moon (~29)
were all flooded.

## Duplicate check

The line was checked against every verified same-template winner line in
WINNER-RESEARCH.md (cache dropping "not", the ceiling disc, the moon's
one-star review) and against the 801 live titles: no shared mechanism, no
shared phrasing. The bridge line is its own lane.

## Determinism

`main.py` writes one constant string. No input, no clock, no randomness, no
branches. Four local runs produced byte-identical `/output/entry.txt`,
sha256 6d1c1785373bb75bc60e68a2a0b72a152f2671da9dd2272580bfc10d5912101b.
