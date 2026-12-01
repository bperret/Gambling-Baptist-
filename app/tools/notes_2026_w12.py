# Gleanings, Week 12 games (loaded Dec 1, 2026). Three feeds, merged so no fact repeats:
#   lr = Late-Round Monday data dump (JJ Zachariason's Bluesky thread, PDF from Benton)
#   pl = Pitcher List "What We Saw" Week 12 game pages (football.pitcherlist.com, read by Claude)
#   ez = The Endzone View, Week 12 Sunday recap (TD Hill, text from Benton)
# Rostered offensive players only. Facts only: no defenders, no start/sit or trade advice, no trivia.
# src is never shown; it only lets a new edition of one feed replace that feed's lines.
# Run: python3 tools/notes_2026_w12.py notes.json
import json, sys
WK = 12
P = [
 # Rams / Packers (Wednesday)
 ("11586", "lr", "up", "Career-high 73% snap rate and 68% of the Rams' rushes, his first game over a 50% rush share: 32 carries, 184 yards, 1 TD, 205 total yards. First among 100-carry backs in yards before contact per attempt (1.93)."),
 ("8150", "lr", "down", "Playing through turf toe: 12 carries, 46 yards, 1 TD, and a 24% target share (tied for the team high). He and Corum shared the field for 17 snaps."),
 ("12718", "lr", "up", "71% route share when no other Rams receiver reached 35%, and a 24% target share: 4 catches, 69 yards. A 2-yard TD was overturned on review."),
 ("421", "lr", "down", "No 20-point game since Week 5. The Rams passed on 8.3% of second-half plays against Green Bay, the lowest rate by any team this season."),
 ("6804", "lr", "down", "With Christian Watson on the field: 10.5 standard points in Week 12 and 0.52 points per dropback this season. Without him: -1.8 and 0.30. Threw 2 INTs; two more were overturned."),
 ("8167", "pl", "", "4 catches, 65 yards, 1 TD before leaving at the end of the first half with a concussion."),
 ("12501", "lr", "down", "17% target share, his first game under 20% this season: 1 catch, 39 yards on 5 targets. His last route came with about 5 minutes left."),
 ("9484", "lr", "down", "17% target share (18% after Watson left); no 20% game since Week 6. 3 catches, 24 yards, and a lost fumble."),
 ("5850", "lr", "", "Out in Week 12. Kaleb Johnson led the backfield with a 54% snap share but had 8 rushes for 13 yards; Chris Brooks ran more routes (13 to 10) and caught 4 passes."),
 # Bears / Lions (Thanksgiving)
 ("6790", "lr", "", "50% of snaps after 47% the week before; he was over 50% in all but one game before that. 9 carries, 65 yards, 1 TD; 7 catches, 97 yards."),
 ("11620", "lr", "up", "100% route share after Colston Loveland's injury and a 20% target share, his fourth 20% game: 6 catches, 87 yards, 2 TDs on a season-high 19.1 expected PPR points."),
 ("12519", "lr", "up", "85% route share after Loveland's injury: 3 catches, 44 yards on 7 targets."),
 ("12534", "pl", "", "Managing turf toe: 8 carries, 15 yards, 2 TDs."),
 ("11560", "pl", "up", "30 of 44, 345 yards, 2 TDs, no interceptions; 15 rushing yards and a 2-point run."),
 ("9221", "lr", "up", "21 carries, 205 yards, 3 TDs, plus 5 catches for 47. Averaging 30.0 PPR points a game, second only to Christian McCaffrey's 2019 (30.6) since 2019."),
 ("8148", "lr", "up", "25% target share, his second-highest of the season, on 16.1 expected PPR points: 6 catches, 68 yards."),
 ("10859", "lr", "", "First TD since Week 5 on a 94% snap share, but a 14% target share; no 10-expected-point game since Week 4."),
 ("7547", "pl", "up", "7 catches, 146 yards on 10 targets."),
 # Eagles / Cowboys (Thanksgiving)
 ("7588", "lr", "up", "29 carries, 101 yards, 2 TDs, plus a receiving TD, on an 84% snap share (ties his season high). 27 goal-line rushes, four more than any back through 12 weeks since 2016."),
 ("8137", "lr", "", "Target shares of 37%, 30%, and 32% over the last three games. Week 12: 5 catches, 67 yards on 9 targets, with a deep drop."),
 ("6786", "lr", "up", "Target shares of 27%, 36%, and 36% over the last three. Week 12: 7 catches, 134 yards on 10 targets, plus several pass interference flags drawn."),
 ("3294", "pl", "up", "291 passing yards, 2 TDs, plus a rushing TD."),
 ("7525", "lr", "up", "14 targets, 11 catches, 200 yards, 2 TDs. Leads the NFL with a 37.9% target share; only Smith-Njigba, Puka Nacua, and Lamb average more PPR points among receivers."),
 ("11557", "lr", "up", "331 yards, 3 TDs, 1 INT, plus a rushing TD. 17.2 air yards per attempt, the highest of any 20-attempt game this season by over 2 yards."),
 ("4866", "pl", "down", "5 carries, 7 yards before leaving early in the first half."),
 ("11577", "lr", "up", "The only other Eagles back to play after Barkley left: 10 carries, 46 yards."),
 ("13294", "pl", "up", "Most snaps and routes among Eagles receivers: 5 catches, 51 yards, 1 TD."),
 # Chiefs / Bills (Thanksgiving)
 ("13337", "lr", "up", "96% of snaps, the most by a Chiefs back this year: 17 carries, 72 yards, a TD (fifth straight game with one), and 4 catches. 35.1, 24.3, and 19.6 points in three games without Kenneth Walker."),
 ("9500", "lr", "", "Route share has risen each week in Kansas City: 21%, 33%, 35%. Week 12: 1 catch, 13 yards on 4 targets."),
 ("10229", "lr", "", "Back from a hamstring injury: 2 catches, 19 yards on 5 targets. His slot rate is 33% since Josh Downs arrived, down from 49%."),
 ("1466", "lr", "up", "Double-digit expected PPR points in 6 of his last 7 games, after 1 of his first 4. Week 12: 4 catches, 71 yards."),
 ("4046", "pl", "down", "16 of 29, 174 yards, no TDs; fumbled twice (both recovered)."),
 ("4984", "lr", "down", "10 of 21, 81 yards, 2 INTs. 13 or fewer standard points in three of his last four, with a negative EPA per dropback in all three."),
 ("8138", "lr", "up", "32 carries, 117 yards, 1 TD, 19.5 PPR points: 16+ points in every game since Week 1."),
 ("10236", "lr", "", "73% route share, his first game over 70% this season, but 2 catches for 13 yards."),
 ("4983", "pl", "down", "2 catches, 15 yards on 6 targets."),
 ("8134", "pl", "", "3 catches, 33 yards on 6 targets."),
 # Broncos / Steelers
 ("11563", "lr", "down", "22 of 40, 169 yards, 2 INTs and a lost fumble, both turnovers returned for TDs. His last three games are the three lowest in air yards per attempt among 341 games with 20+ throws this season. 0.7 or fewer rushing points in each of his last four."),
 ("13345", "lr", "down", "27% rushing success rate, his career low (49% coming in): 15 carries, 26 yards. 8 catches, 46 yards on 10 targets; handled nearly all the backfield work."),
 ("7526", "lr", "down", "12.3 expected PPR points; he has reached 15 just once, in Week 2. 5 catches, 53 yards on 8 targets."),
 ("12492", "pl", "", "4 catches, 42 yards on 7 targets."),
 ("8228", "lr", "", "65% rush share, his highest since Week 5, and a three-week high of 11.6 expected PPR points, but 5.6 actual: 20 carries, 46 yards. Third straight game under 10."),
 ("7021", "pl", "", "11 carries, 71 yards, and a lost fumble."),
 ("5846", "pl", "", "3 catches, 36 yards, 1 TD on 4 targets."),
 # Ravens / Texans
 ("3198", "lr", "up", "14% target share. In three Jacoby Brissett starts: 11%, 14%, 14%, after 10% or lower in every other game. 20 carries, 83 yards; cleared a concussion check."),
 ("5995", "lr", "up", "Has beaten his expected points four straight weeks: 18.2, 8.8, 17.6, and 14.5 actual on 7.4 to 9.8 expected. 8 carries, 41 yards, 1 TD."),
 ("9997", "lr", "up", "Target shares of 31% and 33% the last two games; over 30% in seven games this year. 5 catches, 110 yards, and a 75-yard TD."),
 ("5012", "pl", "", "2 catches, 20 yards on 3 targets."),
 ("9758", "lr", "up", "346 yards, 2 TDs through 8 sacks. 20+ standard points in all but one game since Week 3; QB2 over that span."),
 ("5892", "lr", "down", "13 carries, 35 yards. Out-snapped Woody Marks 37 to 33, but Marks ran more routes (20 to 18), drew more targets (7 to 3), and played the only goal-line snap."),
 ("7569", "pl", "up", "6 catches, 102 yards on 8 targets; four catches on third down, all first downs."),
 ("5001", "lr", "", "69% route share: 3 catches, 26 yards, 1 TD."),
 # Bengals / Saints
 ("7564", "lr", "down", "1 catch, 15 yards on 5 targets with Tee Higgins out. 8.1 and 2.5 points in his last two after 30+ in the three before; his fourth career stretch of back-to-back games under 10."),
 ("9224", "lr", "down", "Samaje Perine has outscored him two straight games. Brown has more snaps (66 to 55) and routes (33 to 17), but Perine has more rushes (20 to 18) and took the short-yardage work. 2 targets in Week 12."),
 ("4147", "pl", "up", "14 carries, 64 yards; took all the short-yardage carries and more goal-line work than Chase Brown."),
 ("6770", "lr", "down", "19 pass attempts, his fewest in a completed game since 2021 Week 3: 141 yards, 1 TD, plus a rushing TD. Played through an ankle injury."),
 ("8144", "pl", "up", "7 catches, 129 yards on 11 targets: back-to-back weeks with double-digit targets and 100+ yards."),
 ("13281", "lr", "up", "Career-high 82% route share (43% the week before) and an 18% target share: 3 catches, 38 yards on 7 targets. 22 targets over the last three weeks."),
 ("11834", "pl", "up", "3 catches, 27 yards, 1 TD on 8 targets."),
 ("7543", "lr", "down", "26.7 expected PPR points on 5 goal-line rushes, but 11.9 actual; 0 for 8 on goal-line rushes this season. 40% snap share, same as Audric Estime, but 15 rushes to Estime's 6."),
 # Giants / Colts
 ("13285", "lr", "up", "36% target share, his first game over 20%: 4 catches, 140 yards, 1 TD, every catch 25+ yards. First on the team and 15th in the NFL in receiving yards a game since J.J. McCarthy took over."),
 ("8131", "lr", "down", "9% target share, after 8% the week before. Under 20% in 3 of 5 games with McCarthy, after never under 24% before him."),
 ("11632", "pl", "", "4 catches, 77 yards on 6 targets, including a 56-yard screen."),
 ("12481", "lr", "down", "Hurt his calf late. Through three quarters he out-snapped Devin Singletary 26 to 11 and had 12 rushes to 2; 13 carries, 53 yards in all."),
 ("11565", "pl", "", "13 of 22, 268 yards, 1 TD, 1 INT."),
 ("6813", "lr", "up", "88% snap rate, his highest since Week 2, with Seth McGowan out: 21 carries, 133 yards, 2 TDs, plus 3 catches for 46 on a 16% target share. Never under 9% this year."),
 ("12518", "lr", "up", "Season-high 36% target share; no other Colts pass catcher topped 12%. 6 catches, 63 yards. A penalty on him erased an Anthony Richardson TD run."),
 ("9229", "lr", "up", "First start of 2026: 10 designed runs, six more than any quarterback in a game this season. 13 carries, 53 yards, 1 TD, plus 198 passing yards and 1 INT."),
 # Jets / Dolphins
 ("8155", "lr", "down", "Out-snapped 33 to 18 by Braelon Allen after a second-quarter fumble (Hall led 6 to 5 before it): 11 carries, 23 yards. Last among 29 backs with 100+ carries in yards after contact per attempt."),
 ("11576", "lr", "up", "Out-snapped Breece Hall 33 to 18 and took 13 second-half carries to Hall's 4: 13 carries, 54 yards."),
 ("8146", "lr", "", "4 catches, 94 yards and a lost fumble. 10.2 points a game since his last TD in Week 5; target shares of 39%, 35%, 25%, and 25% over the last four."),
 ("12495", "lr", "up", "Ran 30 of 32 running back routes with a season-high 17.5% target share: 7 catches, 48 yards, plus 65 rushing. Left briefly in the third quarter and came back."),
 ("13296", "lr", "down", "22.5% target share, his lowest in four games, with 13.0, 10.1, 5.0, and 7.9 points over that span: 3 catches, 49 yards on 9 targets."),
 # Vikings / Falcons
 ("8408", "lr", "", "28 snaps to Aaron Jones' 24 and 12 rushes to 9, with his first TD since Week 1. Jones has 4 goal-line rushes to Mason's 1 over the last three games."),
 ("4199", "pl", "up", "9 carries, 40 yards, 1 TD: a rushing TD in every game with Kirk Cousins. Ran more routes than Mason (10 to 7)."),
 ("6794", "pl", "", "13 targets, 8 catches, 74 yards; a TD catch was called back for holding. 35 targets in three games with Cousins."),
 ("5844", "lr", "up", "5 catches, 73 yards, 1 TD. 11+ points in four of his last five; TE5 in points a game since Week 6."),
 ("9509", "lr", "up", "82% snap share: 27 carries, 151 yards, 1 TD. A rushing TD in three straight games, after none in the four before."),
 ("8112", "lr", "", "6 catches, 108 yards on 10 targets. Still one TD all season, but WR18 in points a game."),
 ("7553", "ez", "down", "3 catches, 19 yards; no TD in four games."),
 # Titans / Jaguars
 ("12522", "lr", "up", "23 standard points a game over his last four, up from 10.6 in Weeks 1 to 7. Week 12: 253 passing yards and a TD each way."),
 ("13279", "lr", "up", "8 catches, 141 yards on 9 targets. 27% targets per route run, behind only Malik Nabers, Puka Nacua, Chris Olave, and Rashee Rice among rookie receivers with 200+ routes since 2016."),
 ("5967", "lr", "up", "With Tyjae Spears healthy: 11.3 points a game, 56% of snaps, 30% of routes. Without him: 19.6, 82%, 47%. Spears went on IR Nov 21. Week 12: 20 carries, 75 yards, 5 catches."),
 ("10219", "lr", "up", "47% snap share with Bhayshul Tuten out: 12 carries, 38 yards, 3 TDs, scoring on 3 of 4 goal-line chances."),
 ("5947", "lr", "up", "88% route share and 27% target share with Parker Washington out: 6 catches, 60 yards."),
 ("13394", "lr", "up", "6 targets (20%) on a 70% route share, to Brian Thomas Jr.'s 2: 5 catches, 58 yards. 10th in points per route among receivers with 100+ routes."),
 ("9480", "lr", "", "5 catches, 58 yards before his final play with about 13 minutes left; one catch in the second half."),
 ("9487", "ez", "", "A late scratch with a shoulder injury from practice."),
 ("7523", "pl", "", "25 of 31, 258 yards, plus a rushing TD."),
 # Patriots / Chargers
 ("7611", "lr", "up", "4 TDs (3 rushing, 1 receiving) and 140 total yards on a 74% snap share and 64% route share, his second-highest route share of the season."),
 ("3214", "pl", "down", "5 catches, 38 yards, tied for the team lead with 5 targets; no TD in five games. Rookie Eli Raridon led the team in receiving yards."),
 ("12507", "lr", "up", "Weeks 1 to 9: 8.5 points a game on a 43% snap share. Weeks 10 to 12: 15.9 on 63%. Week 12: 22 carries, 100 yards, 1 TD."),
 ("11635", "pl", "down", "2 catches, 38 yards on 6 targets with backup DJ Uiagalelei starting for an injured Justin Herbert."),
 # Commanders / Cardinals
 ("12533", "lr", "down", "Led the backfield with 26 snaps, 12 of 22 back carries, and all 4 red-zone runs, scoring twice, but ran for 14 yards on a 25% success rate."),
 ("11566", "lr", "down", "160 passing yards, the fewest by any quarterback against Arizona this season, and the first to score under 12 standard points against them."),
 ("2449", "lr", "up", "Tied for the team lead with 7 targets (23%): 7 catches, 66 yards, setting up both TDs."),
 ("8210", "lr", "", "Tied for the team lead with 7 targets (23%): 4 catches, 28 yards."),
 ("8130", "lr", "up", "90% route share and a team-high 9 targets: 6 catches, 67 yards, 1 TD. Averages 7.2 points a game in fourth quarters, nearly 2 more than any other tight end."),
 ("8132", "pl", "up", "21 carries, 83 yards, plus a receiving TD; took 12 of 14 carries after Bam Knight hurt his back."),
 # Seahawks / 49ers
 ("9488", "lr", "up", "7 catches, 138 yards, 1 TD: 100+ yards in 9 of 11 games. 0.86 points per route run, on pace for the best mark by any receiver since at least 2016."),
 ("4943", "pl", "down", "Sacked 9 times: 211 yards, 2 TDs, 2 INTs."),
 ("9753", "pl", "", "15 carries, 58 yards, 3 catches; left briefly with a shoulder injury and came back."),
 ("13286", "lr", "down", "Under 40% of snaps in each of the last three games; his rush share has topped out at 32%. 8 carries, 27 yards."),
 ("7527", "lr", "", "225 yards, 2 TDs, 1 INT after 24 first-half passing yards; -0.03 EPA per dropback."),
 ("4034", "lr", "up", "Team-high 81% route share: 5 catches, 26 yards, 1 TD, plus 13 carries for 55."),
 ("4217", "lr", "up", "73% route share and 8 targets: 2 catches, 55 yards, 1 TD."),
 ("2216", "lr", "down", "70% route share and 8 targets, but 2 catches for 39 yards."),
 ("5872", "pl", "", "6 catches, 87 yards on 8 targets, plus 22 rushing; left late with a shoulder injury."),
 ("1479", "lr", "down", "62% route share: 2 catches, 13 yards."),
 ("13414", "lr", "down", "11% rush share, his lowest of the season: 3 carries, 6 yards."),
 # Raiders / Browns
 ("13298", "lr", "up", "86% route share and 22% target share with Denzel Boston out: 5 catches, 62 yards."),
 ("12512", "lr", "down", "Dylan Sampson has out-snapped him 113 to 84 over the last three games; under 9 points in three of his last four. 12 carries, 42 yards."),
 ("12469", "lr", "up", "Out-snapped Quinshon Judkins 113 to 84 over the last three games. Week 12: 3 carries, 3 catches on 5 targets."),
 ("12506", "lr", "up", "10+ points in five straight games; his target share is up from 17.4% in his first six to 21.5% in his last five. 6 catches, 52 yards."),
 ("9482", "lr", "up", "Season-high 36% target share on a 72% route share: 5 catches, 73 yards, 1 TD, a season-high 18.3 points with Brock Bowers out."),
 ("13269", "pl", "", "11 of 15, 174 yards, 1 TD; sacked 6 times."),
 ("12527", "lr", "up", "3 catches, 66 yards, plus 42 rushing. Second only to Emmett Johnson in yards per route run among backs with 50+ carries and 100+ routes."),
]
T = [
 ("LAR", "lr", "", "Two-back sets on 24% of plays in Weeks 10 and 12, after none in Weeks 1 to 9. The Rams haven't run a play while trailing by 7+ in five of their last six games."),
 ("GB", "lr", "", "After Christian Watson's concussion, Bo Melton led with 3 targets on 12 dropbacks. Green Bay ran 16 second-half plays."),
 ("CHI", "lr", "", "After Colston Loveland's injury: Rome Odunze 100% route share, Luther Burden 85%, Sam Roush 72%, Kalif Raymond 63%. Chicago still used three-receiver sets on 54% of plays."),
 ("CIN", "lr", "", "With Tee Higgins out: Andrei Iosivas 73% route share, Colbie Young 54%, Dohnte Meyers 39%. No Bengal had more than 5 targets."),
 ("IND", "lr", "", "32% of the Colts' offensive TDs have come through the air, the second-lowest rate after 12 weeks since 2016."),
 ("CLE", "pl", "down", "Deshaun Watson left late with a likely season-ending injury; Shedeur Sanders took over."),
 ("JAX", "lr", "", "With Parker Washington out: Jakobi Meyers 88% route share and 27% target share; Brian Thomas Jr. and Josh Cameron 70% each."),
]
path = sys.argv[1] if len(sys.argv) > 1 else "notes.json"
n = json.load(open(path))
FEEDS = {"lr", "pl", "ez"}
items = [x for x in n.get("items", []) if x.get("src") not in FEEDS]
teams = [x for x in n.get("teams", []) if x.get("src") not in FEEDS]
seen = set()
for p, src, tone, txt in P:
    assert txt not in seen; seen.add(txt)
    items.append({"pid": p, "wk": WK, "tone": tone, "text": txt, "src": src})
teams += [{"team": k, "wk": WK, "tone": tone, "text": txt, "src": src} for k, src, tone, txt in T]
n["items"], n["teams"] = items, teams
json.dump(n, open(path, "w"), ensure_ascii=False, indent=1)
print("week", WK, "player notes", len(P), "team notes", len(T), "| kept from other feeds:", len(items) - len(P))
