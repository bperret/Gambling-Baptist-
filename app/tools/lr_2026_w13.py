# Gleanings, Late-Round Monday data dump for Week 13 (JJ Zachariason, Dec 7, 2026; PDF from Benton).
# Replaces only the lr lines; pl, ez, and nl stay as they are.
# Rostered offensive players only (Week 13 rosters). Facts only: no defenders, no advice, no trivia.
# QB points are standard points, other positions PPR points, as the source states them.
# Run: python3 tools/lr_2026_w13.py notes.json
import json, sys
WK = 13
P = [
 # Chiefs at Rams (Thursday)
 ("8151", "", "62% snap share, his lowest of the season, but an 83% rush share (kneels removed), in line with his usual. He and Emmett Johnson shared the field for 3 snaps."),
 ("13337", "up", "42% snap share and 36% route share against the Rams, both season highs in a game with Kenneth Walker."),
 ("9500", "up", "48% route share. Route shares since he joined the Chiefs: 21%, 33%, 36%, 48%. Leads all receivers with 50+ routes since Week 10 in targets per route run."),
 ("10229", "", "71% route share, his highest in a game with Josh Downs. 26% slot rate; 31% since Downs arrived, 49% before."),
 ("12718", "", "19% target share since Puka Nacua's season-ending injury, the highest of any Ram."),
 ("11586", "up", "Three career games at a 50% snap share or more, all in his last three. His only two career games with over half the team's rushes came the last two weeks."),
 ("8150", "down", "15% rush share against the Chiefs, his lowest in a game since 2022."),
 ("421", "down", "QB20 in standard points a game since Week 5."),
 # Falcons at Lions
 ("8112", "", "Scored in Week 13, his first TD since Week 7 and his second of the season."),
 ("9509", "up", "28% target share against the Lions, his highest since Week 1. 23% targets per route run with Michael Penix on the field this year; 42% when Penix is off."),
 ("7553", "", "74% route share, 2nd on the Falcons."),
 ("8148", "down", "7% target share, his lowest of the season and the second time under 10%. Single-digit PPR points in three of his last five games."),
 ("3163", "down", "22.2 standard points a game in Weeks 1 to 7. 14.4 a game over the six games since."),
 ("10859", "", "26% target share against the Falcons, his season high, but 5.3 PPR points. Over 10 PPR points in one of his last seven games."),
 # Jaguars at Bears
 ("12519", "up", "Led the Bears with a 71% route share on a 52% snap share, the first time he has led the team in routes this season. 21% target share."),
 ("11620", "up", "24% target share against Jacksonville, his season high. 20.3 PPR points a game over his last four, after 9.1 over his first eight."),
 ("13322", "down", "34% route share in Week 13, down from 72% of dropbacks after Colston Loveland's injury the week before."),
 ("6790", "", "Weeks 5 to 10 without Kyle Monangai: 70% snaps, 62% rush share, 42% route share, 18.1 PPR points a game. Outside that stretch: 53%, 44%, 37%, and 11.2."),
 ("12534", "", "One fewer rush than D'Andre Swift over the last two weeks, but Swift has run twice as many routes."),
 ("13394", "", "Ran more routes than any other Jaguar in Week 13, for a 17% target share."),
 ("5947", "up", "15 targets for a 40.5% target share, by far his season high, on one fewer route than Josh Cameron."),
 ("7523", "up", "Rushing TDs in back-to-back games after none in the first 11 weeks. He had 9 rushing TDs in 2025."),
 ("2359", "up", "48% snap share, most among Jaguars backs; Chris Rodriguez Jr. had 28%. In the first half alone he played 16 snaps to Rodriguez's 13."),
 # Bengals at Browns
 ("6770", "down", "Under 20 standard points in each of his last three games, after 22+ in seven straight."),
 ("7564", "up", "23 targets, 2nd most by any player in a game this season (Puka Nacua had 24). His 15 first-half targets are the most by any player in a half this season."),
 ("9224", "down", "Snap shares of 58%, 60%, and 61% over his last three, three of his four lowest of the season. 7.3 rushes a game in that span, and 1 goal-line rush to Samaje Perine's 4."),
 ("4147", "up", "4 goal-line rushes to Chase Brown's 1 over the last three games."),
 ("12512", "", "61% snap share with a positive game script, his highest in a game with a healthy Dylan Sampson. No 100-yard rushing game since Week 5 of 2025."),
 ("12506", "up", "9 targets; no other Brown had more than 3. 3rd in tight end target share since Week 7 (4+ games), behind Trey McBride and Tyler Warren."),
 ("13346", "", "A game-time decision; ran a route on 53% of dropbacks. Jerry Jeudy ran 5 more routes (70%)."),
 # Commanders at Titans
 ("12522", "up", "22+ standard points in four of his last five games, after under 10 in four of his first seven."),
 ("13279", "up", "36% target share on an 89% route share. 174 first-half yards, the most by any player in a half this season, and 1st among 162 rookie receivers since 2016 with 200+ routes in yards per route run (3.02)."),
 ("5967", "", "37 carries for 105 yards, the most rushes in a game this season by 5 and tied for the most in a game since 2009. 24.8 expected PPR points, 11.2 scored."),
 ("2449", "", "84% route share, a season high."),
 ("8210", "up", "76% route share with Antonio Williams out, and the team lead in targets (6)."),
 ("12533", "", "14 of 16 running back rushes against Tennessee: 48 yards after contact and 45 rushing yards in total."),
 # Saints vs Packers
 ("9484", "down", "7% target share against the Saints, his lowest of the season."),
 ("5850", "up", "Back in Week 13: 64% of snaps, 69% of the rushes, and a 14% target share. A 14% target share or better in three of his four games this year."),
 ("8167", "up", "Five 100-yard games this season, after six in his career before it."),
 ("12501", "up", "Top 15 among receivers in expected PPR points in seven straight games."),
 ("7543", "down", "41% snap share to Audric Estime's 49%; Estime had 19 carries to his 17 and 5 routes to his 4. Season rushing success rate 34.5% (Estime 42.6%), yards after contact per attempt 2.48 (Estime 2.85)."),
 ("8144", "down", "1.9 PPR points on a 32% target share, his lowest score with a normal snap share since Week 4 of 2023."),
 ("11834", "up", "90% route share against Green Bay (tied with Chris Olave), his highest since Week 9. Target shares of 21% and 23% over his last two."),
 ("13281", "", "9% target share. Since his 39% in Week 10: 5%, 18%, 9%. Back-to-back 80% route shares, after 43% three weeks ago."),
 # 49ers at Giants
 ("11565", "", "Multiple TD passes for the first time this season. His high is still 17.1 standard points (against Washington)."),
 ("11632", "down", "18% target share, his lowest since Week 2. 26% target share since JJ McCarthy took over, but 11.6 PPR points a game."),
 ("6130", "", "77% of snaps without Cam Skattebo, but a 40% rush share. Ran 23 of 26 possible routes at running back."),
 ("1479", "up", "21% target share: 7 catches on 7 targets, 99 yards, 1 TD. As a 49er, 17% targets per route run with Deebo Samuel on the field and 30% without him."),
 # Chargers at Buccaneers
 ("12507", "", "Season-high 73% rush share, but a 24% route share. Keaton Mitchell ran 18 routes to his 8."),
 ("11635", "up", "33% target share against Tampa Bay. In his five games with a 75%+ route share: target shares of 20%, 20%, 15%, 33%, 38%, and 13.4 PPR points a game."),
 ("11584", "up", "Every Buccaneers running back rush with Kenny Gainwell out: 30 of 30."),
 ("12514", "up", "28% target share. 15.2 expected PPR points a game since Week 5, top 20 among receivers; he has scored 2.4 a game below that."),
 # Dolphins at Broncos
 ("7526", "", "Led the Broncos with only a 54% route share with Bo Nix on the field; 19% target share."),
 ("12492", "up", "Season-high 30% target share (31% with Bo Nix), his first game over 20% since Week 1 and his first over 60 yards."),
 ("11563", "", "3 TD passes for the first time this season and 22.4 standard points, but no rushing points for the fifth straight game."),
 ("13345", "down", "With RJ Harvey back and Bo Nix on the field: 64% snap share, 60% rush share, 32% route share, 4% target share. Without Harvey: 75% snaps, 63% rushes, 52% routes, 18% targets."),
 ("12495", "down", "Last snap came at the end of the second quarter. In the second half Kaytron Allen played 13 snaps to Jaylen Wright's 11."),
 ("13296", "up", "No game under a 20% target share since Week 8; 27.5% over his last five."),
 # Eagles at Cardinals
 ("11557", "down", "Completed half of his throws under 10 air yards, his season low. Air yards per attempt fell from 17.2 in Week 12 to 7.6."),
 ("7525", "up", "31% target share. Under 32% in only one of his seven games (27%, Week 1); about 18 expected PPR points or more in five of seven."),
 ("4866", "", "23.8 PPR points on 38% of snaps. Ran 2 routes to Will Shipley's 16."),
 ("11577", "up", "Led the backfield with 16 routes to Saquon Barkley's 2."),
 ("8132", "up", "With Bam Knight and Jeremiyah Love out: 78% snap share, 76% rush share, 52% route share. His 21.8 PPR points trail only his 36-point Week 8."),
 ("8130", "down", "17% target share against the Eagles, his first game under 20% this season."),
 # Panthers at Vikings
 ("6794", "up", "Target shares since Kirk Cousins arrived: 43%, 21%, 46%, 49%. 165 first-half yards, 2nd most by any player in a half this season."),
 ("9756", "", "Returned with a 48% route share and 5 targets. Cody White ran 7 more routes without a target."),
 ("8408", "", "Played 3 more snaps than Aaron Jones and had 3 more rushes."),
 ("4199", "", "Within 3 snaps of Jordan Mason, with 1 more route and 3 fewer rushes."),
 ("7594", "up", "83% snap share. 85% since Week 2, when Jonathon Brooks was first hurt, the highest of any back (Bijan Robinson is 2nd at 78%)."),
 ("11646", "down", "57.3 PPR points over his last 7 games, 49.2% of them in Week 12."),
 ("12526", "up", "28% target share and 22.4 PPR points, the third receiver to score 20+ against the Vikings this year."),
 # Bills at Patriots
 ("7611", "up", "85% snap share, his highest since Week 1, a season-high 59% rush share, and a 68% route share (2nd highest). 12+ PPR points in five of his last six."),
 ("4984", "down", "14.3, 18.9, and 14.2 rushing points in Weeks 1 to 3. Over 10 rushing points in one game since."),
 ("8134", "up", "Led the Bills in routes with a 23% target share. 23% over his last three games, after 18.5% in Weeks 1 to 10."),
 ("4983", "down", "72% route share but a 16% target share, his lowest in a completed game this season."),
 ("8138", "", "47% route share, his highest since Week 6, but a 6% target share; none above 10% since Week 2. 14.3 PPR points, his first game under 16 since Week 1."),
 # Texans at Steelers
 ("7021", "down", "Left after 7 snaps with a concussion."),
 ("8228", "up", "After Rico Dowdle left: 86% snap share, 78% rush share, 67% route share, and a 9.5% target share."),
 ("5846", "up", "Led the Steelers in routes (27) and target share (25%). Target shares of 31% and 25% in his two games with Mason Rudolph."),
 ("9758", "down", "11.8 standard points against the Steelers, his first game under 20 since Week 7 and the second since Week 3."),
 ("12474", "up", "Out-snapped David Montgomery 32 to 26, with 10 carries to 7. Season: 9% of runs for 10+ yards and a 37% success rate (Montgomery 5% and 24.5%)."),
 ("5892", "down", "Out-snapped by Woody Marks 32 to 26, with 7 carries to Marks' 10."),
 ("7569", "down", "18% target share and 4.5 PPR points, his second-worst game of the season, on 13.9 expected points (a three-week high)."),
]
T = [
 ("LAR", "", "Since Puka Nacua's season-ending injury the Rams have a league-low 39.7% pass rate."),
 ("CIN", "", "With Tee Higgins out, Andrei Iosivas led the Bengals in route share with Joe Burrow on the field: 6 targets (13%)."),
 ("TEN", "", "Only Carnell Tate reached a 60% route share against Washington. Without Chimere Dike, Xavier Restrepo had career highs in route share (52%) and target share (28%)."),
 ("WAS", "up", "Marcus Mariota's +0.23 EPA per dropback against Tennessee was the best game by a Commanders quarterback this season."),
 ("NO", "", "42% pass rate and 24 pass attempts in Week 13, both season lows."),
 ("SF", "", "George Kittle and Christian McCaffrey ran the most routes on Sunday. The 49ers have run a play while trailing by 7+ in only two games (Weeks 7 and 12)."),
 ("MIA", "down", "One offensive TD a game over the last five games."),
 ("PHI", "", "12 or 13 personnel on 30%+ of plays, the second time this season. Eli Stowers led the tight ends with a 31% route share."),
 ("NE", "", "No Patriot reached an 80% route share against the Bills. Demario Douglas led with 26 routes (77%) and 7 targets (28%); Romeo Doubs had a 35% route share in his return."),
 ("PIT", "up", "The Steelers' two best EPA per dropback games this season are their last two, both started by Mason Rudolph."),
]
path = sys.argv[1] if len(sys.argv) > 1 else "notes.json"
n = json.load(open(path))
items = [x for x in n.get("items", []) if x.get("src") != "lr"]
teams = [x for x in n.get("teams", []) if x.get("src") != "lr"]
seen = set()
for p, tone, txt in P:
    assert txt not in seen; seen.add(txt)
    items.append({"pid": p, "wk": WK, "tone": tone, "text": txt, "src": "lr"})
teams += [{"team": k, "wk": WK, "tone": tone, "text": txt, "src": "lr"} for k, tone, txt in T]
n["items"], n["teams"] = items, teams
json.dump(n, open(path, "w"), ensure_ascii=False, indent=1)
print("lr week", WK, "player notes", len(P), "team notes", len(T))
