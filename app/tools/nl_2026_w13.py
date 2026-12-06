# Newsletter gleanings, The FF Newsletter of Dec 3, 2026 (games through Week 12). PDF from Benton.
# Rostered offensive players only. Facts only: no defenders, no trade or waiver advice, no trivia.
# Facts already in the Week 12 Late-Round / Pitcher List / Endzone View notes were left out.
# Tone: "up" (green), "down" (red), "" (neutral). Run: python3 tools/nl_2026_w13.py  (replaces the nl items in notes.json)
import json, sys
WK = 12
P = [
 ("9221", "up", "On pace for 2,649 scrimmage yards, past the single-season record (Chris Johnson, 2,509). Week 12 was his third 40-point game. 3rd in rushing yards over expected per attempt (+1.37)."),
 ("7594", "up", "44 points in Week 12 against a Tampa Bay defense that had allowed opposing backs 9.8 rushing points a game. 6th in rushing yards over expected per attempt (+0.81)."),
 ("11586", "up", "Leads all backs with 100+ carries in rushing yards over expected per attempt (+1.42). The first Rams back under Sean McVay with 30+ carries in a game."),
 ("8151", "up", "2nd among backs with 100+ carries in rushing yards over expected per attempt (+1.40)."),
 ("11584", "up", "4th among backs with 100+ carries in rushing yards over expected per attempt (+0.97)."),
 ("9509", "up", "5th among backs with 100+ carries in rushing yards over expected per attempt (+0.94)."),
 ("5967", "up", "RB8 in points a game since Week 8."),
 ("13279", "up", "WR9 in points a game since Week 8. His 145 yards (Week 4) and 141 (Week 12) are the two biggest receiving games by a rookie this season."),
 ("10219", "", "Week 12 without Bhayshul Tuten: 50% of the backfield's opportunities, an 18.2% route share, and 2 of 3 goal-line carries. Ameer Abdullah had 38.5% of the opportunities and the higher route share (27.3%). The first player this season with 3 first-half rushing TDs."),
 ("9487", "down", "Shoulder injury; reportedly could miss multiple weeks."),
 ("13394", "up", "2.26 yards per route run this season, 16th of 90 qualifying receivers."),
 ("11631", "down", "0.82 yards per route run this season, 85th of 90 qualifying receivers. 24 routes on 34 dropbacks in Week 12."),
 ("9229", "up", "In his first start, the Colts scored 30 points (tied for their season high) on 386 yards, their second most."),
 ("11632", "", "330 receiving yards since JJ McCarthy took over in Week 7, 2nd on the Giants behind Malachi Fields (350)."),
 ("8131", "", "257 receiving yards since JJ McCarthy took over in Week 7, 3rd on the Giants."),
 ("13296", "down", "3 games with Kyle McCord: 26 targets, 8 catches, 150 yards."),
 ("12507", "up", "In his 3 games with 15+ touches: 99.7 rushing yards a game (RB5), 14.8% explosive runs (RB5), and 18.6 points a game (RB8)."),
 ("12474", "down", "Between 7.5 and 12.5 PPR points in each of his last 9 games. Last among backs with 100+ carries in rushing yards over expected per attempt (-0.91), with 134 touches and no 20-yard gain (2nd most)."),
 ("8132", "up", "Week 12 after Bam Knight left with a back injury: 91.4% of snaps, a 70% route share, 80% of designed carries, and 85.2% of the backfield's expected fantasy points."),
 ("7543", "", "Share of the backfield's expected fantasy points since his return: 27.7% in Week 10, 40.9% in Week 11, 85.5% in Week 12. 86 touches and no TD, 22 more touches than any other scoreless player."),
 ("5872", "up", "3.17 fantasy points per target, the most in the league."),
 ("9488", "up", "Leads the NFL with 1,345 receiving yards, the most through 11 games in the Super Bowl era, and 11 receiving TDs. 4.41 yards per route run against the blitz, 2nd in the league."),
 ("6801", "up", "2.42 fantasy points per target, tied for 3rd in the league."),
 ("4217", "up", "4.97 yards per route run against the blitz, the most in the league (50+ routes). 0.36 targets per route run, tied for 2nd."),
 ("7547", "up", "0.36 targets per route run, tied for 2nd in the league."),
 ("7564", "", "Last two games: 6 catches, 46 yards, 0.69 yards per route run (102nd), his first two-game stretch under 60 yards. Career without Tee Higgins: 9.5 targets (28.3% share), 6.3 catches, 86 yards, and 0.7 TDs a game."),
 ("8137", "", "On pace for 90 catches, 1,232 yards, and 9 TDs, after 93, 1,429, and 9 in 2025."),
 ("13276", "up", "9th of 121 receivers in yards per route run."),
 ("8146", "", "22nd of 121 receivers in yards per route run."),
 ("11576", "up", "5th of 41 backs in yards after contact per carry."),
 ("13294", "", "Has played more than half the season with Tanner McKee or Joe Milton at quarterback, after missing much of the offseason with a hamstring injury. Jalen Hurts was 30th in yards per attempt (6.1). Milton was QB1 in Week 12 (31.7 points)."),
 ("12512", "down", "Tied for 2nd worst among backs with 100+ carries in rushing yards over expected per attempt (-0.83)."),
 ("12527", "down", "Tied for 2nd worst among backs with 100+ carries in rushing yards over expected per attempt (-0.83)."),
 ("9224", "down", "184 touches without a 20-yard gain, the most in the league, and -0.77 rushing yards over expected per attempt (4th worst). Last four weeks: 54 touches for 224 yards; Samaje Perine has 45 for 243."),
 ("5892", "down", "103 touches without a 20-yard gain, 4th most in the league."),
 ("13287", "down", "87 touches without a 20-yard gain, 5th most in the league."),
 ("6794", "down", "100+ receiving yards in 1 of his last 22 games."),
 ("12545", "down", "2nd most yards lost this season on uncatchable throws to open receivers."),
 ("1166", "down", "3rd most yards lost this season on uncatchable throws to open receivers."),
 ("421", "down", "4th most yards lost this season on uncatchable throws to open receivers."),
 ("11563", "down", "32nd of 32 qualifying quarterbacks in dropback success rate. Last of 220 quarterbacks with 1,500+ career attempts in yards per completion."),
 ("13345", "down", "Since taking over as the lead back in Week 8: 3.51 yards per carry (RB44), 3.6% explosive runs (RB49), and -0.46 rushing yards over expected per attempt. 73.6% of his points have come from TDs and catches; RJ Harvey was the main pass-catching back before his Week 7 injury."),
 ("12514", "down", "With Jalon Daniels: 12.8 points a game and a 31.5% target share. With Baker Mayfield: 8.7 and 19.2%. Mayfield is 31st of 32 in EPA per dropback."),
 ("4984", "down", "7-7 in 14 career December games against playoff teams, 30th of 31 quarterbacks in completion rate in those games. Threw multiple red-zone interceptions in Week 12."),
 ("7021", "down", "67 rushes and none inside the 5-yard line, the most of any back."),
 ("13286", "down", "64 rushes and none inside the 5-yard line, 2nd most of any back."),
 ("9753", "down", "57 rushes and none inside the 5-yard line, 3rd most. 64 touches without a TD."),
 ("11646", "", "62 points in Weeks 1 and 12 combined, and 61.2 in Weeks 2 to 11."),
 ("9484", "down", "2026: 66% catch rate, 6.6 yards per target, and 1.30 yards per route run, down from 73%, 11.1, and 2.66 in 2025. 3 TDs on 3.0 expected, after 13 on 4.6 expected the last two seasons."),
 ("12533", "", "15.7 points in Week 12 on 17 total yards: 1.21 yards per touch, the lowest in any 15-point game in at least 25 years."),
 ("12526", "up", "93 targets, 808 yards, and 4 TDs in 11 games: a 25.1% target share and 12 red-zone targets (10th among receivers). WR13 in total points, with the highest-scoring game by any receiver this season (45.2, Week 4). Caught all 6 targets in Week 12."),
]
T = [
 ("CAR", "up", "Brad Idzik's offense is 7th in pass rate over expected, 4th when in multi-tight end sets, 3rd in RPO rate, and 5th in play action. Week 12 at Tampa Bay was the 3rd best yards-per-play game by any team this season."),
 ("TEN", "up", "Since Week 8: 2nd in success rate, 9th in EPA per play, and 1st in neutral-situation pace. Cam Ward is QB5 in points a game. The defense is 31st in yards per play allowed and has given up 37 to 51 points in each of its last four games."),
 ("NYJ", "", "13th in opponent-adjusted offensive EPA per play, 26th on defense."),
 ("DAL", "", "Receivers have 152 catches (tied for the most allowed), 2,124 yards (2nd most), and 15 TDs (tied for the most) against the defense."),
 ("MIN", "", "The defense has allowed the 3rd fewest PPR points to receivers."),
 ("NO", "", "The defense has allowed the 5th fewest PPR points to receivers."),
]
path = sys.argv[1] if len(sys.argv) > 1 else "notes.json"
n = json.load(open(path))
items = [x for x in n.get("items", []) if x.get("src") != "nl"]
teams = [x for x in n.get("teams", []) if x.get("src") != "nl"]
items += [{"pid": p, "wk": WK, "tone": t, "text": s, "src": "nl"} for p, t, s in P]
teams += [{"team": k, "wk": WK, "tone": t, "text": s, "src": "nl"} for k, t, s in T]
n["items"], n["teams"] = items, teams
json.dump(n, open(path, "w"), ensure_ascii=False, indent=1)
print("nl items", len(P), "team lines", len(T))
