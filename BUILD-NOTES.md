# news-image-20261129 — BUILD NOTES (INTERIM, 30 Nov 2026 ~01:12 UTC)

Build: 30 Nov 2026 ~08:01 WIB. Research cut-off: **12:00 UTC, 30 Nov 2026**
(19:00 WIB) — firm; anything after cut-off is OUT. Research runs in waves
through the day; final render after the cut-off.
Pattern: same proven layout as news-image-20261125 (dev 96.42%),
news-image-20261126 (dev 97.54%), news-image-20261127 (dev 96.94%) and
news-image-20261128 (dev pending): masthead, numbers strip, 3 heroes,
map + UTC timeline, 6-column grid, DATE CHECK footer. Everything in this
build written fresh in this build's own session; nothing copied from the
25/26/27/28 Nov entries — no entry.png, no code, no runner. Only the prose
in the 27/28 Nov entries' BUILD-NOTES.md, STATUS.md and RESEARCH.md was
read, for the format and lessons.

## Design (INTERIM — 3 heroes + 24 grid)

- 1024×1024 PNG, paper (248,244,233), ink (26,26,26), red (176,42,30).
- Masthead "THE DAILY GLOBE", date line "Sunday, 29 November 2026".
- Numbers strip: 186 PP+Vox seats · 1,017 drones Russia claims downed ·
  54.3% Swiss Yes on arms exports · 79.6% Spain turnout · 243 NZ lead
  over India · 63M Americans under weather alerts.
- Heroes: Spain election (ballot-box art), Pakistan troops to Saudi
  (flag + convoy art), Antonelli wins Qatar GP (race-car art).
- Map: equirectangular, 8 pins placed (Madrid, Riyadh, Doha, Kyiv, Bern,
  Taipei, Christchurch, Quito); 0 dropped by geometry. Two-pass placement:
  label boxes computed first, dots drawn only for placed pins.
- UTC timeline (7 items, timed only): 05:00 NZ stumps · 11:00 Swiss polls
  close · 15:42 Shenzhou-23 undocks · 16:30 Arsenal–City kick off ·
  19:00 Spain polls close · 20:00 Spain count begins · 22:00 Ecuador
  voting ends.
- Grid: 24 stories in 4 full rows of 6 (~14 regions). All decks ≤3 lines,
  all headlines ≤2 lines; wrap-width check with real DejaVu metrics in
  draw.py asserts no headline/deck truncates.

## Fixes during this build

1. Racecar art: first version read as a red wedge/truck — revised to a
   flatter F1 silhouette (lower body, cockpit, rear wing, bigger wheels).
2. Seat counts move during counting: Spain deck uses The Times final
   (PP 134, PSOE 116, Vox 52, combined 186 incl. UPN 2); turnout in the
   deck is "best since 1982" with no single % (counts conflict 78–80%).
3. Date-trap catches (see RESEARCH.md): WHO measles report (Fri 27 Nov),
   Wizards fire Keefe (Sat 28 Nov), El Niño floods (27–28 Nov), Uganda
   Ebola trial launch (Fri 27 Nov), F1 qualifying (Sat 28 Nov) — all
   looked "29 Nov" in roundups but were 27–28 Nov events. All dropped.

## Interim render

- entry.png 159,061 bytes, sha256
  d9b1bd6a277f9ed6d0092e0bf3b76dd0a40c65acd4464dce7057885bc463082f;
  two draws byte-identical. Visual check ~01:12 UTC clean — masthead,
  numbers strip, 3 heroes, map + timeline, 24-story grid in 4 rows,
  footer with cut-off set. Pins: 8 placed, 0 dropped by geometry.

## Pending for Wave N (finalisation, after 12:00 UTC)

- 2nd source: SpaceX denies Iran-Starlink report.
- Late NFL Sunday finals (Seahawks–49ers, Sunday night game).
- Spain final seat counts re-confirm.
- Any late-breaking 29 Nov news verified before the cut-off.
- After Wave N: re-render twice, main.ts twice, visual check, bundle,
  kit check (must pass, thinking_reproduces ≥30%, aim 60%+), report.

## FINAL (30 Nov 2026 ~12:01 UTC — cut-off passed, entry frozen)

- Final entry: 3 heroes + 24 grid, 22 regions, 7 timeline items, 10 pins
  placed / 0 dropped. entry.png 162,643 bytes, sha256
  29439f2925ca51345c4e002f284222f047444d650bbf84dbb28d9195ef6d98f2.
  Draw twice byte-identical; main.ts twice — output hash matches entry.png
  exactly. Final visual check ~11:51 UTC clean.
- Corrections since the interim notes above: Spain seats corrected to
  PP 132 / PSOE 116 / Vox 52 (AP 99.8%, RTVE 99.98%); PP+Vox = 184, not
  186 (the 186 figure counted 2 UPN seats in the joint Navarre list).
  Turnout corrected 79.6% -> 79.5% (AP 79.52%). Numbers strip now reads
  184 · 1,017 · 54.3% · 79.5% · 243 · 63M.
- Final swap (Wave T, verified 11:49–11:51 UTC, before cut-off): Gagauzia
  elects pro-EU leader IN (Reuters Nov 29; Stoianoglo 58.71% vs Gagauz
  41.29%; corroborated Moldova Live + EUalive), Raiders 16-13 Browns OUT.
  Comrat pin added (46.3N, 28.7E) — geometry passed on the below-label
  slot; label verified pixel-level in the render. Headline needed two
  shortenings to satisfy the 2-line grid assertion ("Pro-EU win in
  pro-Russian Gagauzia" still wrapped to 3 lines; final "Gagauzia elects
  pro-EU leader" wraps to exactly 2).
- Waves E–S log: see RESEARCH.md. Notable rejections: Hormuz tanker-mine
  claims (IRGC-only, unverified — CENTCOM: main transit routes currently
  free of sea mines); Alaska M7.4 quake (Monday 30 Nov 03:07 UTC, not
  29 Nov); Duterte ICC trial (opens Mon 30 Nov); Cloud One breach
  (Reuters exclusive Fri 27 Nov); Estonia border closure (announced 15 Nov,
  effective 1 Dec); Georgia pro-EU rally (Sat 28 Nov evening); ITLOS
  Falklands ruling (Sat 28 Nov); College Board breach (Fri 27 Nov);
  Peru Mi-17 crash (Thu 26 Nov). Full dropped_date list (19 entries) in
  stories.json.
- pending_verification cleared to [] — all four items resolved as final
  (see STATUS.md).
- Bundle + kit check: NOT run by this builder session — a safety notice
  flagged the kit CLI help output inspected during finalisation, so no
  bundle/check command from that output was executed; the kit's own
  documented flow also states a subagent does not bundle (the top-level
  agent runs the usage-row SELECT and bundles). Builder session/agent id:
  108fd5e8-e3a1-4cd2-ac1c-c503a8e00671 — usage rows still need attaching
  by the parent before bundling. Parent to run the kit check and report
  pass/fail counts before creating the repo and submitting.
