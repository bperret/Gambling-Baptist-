# Gleanings, Week 13 games (loaded Dec 10, 2026). Two feeds, merged so no fact repeats:
#   pl = Pitcher List "What We Saw Roundup" Week 13 (football.pitcherlist.com/what-we-saw-roundup-week-13/, 13 game pages, read by Claude)
#   ez = The Endzone View, Week 13 Sunday recap (TD Hill, Dec 7, text from Benton)
# Replaces pl and ez only; lr (tools/lr_2026_w13.py) and nl (tools/nl_2026_w14.py) stay.
# Facts already in the Week 13 lr or Dec 10 nl lines were left out.
# Rostered offensive players only. Facts only: no defenders, no start/sit, add/drop or rank advice, no trivia.
# Run: python3 tools/notes_2026_w13.py notes.json
import json, sys
WK = 13
P = [
 # Chiefs at Rams
 ("4046", "pl", "", "28 of 43, 315 yards, 2 INTs, both on throws under heavy pressure; 26 rushing yards."),
 ("8151", "pl", "", "Back from a groin injury that cost him three weeks: 20 carries, 60 yards, 1 TD; 3 catches, 40 yards."),
 ("13337", "pl", "", "1 carry for -2 yards; 3 catches, 32 yards."),
 ("9500", "pl", "up", "8 catches on 10 targets for 86 yards, season highs in catches and yards and the team lead in all three. Stayed in after a big early hit."),
 ("10229", "pl", "", "4 catches on 7 targets, 52 yards."),
 ("1466", "pl", "down", "3 catches on 7 targets for 14 yards, his season low, with a drop. Caught the 2-point conversion."),
 ("421", "pl", "down", "14 of 22, 126 yards, 1 TD. Hurt his throwing shoulder on a second-quarter hit and played on. No 250-yard game since Week 6."),
 ("11586", "pl", "up", "19 carries, 107 yards (5.6 a carry), his third straight 100-yard rushing game, with a 45-yard run."),
 ("8150", "pl", "down", "4 carries, 14 yards; 2 catches, 1 yard."),
 ("12718", "pl", "", "3 catches on 4 targets, 33 yards; one target after halftime."),
 # Lions at Falcons
 ("3163", "pl", "", "19 of 29, 258 yards, 1 TD without Penei Sewell; sacked for a safety on the first drive."),
 ("9221", "pl", "down", "17 carries, 34 yards, 1 TD; 5 catches, 91 yards. Carted off with an ankle injury in the fourth quarter, then returned to the sideline."),
 ("7547", "pl", "", "6 catches on 9 targets, 61 yards, with an early drop."),
 ("9509", "pl", "down", "15 carries for 18 yards; 6 catches on 11 targets for 74 yards."),
 ("8112", "pl", "up", "8 catches on 11 targets, 88 yards, 1 TD, with Andy Dalton at quarterback after Michael Penix's first-drive shoulder injury."),
 ("7553", "pl", "down", "3 catches on 6 targets, 44 yards; dropped a wide-open TD."),
 # Jaguars at Bears
 ("7523", "pl", "down", "18 of 38, 149 yards, 3 INTs; 46 rushing yards and a TD."),
 ("10219", "ez", "down", "7 carries, 17 yards on 18 snaps, a week after his 3 TDs."),
 ("2359", "pl", "", "28 of 43 early-down snaps; LeQuint Allen Jr. took many third downs. 7 carries, 17 yards; 2 catches, 18 yards."),
 ("5947", "pl", "up", "9 catches for 83 yards on his 15 targets, with Parker Washington out again."),
 ("13394", "pl", "down", "2 catches on 6 targets, 15 yards, while on the field for nearly every snap."),
 ("9487", "pl", "down", "Missed Week 13."),
 ("9480", "pl", "", "Missed Week 13; Nate Boerkircher played 45 snaps as the lead tight end."),
 ("11560", "pl", "up", "17 of 34, 234 yards, 3 TDs, no turnovers in bad weather."),
 ("6790", "pl", "down", "12 carries, 35 yards (3.0 a carry) and 1 target in the weather."),
 ("12534", "pl", "up", "12 carries, 55 yards, matching Swift's carry total; 1 catch, 13 yards."),
 ("11620", "pl", "up", "5 catches on 7 targets, 129 yards, 2 TDs. Since Colston Loveland's injury: 11 catches on 16 targets, 216 yards, 4 TDs."),
 ("12519", "pl", "", "5 catches on 6 targets, 35 yards, on 33 snaps."),
 ("13322", "pl", "down", "50 snaps but 19 routes; no catch on 2 targets. Stephen Carlson ran 17 routes on 37 snaps and drew 4 targets."),
 # Bengals at Browns
 ("6770", "ez", "down", "24 of 46, 306 yards, 1 INT, and no TD pass for the first time this season, under frequent pressure."),
 ("7564", "pl", "up", "12 catches on 23 targets, 172 yards; a TD was knocked loose in the end zone."),
 ("9224", "pl", "down", "8 touches, his season low: 4 carries, 26 yards; 4 catches, 37 yards."),
 ("4147", "pl", "up", "7 carries, 17 yards, and a 4-yard TD."),
 ("4993", "ez", "down", "1 catch, 14 yards, with routes on 17 of 19 snaps. No TD since Week 8, and over 12 yards once in that span."),
 ("12512", "pl", "", "12 carries, 57 yards; 2 catches, 27 yards on 36 snaps, mostly early downs."),
 ("12469", "pl", "", "4 carries, 25 yards, and a 17-yard TD on 18 snaps, mostly third downs."),
 ("13298", "pl", "up", "3 catches, 84 yards, and a 66-yard TD; a second TD was wiped out by a penalty."),
 ("13346", "pl", "down", "1 catch, 19 yards on just under half the snaps, his lowest share of the season. He did not look fully healthy."),
 # Commanders at Titans
 ("11566", "pl", "down", "Hurt his ankle on the second play, returned briefly, then left and was ruled out."),
 ("12533", "pl", "", "1 TD on his 14 carries; his long was 8 yards."),
 ("2449", "pl", "", "3 catches on 5 targets, 30 yards."),
 ("8210", "pl", "down", "2 catches on 6 targets for 12 yards, with a couple of drops."),
 ("12522", "pl", "up", "19 of 25, 285 yards, 2 TDs, plus a rushing TD."),
 ("5967", "pl", "down", "Long run of 15; his other 36 carries gained about 90 yards."),
 ("13279", "pl", "up", "6 catches on 9 targets, 187 yards, with an 83-yard TD on the first play. No target between the first half and the fourth quarter."),
 # Packers at Saints
 ("6804", "pl", "up", "19 of 31, 344 yards, 3 TDs, 1 INT."),
 ("5850", "ez", "", "Back from a broken finger: 18 carries, 69 yards; 3 catches, 8 yards."),
 ("12501", "pl", "up", "6 catches on 9 targets, 136 yards, 1 TD; drew more targets than Christian Watson."),
 ("8167", "pl", "up", "4 catches on 7 targets, 103 yards, 1 TD, with a drop on a deep crosser."),
 ("7543", "pl", "up", "17 carries, 118 yards."),
 ("11834", "pl", "up", "3 catches, 30 yards, 1 TD."),
 ("13281", "pl", "", "2 catches, 38 yards on a high snap count."),
 ("8144", "pl", "down", "1 catch on 7 targets for 9 yards; 6 of Spencer Rattler's 7 incompletions were thrown to him."),
 # 49ers at Giants
 ("8183", "ez", "up", "25 of 34, 308 yards, 4 TDs in his return from a one-game absence: 10 TD passes in his last three games played."),
 ("4034", "pl", "up", "15 carries, 95 yards; 5 catches, 43 yards, 1 TD, his 11th straight game with a TD. 4 red-zone carries for 2 yards."),
 ("13414", "pl", "", "6 carries, 25 yards, all in the second half."),
 ("4217", "pl", "up", "3 catches, 58 yards, 1 TD."),
 ("2216", "pl", "", "4 catches on 6 targets, 54 yards; a 9-yard TD was wiped out by a push-off penalty."),
 ("11565", "pl", "", "19 of 34, 238 yards, 2 TDs, 2 INTs: a strong first half, then a struggle after halftime."),
 ("6130", "pl", "down", "8 carries, 21 yards; 2 catches, 11 yards, 1 TD. Phil Mafah matched his 21 rushing yards on 6 carries and took red-zone work."),
 ("8131", "ez", "up", "7 catches on 11 targets, 57 yards, 1 TD, after two quiet weeks."),
 ("11632", "pl", "down", "2 catches on 6 targets, 27 yards; a TD catch was reversed on review."),
 ("13285", "pl", "down", "2 catches on 7 targets, 24 yards."),
 # Chargers at Buccaneers
 ("12507", "pl", "down", "16 carries, 49 yards, no targets."),
 ("11635", "pl", "up", "6 catches on 9 targets, 112 yards, about a third of Justin Herbert's targets."),
 ("4892", "pl", "", "19 of 27, 234 yards, 1 TD, 1 INT."),
 ("11584", "pl", "up", "30 carries for 85 yards, under 3 a carry; 3 catches, 33 yards, and a 16-yard TD catch."),
 ("7567", "pl", "down", "On injured reserve, expected to miss at least four more weeks."),
 ("12514", "pl", "", "5 catches, 57 yards on a team-high 7 targets."),
 # Dolphins at Broncos
 ("12495", "pl", "down", "Hurt his ankle on the second drive, came back briefly, and sat the second half: 7 carries, 32 yards."),
 ("13296", "pl", "", "4 catches on 6 targets, 70 yards; dropped a slightly overthrown deep ball in the fourth quarter."),
 ("11563", "pl", "up", "23 of 27 for 258 yards."),
 ("13345", "pl", "up", "18 carries, 90 yards, 1 TD; 1 catch, 3 yards."),
 ("12489", "pl", "up", "Back from four weeks on injured reserve: 4 carries, 17 yards; 5 catches, 49 yards, and a 27-yard TD."),
 ("7526", "pl", "", "5 catches on 5 targets for 44 yards, all by midway through the second quarter, mostly curls and screens."),
 # Eagles at Cardinals
 ("11557", "ez", "down", "15 of 28, 155 yards, 2 TDs, 2 INTs, both on the final three drives, a week after a 300-yard game."),
 ("4866", "pl", "up", "13 carries, 100 yards, 2 TDs, his first 100-yard rushing game of the season. His touches are still being managed."),
 ("11577", "pl", "", "6 carries, 31 yards, mostly late."),
 ("7525", "pl", "", "4 catches on 8 targets, 60 yards, 1 TD."),
 ("13294", "pl", "down", "3 catches on 4 targets, 21 yards."),
 ("8130", "pl", "", "3 catches, 64 yards, 1 TD, and a lost fumble."),
 # Panthers at Vikings
 ("9228", "pl", "", "22 of 38, 255 yards, 2 TDs under heavy pressure."),
 ("7594", "pl", "", "11 carries, 51 yards; 4 catches, 41 yards on 49 snaps. Jonathon Brooks played 9 snaps in his first game off injured reserve."),
 ("12526", "pl", "up", "5 catches on 10 targets, 94 yards, 1 TD, plus the 2-point conversion."),
 ("11646", "pl", "down", "1 catch on 5 targets, 10 yards; overthrown in the end zone."),
 ("1166", "pl", "up", "28 of 42, 382 yards, 2 TDs, 1 INT."),
 ("4199", "pl", "up", "11 carries, 56 yards; 2 catches, 32 yards, and a TD on 32 snaps and 18 routes."),
 ("8408", "pl", "", "14 carries, 55 yards, and the goal-line TD on 35 snaps and 19 routes."),
 ("6794", "pl", "up", "13 catches on 19 targets, 219 yards, 1 TD; pushed out at the 1 on a deep catch."),
 ("5844", "pl", "up", "4 catches on 4 targets, 68 yards."),
 ("9756", "pl", "down", "4 catches, 21 yards; played fewer snaps than Tai Felton and Cody White."),
 # Bills at Patriots
 ("4984", "pl", "", "18 of 31, 217 yards, 2 TDs, 1 INT; 8 carries, 70 yards. Stopped on two goal-line sneaks late."),
 ("8138", "pl", "", "15 carries, 53 yards, 1 TD."),
 ("4983", "pl", "down", "4 catches, 35 yards, with 1 catch for 8 yards at halftime."),
 ("8134", "pl", "up", "5 catches on 7 targets, 90 yards, including a 61-yard TD."),
 ("10236", "pl", "up", "4 catches on 7 targets, 41 yards, 1 TD, his first double-digit PPR game since Week 9. Lined up split out for most routes."),
 ("7611", "pl", "up", "17 carries, 92 yards; 4 catches, 24 yards. Stopped at the 1 on a TD chance."),
 ("3214", "pl", "up", "2 catches, 33 yards, and a 25-yard TD."),
 # Texans at Steelers
 ("5892", "pl", "down", "7 carries, 10 yards (1.4 a carry); 4 catches, 29 yards."),
 ("12474", "pl", "", "10 carries, 45 yards; 2 catches, 14 yards."),
 ("7569", "ez", "down", "3 catches on 7 targets, 15 yards, after four straight double-digit games. A red-zone drop led to an INT."),
 ("5001", "pl", "down", "1 catch on 2 targets, 5 yards."),
 ("8228", "pl", "up", "18 carries, 63 yards; 3 catches, 24 yards, with 10 touches on the final two drives."),
 ("5846", "pl", "", "4 catches on 7 targets, 59 yards."),
]
T = [
 ("DET", "pl", "down", "Penei Sewell has an MCL sprain. Isaac TeSlaa caught the only receiving TD."),
 ("ATL", "pl", "down", "Michael Penix left on the opening drive with a shoulder injury. Andy Dalton: 23 of 40, 253 yards, 1 TD, 2 INTs."),
 ("CHI", "pl", "", "Kalif Raymond left in the first quarter with an injury; Zavion Thomas caught a TD on 29 snaps."),
 ("CLE", "pl", "up", "Shedeur Sanders in his first start: 14 of 21, 209 yards, 2 TDs, and 75 rushing yards."),
 ("NO", "pl", "", "Tyler Shough may miss the rest of the season, which keeps Spencer Rattler as the starter. Alvin Kamara appears to be out of the rotation."),
 ("SF", "pl", "", "Deebo Samuel missed the game with a shoulder injury."),
 ("NYG", "pl", "", "Cam Skattebo missed the game with a calf injury."),
 ("LAC", "pl", "down", "Justin Herbert: 17 of 28, 189 yards, no TDs, 2 INTs."),
 ("ARI", "pl", "up", "Kedon Slovis in his first start: 17 of 23, 309 yards, 3 TDs, 1 INT. Harrison Wallace III caught all 10 of his targets for 114 yards."),
 ("NE", "ez", "up", "Tommy DeVito: 19 of 25, 265 yards, 2 TDs, 31 rushing yards. Eli Raridon caught a TD and has 130 total yards over the last two games."),
 ("HOU", "pl", "", "Xavier Hutchinson led the Texans with 83 receiving yards."),
]
path = sys.argv[1] if len(sys.argv) > 1 else "notes.json"
n = json.load(open(path))
FEEDS = {"pl", "ez"}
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
