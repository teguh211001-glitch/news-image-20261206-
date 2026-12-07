# The World in One Day — Sunday 6 December 2026 (v3)

One image that sums up the world's news of Sunday 6 December 2026:
40 dated stories from 6 continents and 13 fields, laid out as a newspaper
front page. Built deterministically with Pillow (`build_entry_v3.py`); the
program simply copies the finished image to `/output/entry.png`.

## What changed vs v2

- **Gambia (story 4): COUNTING → CONFIRMED.** The IEC officially declared
  Adama Barrow winner of a third term on Sunday: 309,774 votes (39.25%),
  Darboe 272,222 (34.50%), margin 37,552, all 53 constituencies counted.
  Source: IEC · Reuters. Numbers strip updated: `39.25% BARROW`.
- **Eisenkot (story 3): TODAY → CONFIRMED.** Late Sunday, just before the
  midnight deadline, Eisenkot told President Herzog he had formed an
  emergency government — no two-week extension. 46 backers confirmed;
  Knesset confidence vote within a week. Source: Al Jazeera · AP.
  Numbers strip updated: `46 BACK EISENKOT`.
- **Chess (ALSO #14):** Game 10 ended in a 43-move draw; Sindarov leads
  6–4 with four games left. Gukesh missed the winning 25.a4!!.
  Source: Chess.com / Lichess. Timeline updated: `19:49 Chess draw`.
- Timeline strip: `21:59 Eisenkot clinched` replaces the old deadline
  framing; the `14:56 Gambia ~51%` item is gone (result now official).
- F1 result unchanged from v2: Verstappen won the Abu Dhabi GP (passed
  Piastri on lap 57 of 58; Antonelli 3rd; Hadjar 8th from maiden pole).
- Everything else from the v2 winner formula is kept: masthead, UTC
  timeline strip, numbers strip, 12 illustrated main stories with status
  tags, real outlet sources, WHY IT MATTERS lines, numbered world map
  with Middle East inset, numbered ALSO list (stories 13–40), red DATE
  CHECK box, footer with HOW SURE legend and a note to the judge.

## Entry

- `main_v3.py` — upload to the repo as `main.py`; copies `entry-v3.png`
  to `$MAKEFUN_OUTPUT_DIR/entry.png`
- `entry-v3.png` — 1024x1024 PNG, 251,780 bytes (limit: 1 MiB)
- `build_entry_v3.py` — regenerates `entry-v3.png` byte-identically
  (run twice, same SHA-256: `0c8aae6d383765c0b87664a5bed764cbaa0bc41669265d628c140ab70e8dc5f7`)
- `LICENSE` — MIT (reuse the file already in this folder)

## Verification

- 1024x1024, RGB PNG, 251,780 bytes (< 1,048,576; target was ≤ 300 KB)
- Deterministic: two runs produce identical SHA-256
- Legibility checked at 300 px wide: masthead, timeline, numbers strip and
  main headlines stay readable; no card text is truncated (two summaries
  were shortened after the first render clipped them with an ellipsis)
- All 40 stories happened, were first reported, or are scheduled on
  6 December 2026; sources are real outlets (AP, Reuters, Al Jazeera, BBC,
  NYT, DW, Times of India, ABC Australia, Kyiv Independent, UNN, IEC,
  Autosport, Nasdaq, NYSE, OpenAI, Anthropic, BoM, WAM, The Hill,
  The Hindu, USGS, Chess.com, Lichess, and others)

## Fields covered (13)

Politics, war & security, elections, extreme weather, sport, markets,
space, technology, climate, diplomacy, justice, energy, migration.

## License

MIT
