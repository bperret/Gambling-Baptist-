# Changelog

Shipped changes to the Gambling Baptist app, newest first. Dates are when the change went live. Details live in `HANDOFF.md`; this file says what changed and why.
History before Nov 18, 2026 was not logged here; see `git log` on `app-source` and the dated rules in `HANDOFF.md`.

## 2026-12-11 (bracket fix)
- **Fix:** the Playoff Simulator showed "This page did not load" after some picks (Benton hit it). The greedy projected seeds could leave a seed empty when every team likely to hold it had already taken another seed, for example after "wins out". The bracket then scored a missing team. Now an empty seed takes the unused team most often there. Live for about 35 minutes (10:52 to 11:27 AM).
- New in the stress test: every quick path for every team, then every single pick, with edit rights on. Checks run: bracket, land. Did You Know rotated (`DYK_SEED` 80).

## 2026-12-11 (brackets)
- **Projected Brackets on the Playoff Simulator (Benton):** a playoff bracket and a toilet bowl bracket under "Pick the games", recomputed with every pick. Each shows the most likely seeds (`seeds`, taken greedily so no team holds two), then the favorite moving on in every game; each percentage is that pairing's own chance (`pair`: from the runs where it happened, 300 or more, else 3,000 fresh draws). Tables under each give every team's chances across all runs: Bye, Wk 16, Final, Title; and In it, Lid game, Lid. A Chance of this seed line shows under Week 15 games while Week 14 can still move the seeds.
- **Toilet bowl simulated** in Sleeper's toilet mode (`toilet` now on each season; on when any finished season ran it): 8v9 and 7v10 in Week 15, 12 and 11 wait in Week 16, the lower score moves on, and the lower score in Week 17 takes the lid. Best lineups, same scoring as Playoff Strength.
- **Lid odds** on the simulator's hero card and table now come from the toilet bowl, not last place in the regular season. The explainer says so.
- One bracket engine: `exodusData` builds `bracket(orders, injuries, n)` and keeps today's run as `br0`. Playoff Strength's title odds come from it and are unchanged to the last digit (the toilet bowl draws from its own generator). `playoffPicture` now keeps each run's whole standings order, not only the top 6. With picks, the brackets run 5,000 times (`LAND_BR_N`), about 0.85 s a tap in the workspace.
- After Week 14 is scored and before Week 15 is, the simulator page shows the brackets alone with the seeds set (it said "come back next fall" before). Once Week 15 is scored, Playoff Strength stops and so do the brackets, as before.
- New check: `checks/bracket.js` (3 widths, a tap, sums, game counts, title odds match Playoff Strength). Checks run: bracket, land, pews plus exodus_recheck, nav, views, engine_check, and a made-up final Week 14 for the seeds-set page. Did You Know rotated (`DYK_SEED` 79).

## 2026-12-11
- **Regular-season odds calibration (Benton):** `playoffPicture` now pulls each week's roster forecasts toward that week's league average by `RE_PULL` = 0.65 before drawing scores. Injury effects drawn in a simulation stay whole. This feeds the Playoff Picture, What's at Stake, the Playoff Simulator leans, and the bye odds that Playoff Strength's bracket starts from. Playoff Strength's bracket scoring is unchanged.
  - Why: a backtest reran the real engine from Weeks 5, 7, 9 and 11 of 2026 (later scores, trades, projections and trade values removed; calls removed; players who missed the cut week counted as Out) and scored it on Weeks 6 to 13. Real gaps were 0.58 to 0.70 of the forecast gaps, and the odds needed a pull of about 0.45 toward 50% (pooled). Playoff Strength already acts like a 0.65 pull through its 1.4 spread, duds and injuries; a bracket with gaps cut to 0.58 to 0.63 gave title odds within 1.5 points of it.
  - After: 1 to 2 weeks ahead, the stretch factor moved from 0.77 to 1.01 (1.00 = right) and the Brier score stayed 0.231 (coin flip 0.250). This fit and test use the same 2026 weeks, so recheck next season.
  - Effect today: Week 14 Benton over bamahof 80% to 71%, Tristan over JukingGentile 86% to 76%. Benton's bye 91% to 87%; title 32.4% to 31.8%.
  - Playoff Picture explainer says so. Backtest scripts saved in `checks/backtest/`.
- Checks run: land, pews plus exodus_recheck, engine_check, nav, views, backtest. Did You Know rotated (`DYK_SEED` 78).

## 2026-12-10
- **Gleanings (second publish):** Week 13 Pitcher List roundup (13 game pages, read by Claude) and The Endzone View Week 13 recap (text from Benton) replace the Week 12 `pl` and `ez` lines: 104 player notes and 11 team notes. Facts already in the Week 13 Late-Round or Dec 10 newsletter lines were left out; writer opinions and add/drop or start/sit calls were skipped. Every Gleanings line is now Week 13. `tools/notes_2026_w13.py` (replaces `pl` and `ez` only). Did You Know rotated (`DYK_SEED` 77). Checks: glean, views.
- **Gleanings:** Late-Round Week 13 data dump (JJ Zachariason, Dec 7; PDF from Benton) replaces the Week 12 `lr` lines: 83 player notes and 10 team notes (LAR, CIN, TEN, WAS, NO, SF, MIA, PHI, NE, PIT). `tools/lr_2026_w13.py` replaces `lr` only; the Week 12 `pl` and `ez` lines stay until new editions arrive.
- **Gleanings:** The FF Newsletter of Dec 10 (games through Week 13; PDF from Benton) replaces the Dec 3 issue: 54 player notes and 7 team notes (KC, CIN, HOU, CLE, MIN, PIT, LAC). Facts already in the Late-Round notes were left out. Skipped: Waiver Weapons advice (kept Mendoza's facts), the Browns defense waiver note, the Week 14 matchup table, injury-status commentary, highlight clips, and trivia. `tools/nl_2026_w14.py`.
- Benton also re-sent the Dec 3 newsletter PDF; it was already loaded on Dec 5, so nothing changed for it.
- Checks run: glean (all scopes, both themes, 3 widths), views. Did You Know rotated (`DYK_SEED` 76).

## 2026-12-07
- Pre-MNF export loaded by Benton (drop zone, 4:12 PM); Monday Night Vigil open.
- **Commissioner's calls (Benton's review):** Davante Adams, Rico Dowdle, Kenny Gainwell out for the season; Loveland 16; Tuten, Jeremiyah Love, Jayden Daniels, Deebo Samuel 15; Tee Higgins, Cam Skattebo 14. Bowers, Omar Cooper Jr., Strange, Aiyuk not addressed (calls spent, count as healthy with the tag).
- Scrubbed spent calls for players who returned in Week 13: Purdy, Watson, Jacobs, Walker, Harvey, Croskey-Merritt, Kincaid, Addison, Boston. `EX_CALLS` now one entry a line, 25 entries.
- Fix: the first Dec 7 publish (edited live, not built from `src/`) nested the five new calls inside Boston's entry, so the engine missed them for about 3 minutes. Republished flat and verified by evaluating `EX_CALLS` from both page copies.
- Those two publishes edited the live page directly; synced to `src/` here.
- Week 13 final export loaded by Benton (drop zone, 10:42 PM). Sleeper still reports Week 12 as the last scored week, so Week 13 sits in `live` until Sleeper scores it; the Recap, standings, and Book of Numbers pick it up from the next export after that.
- `hurt.json` refreshed through Week 13 (317 player flags that week).
- **Week 13 scored from the final live block (Benton: "the scores are final"):** copied `live.rows` into `matchups["13"]`, set `last_scored_leg` 13, dropped Week 13 from `schedule`, and marked it with `scoredFromLive`. Standings, Recap, sermon, playoff odds, Power Rankings, and the Book of Numbers now run through Week 13. Sleeper's Week 13 usage and stat lines (`projections.act`, `usage`) are not in the export yet, so Week 13 absences in the Book of Numbers count as none, and player curves stop at Week 12, until the next export replaces the file. Stat corrections land then too.
- `checks/book_recheck.py` reads a week with no stat lines as empty instead of failing.
- Checks run: tiles, sermon, trends (recheck 82/82), pews plus exodus_recheck, land, revelation, engine_check, book (recheck through Week 13), views, plans plus gates; a real-data Vigil and Recap load at Monday 11:15 PM and Tuesday 9 AM had no errors. `vigil_fixture.py` needs Week 13 stat lines and was skipped; Vigil code is unchanged.
- Did You Know rotated (`dykBump` 35, 36 from the direct publishes; `DYK_SEED` 74, then 75).

## 2026-12-05
- **Draft grades on points after the deadline (Benton):** once trades close, the current season's Draft Grades use points per game by position rank (the past-season method) instead of the locked trade values, with a note saying so. Sleeper injury status still marks "among thorns." New "Why these grades differ from the Book of Numbers" explainer on the 2026 draft page, linking to it. Before the deadline nothing changes. Did You Know rotated (`DYK_SEED` 73).
- Synced the live page from another session's publish: Benton's Dec 5 commissioner's calls (Robinson and A.J. Brown out for the season; Goedert 15, Tuten 14, Loveland 15, Aiyuk 14, Henderson 16, Adams 16; Purdy and Watson back Week 13) and `DYK_SEED` 71. That session did not commit; this one did.
- **Gleanings:** The FF Newsletter of Dec 3 (games through Week 12, PDF from Benton) replaces the Nov 25 issue: 51 player notes and 6 team notes (CAR, TEN, NYJ, DAL, MIN, NO). Rostered offense only; facts already in the Week 12 feeds were left out; the injury-status line on Saquon Barkley was skipped because it was dated Wednesday. `tools/nl_2026_w13.py`.
- Did You Know rotated (`DYK_SEED` 72).

## 2026-12-02
- **Trades closed mode (Benton):** from the first scored week at or past the trade deadline until the next season's league arrives, the app plays down trades. `tradesClosed()`.
  - Trade Advisor hidden: off the Moves page bar, the Home "Trade Ideas" button, "Shop this player" on player cards, "Put him in a trade" on the Trade Chart, and "Build a trade" partners on Roster Strength. Links to `#advisor` show Gleanings. Keep going tiles that pointed to the Advisor point to Trade History.
  - Moves opens on Gleanings; order Gleanings, Usage, Roster Strength, Trade Chart.
  - Trade values read as locked: a "Locked at the trade deadline" banner replaces the stale-values warning (Trade Chart, Roster Strength, player card). Trade grades and draft grades say "at the deadline" instead of "today". Home drops the Trade Chart tile.
  - Roster Strength: rest of season switches from trade value to Sleeper projections (average projected points over this week and later weeks in the export), with a "Trades are closed" note.
- League tab "Trades" renamed "Trade History" (stays in League). Usage's Keep going tiles now include Trade History.
- Page bars with 2 or 4 pages lay out in even rows (2 by 2 on phones, 4 across on wide screens).
- `checks/nav.js` knows trades-closed mode: no trade-builder links anywhere, Moves opens on Gleanings, `#advisor` shows Gleanings. Passes with the deadline at 11 (closed) and at 14 (open).
- Did You Know rotated (`DYK_SEED` 70).

## 2026-12-01
- Week 12 final export loaded by Benton (drop zone).
- **Commissioner's calls:** Bowers back Week 13 (was 12), Jeremiyah Love 14 (was 13), Tee Higgins 13, Brenton Strange 14, Denzel Boston 14, Malik Washington out for the season. Walker, Jacobs, Omar Cooper Jr., and Tuten confirmed at Week 13. RJ Harvey (Week 13, still IR) not addressed; counts as healthy from Week 13.
- `hurt.json` refreshed (still Weeks 1 to 12; the Week 13 report is not out yet).
- Gleanings still Week 11: the Late-Round Monday dump is a subscriber email Benton forwards, and the newsletter's newest post could not be found from its archive or feed (both served old lists); the newsletter needs the link from him.
- Did You Know rotated (`DYK_SEED` 68).
- **Gleanings, Week 12** (later Dec 1): 117 player notes and 7 team notes from three feeds, merged so no fact repeats: the Late-Round Monday dump (`lr`, Bluesky thread PDF from Benton), Pitcher List "What We Saw" game pages (`pl`, read from the web), and The Endzone View recap (`ez`, text from Benton). `tools/notes_2026_w12.py`. The FF Newsletter's Week 11 notes stay until its next issue. Did You Know rotated (`DYK_SEED` 69).

## 2026-11-29 (navigation)
- **Five tabs, one per question** (design consultant's plan, Benton approved all of it): Home · Standings (Standings, Power and Luck, Playoff Simulator) · Recap (Monday Vigil on Mondays, Weekly Recap, Projections) · Moves (Trade Advisor, Trade Chart, Roster Strength, Usage, Gleanings) · League (Members, Rivalries, History, Trades, Waivers, Draft). Each tab opens a page bar (`hubBar`). The More sheet and the Trade Desk bar are gone. On Mondays the Recap tab becomes "Vigil" and pulses. Every old #hash still works.
- **Section moves:** Playoff Strength (Exodus) to Standings; Report Card and Schedule Swap (from Rivalries, now with its own team picker) to Power and Luck; Best and Worst Weeks to the Weekly Recap.
- **Plain titles** (Benton: less Bible-pun, more clarity): The Bulletin → Standings; The Pew Chart → Power and Luck; Pulpit Power Rankings → Power Rankings (Acts/Revelation → Right now/Looking ahead); Exodus → Playoff Strength; The Promised Land → Playoff Simulator; Prophecy Check → Projections Check (Walking by faith → Lineup calls); Feud Board → Rivalry Grid; Against the Congregation → Against the League; Walk a Mile → Schedule Swap; Member Directory → Members; Church History → League History (Membership Roll → All-Time Members; The Book of Numbers → Record Book, ending the clash with the new Book of Numbers); The Sower → Draft Grades; Waiver h3 Gleanings → Pickups vs. projection (ending that clash); When the Flock Moves → Waiver Timing; The Prodigal Son → Drops That Came Back; Never Misses a Wednesday → Most Waiver Adds; Trades → Trade History; The Business Meeting → Trade Ledger; Weighed on the Scales → Trade Grades; Potluck Swaps → Every Trade; The Offering → Shop a Player; Covered Dish Deals → Multi-Team Trades; Spiritual Gifts → Roster Strength; The Laborers → Usage; Mountaintops and Valleys → Best and Worst Weeks. Kept: Gleanings, Book of Numbers, Monday Night Vigil, Weekly Recap awards. Scripture lines now follow the plain sentence in each subtitle.
- **Folding:** long pages open on their first section; the rest are one tap away (`FOLD`, `foldView`). Choices are kept while the app is open. Links and the jump menu open the folded section they point at.
- **Cross-links:** every manager name opens his member page (`who`, `whoInline`, `T`, player card owner); the Home "your week" numbers, the stake line, the nemesis line, and the member page tiles open their full sections; "Keep going" tiles at the bottom of every page (`NEXT`).
- **Fixes:** links now reach h3 sections (two Projections links and the Home recap link were landing at the top); a link keeps the season you are on unless it goes to a this-season-only page; the jump menu builds from sub-sections on one-section pages; tap targets 44px; the waiver move-type bar's old 3-column override removed.
- New check: `checks/nav.js` (two-tap reach, every section link lands, member links, folds, sizes, overflow). Updated: `views.js` (all pages), `pews.js` (Playoff Strength on Standings), `book.js` (opens folds).
- Did You Know rotated (`DYK_SEED` 67).

## 2026-11-29
- **Book of Numbers** (Benton): where each 2026 record came from, in wins against an average team (half its games). Your moves: Draft, Roster moves (waivers and trades together), Start and sit (hindsight). Out of your hands: Absences (any game missed while his NFL team played, plus confirmed mid-game exits; player-path rule), Boom or bust, Schedule. Bars add up exactly to each record. Pew Chart section after Everyone Plays Everyone (league skill/luck bars, tap a team for its waterfall, every number in a table) and a waterfall on each member page. 2026 only.
- New data file `hurt.json` from nflverse (weekly NFL injury report and weekly roster status), built by `tools/absences.py`; used only to confirm mid-game exits.
- New checks: `checks/book_recheck.py` (independent recompute) and `checks/book.js`.
- Did You Know rotated (`DYK_SEED` 66).

## 2026-11-28
- **Revelation after the trade deadline** (Benton): Roster now comes from the Exodus roster engine, not trade values, once the deadline week is scored. It flips every season. Expected best-lineup points a week over every week left, averaged over 300 injury seasons; Future weights unchanged. Note on the page; member page label "Roster strength." Biggest moves against the Week 11 trade-value version: Benton 3rd to 2nd, Connor 2nd to 3rd, Tristan 11th to 9th, Shane 7th to 8th.
- **Export page (`main`):** now keeps `settings.trade_deadline`. Until the next export, the app uses `TRADE_DEADLINE` (2026: Week 11, the last week with trades).
- New check: `checks/revelation.js`.
- Did You Know rotated (`DYK_SEED` 64).
- **Commissioner's calls (later, Nov 28):** Kenneth Walker III back Week 13 (was 12); Brock Purdy 14, Parker Washington 15, Christian Watson 14 (concussion), Dallas Goedert 13, Bhayshul Tuten 13, Colston Loveland out for the season. Bowers stays Week 12; Kincaid and Croskey-Merritt are healthy, so their expired calls stay as they are. Did You Know rotated (`DYK_SEED` 65).

## 2026-11-25
- **Gleanings** (replaces Testimonies). One pool of outside player notes, never credited, filtered to rosters. Page in the More sheet and top tabs (`#glean`) with chips Your team, This week's opponent, Whole league (saved as `gb-glscope`); starters first, then bench; an "Around your teams" block for NFL team notes. Home tile "Your Gleanings" (3 notes from your roster, rotating with Did You Know; 2 league-wide notes when no one is picked). Player card section "Gleanings" with his NFL team's note. Green or red left border for tone; Late-Round tags kept; numbers bold; "Wk N" on each line.
- `notes.json` is now `{season, items, teams}` with `src` per line (`lr` Late-Round, `nl` newsletter; never shown). The old `{week, notes}` shape still loads.
- First newsletter load (games through Week 11): 47 player notes, 6 team notes (`tools/nl_2026_w11.py`). Lines that repeated a Late-Round note were merged away (Josh Allen's no-rush game, DJ Moore's full-time split, Olave's target share, Tyson's routes, Downs's route share, Rodgers's air yards). No defenders, no trade or waiver advice, no trivia.
- New check: `checks/glean.js`.
- Did You Know rotated (`DYK_SEED` 63).

## 2026-11-24
- **Week 12 export** (Sleeper rolled to Week 12, exported 1:23 pm CT). Sleeper's own Week 11 scores match the ones copied in on Nov 23 for all 12 teams. Adds 4 late Week 11 moves and 8 Week 12 pickups, Week 12 projections, and two injury changes (Adam Randall Out, Denzel Boston Questionable). `dykBump` carried over (29).
- **Testimonies:** Week 11 Late-Round dump loaded, 42 notes on rostered players (10 New Calling, 11 Back Pew, 3 Manna, 5 Fasting, 13 untagged). Replaces the Week 9 set. Every number checked against the PDF text.
- Did You Know rotated (`DYK_SEED` 62).

## 2026-11-23
- **Week 11 final export** loaded by the commissioner through the drop zone (Did You Know bumped by the drop zone). Week 11 sits in `live` until Sleeper rolls to Week 12.
- **Week 11 scored as final** (Benton's call, before Sleeper rolled the week): the final `live` rows copied into `matchups["11"]` and `last_scored_leg` set to 11, so standings, odds, recap, and everything else run through Week 11. The next export replaces this with Sleeper's own Week 11.
- **Commissioner's call:** Brock Bowers back Week 12.
- `checks/exodus_review.py`: the calls regex now reads the multi-line `EX_CALLS` block.
- `checks/vigil_fixture.py` needs usage data for the last scored week, so run it on an export where the in-progress week is not yet scored.
- **Backup sync:** live source pulled to `src/`. It carries the Nov 22 calls that were live but not on this branch: Davante Adams back Week 15 (was 14), Josh Jacobs back Week 13 (was 12). `DYK_SEED` 60.

## 2026-11-20
- **Handcuff table additions:** Perine 13 with Chase Brown out, Singletary 12 with Skattebo out, and Green Bay with Jacobs out: Kaleb Johnson 11, Lloyd 8.5. All four are free agents now; they are in the table so a pickup before the playoffs counts.
- **RB handcuffs in the roster engine.** When a lead back is out (random injury, a call, or no game), his handcuff plays to a reviewed "lead out" number for that week, whoever owns either man. Unrostered leads are in the injury draw. Denver and Arizona have role changes from Week 13. Table locked for the season (`HANDCUFFS`, `HC_NORM`); rebuilt each year around Week 11 with Benton's review. Rule for drafting it: RB2 +30%, RB3 +17% of the lead's points. Effect: title odds moved under 0.6 points for every team.
- **Commissioner's call:** Davante Adams back Week 14 (was 13, same night).
- **Commissioner's calls for every rostered injured player** (Walker 12, Jacobs 12, Wan'Dale Robinson 14, Harvey 13, Kincaid 12, Love 13, Croskey-Merritt 11, Omar Cooper 13, A.J. Brown 14, Addison 14, McGowan 13; Puka, Aiyuk, Maye out for the season).
- **Bench before waiver fill-ins.** A hurt starter's slot goes to the best healthy rostered player who can play it; the waiver-level fill-in plays only when nobody on the roster can.
- **Roster engine.** Standings odds, What's at Stake, The Promised Land, and Exodus title odds now play the rest of the season from today's rosters, with random injuries at NFL rates (`INJ_RATE`, nflverse 2023-2025), current injuries finishing their absence, and waiver fill-ins (`FILL_IN`). One shared run feeds the playoff field, injuries, and title odds. Game leans in The Promised Land come from the same runs. League scale about 0.96 on regular-season means.
- **Checks:** `checks/engine_check.js` (injury rates, absence lengths, lineups, fill-ins, handcuffs). `checks/exodus_recheck.py` now reads the multi-line `EX_CALLS` block (its regex had broken when the calls list grew to several lines) and recomputes handcuff weeks.

## 2026-11-19
- **Pair correlations** for the Monday Night Vigil and Exodus title odds (`CORR`, `corrSampler`, `CORR_LIFT`), replacing the single team factor of 0.27. League data blended with published priors. Checks: `checks/corr_calib.py`, `checks/corr_check.js`.

## 2026-11-18
- The Promised Land: Randomize quick path.
- Trades: a trade with no games since shows "no games yet."
- Week 11 trade values (Reddit and FantasyPros ECR, 50/50). Maye out for the season.
- Exodus: Achane and Henderson out for the season; the review lists injured teammates behind adjustments.
- Pew Chart: Exodus at the bottom; title odds note explains per-run seeding.
- Exodus: commissioner's calls and teammate context.
