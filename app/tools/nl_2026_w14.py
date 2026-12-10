# Newsletter gleanings, The FF Newsletter of Dec 10, 2026 (games through Week 13). PDF from Benton.
# Replaces the Dec 3 issue (nl_2026_w13.py). Rostered offensive players only (Week 13 rosters).
# Facts only: no defenders, no trade or waiver advice, no trivia, no highlight clips.
# Facts already in the Week 13 Late-Round notes (lr_2026_w13.py) were left out.
# Tone: Analysis & Hype "up", Cold Water "down", the rest "". Run: python3 tools/nl_2026_w14.py notes.json
import json, sys
WK = 13
P = [
 # Analysis & Hype
 ("4046", "up", "Five 300-yard games in 12 starts, as many as in his previous 30. Best sack rate in the NFL (3.3%) despite pressure on 35% of dropbacks; QB3 in points since Week 7."),
 ("9500", "up", "Leads the league in yards per route run (3.91). With the Chiefs: 17 catches, 211 yards, 1 TD, and first downs on 26% of routes; 4 third-down conversions on Thursday, the first Chief with 4 since 2023."),
 ("9488", "up", "2nd in yards per route run (3.79), the 3rd best mark through Week 12 in PFF history; his 2025 season is 1st. Since 2025: 2,778 yards and 19 TDs on 770 routes. 3rd in points per target."),
 ("2216", "up", "3rd in yards per route run (3.40)."),
 ("6786", "up", "4th in yards per route run (2.93)."),
 ("1466", "up", "A play of 18+ yards in 10 of 11 games, including 7 straight. Only Brock Bowers has more plays of 15+ yards."),
 ("13337", "up", "Most tackles avoided per touch among 35 backs with 100+ touches (0.33)."),
 ("8151", "up", "2nd in tackles avoided per touch among backs with 100+ touches (0.32) and 3rd in rushing yards over expected per attempt (+1.10)."),
 ("13279", "up", "4th among all receivers in yards per route run (3.02). Three 140-yard games, tied for the 3rd most by a rookie in the Super Bowl era."),
 ("11620", "up", "Leads the league in points per target. 60+ yards in 5 of his last 6 games, 4 TDs in his last 2, and 2nd among receivers in the team's EPA per dropback with him on the field vs. off (+0.381)."),
 ("8146", "up", "1st among receivers in the team's EPA per dropback with him on the field vs. off (+0.430)."),
 ("12514", "up", "3rd among receivers in the team's EPA per dropback with him on the field vs. off (+0.287)."),
 ("7569", "up", "4th among receivers in the team's EPA per dropback with him on the field vs. off (+0.269)."),
 ("7564", "up", "5th among receivers in the team's EPA per dropback with him on the field vs. off (+0.242)."),
 ("8167", "up", "2nd in the league in points per target."),
 ("11560", "up", "62 career TD passes before his 20th interception, the 3rd most in NFL history."),
 ("9221", "up", "352.9 points through 12 games, the 5th most by a back since 1999. 56 rushing TDs in his first four seasons, tied with Terrell Davis for the most ever. 2nd in rushing yards over expected per attempt (+1.13)."),
 ("11586", "up", "Leads backs with 100+ carries in rushing yards over expected per attempt (+1.41). Week 13: 83% of snaps, 83% of the backfield's carries, and a 70% route rate."),
 ("7594", "up", "4th in rushing yards over expected per attempt (+0.78)."),
 ("11584", "up", "Week 13 without Kenny Gainwell: 15 of 21 backfield routes (all 3 targets) and 26.6 expected points, the most of any back. 5th in rushing yards over expected per attempt (+0.70)."),
 ("8138", "up", "6th in rushing yards over expected per attempt (+0.69)."),
 ("4034", "", "16 TDs on 207 touches, one fewer TD than in 2025 on half the touches (413)."),
 ("12489", "", "In his return (late garbage time removed): 20% of the backfield's rushes, no goal-line snaps, and a 37% route share with 4 targets."),
 ("13345", "", "With RJ Harvey back (late garbage time removed): 75% of the backfield's rushes, every goal-line snap, and a 33.3% route share with 1 target."),
 ("8183", "up", "Leads the NFL in completion rate (71%), TD rate (8.3%), yards per attempt (9), and total yards per dropback (8.5). No quarterback has ever finished a 70-8-9 season. QB5 in points since Week 7."),
 ("6770", "up", "QB1 in points since Week 7 (180.34)."),
 ("3294", "up", "QB2 in points since Week 7 (158.44)."),
 ("12522", "up", "QB4 in points since Week 7 (123.88)."),
 ("7523", "up", "7.6 total yards per dropback, tied for 2nd in the league."),
 ("11565", "up", "7.5 total yards per dropback, 4th in the league."),
 ("12506", "up", "With Shedeur Sanders at quarterback since 2025: 2.06 yards per route run, 0.26 targets per route, and 0.52 points per route. Without him: 1.73, 0.22, and 0.39."),
 ("12492", "up", "Week 13: 8 catches on 8 targets, 2 TDs, 31.5 points (WR2), 52% of the air yards, and half the red-zone targets, on 61% of snaps (most among Broncos receivers). Bo Nix has a 147.5 passer rating throwing to him, 2nd among 93 receivers."),
 ("13269", "up", "QB9 over the last three weeks at 17.9 points a game, with 18 runs in his three starts, all without Brock Bowers."),
 ("11603", "up", "4 rushing TDs this season, more than Ashton Jeanty, Breece Hall, and Chase Brown combined (3)."),
 # Cold Water
 ("6770", "down", "16.8 points a game since Week 11 (QB15). Hit 36 times in the last three games, 7 more than any other quarterback, including 15 on Sunday, his most since 2020."),
 ("4984", "down", "15.9 points a game since Week 9 (QB22), with 7 TDs and 8 INTs over the last six weeks. The Patriots swept the Bills for the first time since 2019."),
 ("4892", "down", "5.2 total yards per dropback, tied for 30th."),
 ("10229", "down", "Three games since Josh Downs arrived: 60.2% route rate, 17.4% target share, 9.6 expected PPR points a game, all outside the top 40 receivers."),
 ("12501", "down", "12 drops with 5 games left. The most in a season over the last decade is 14."),
 ("12519", "down", "11.2 points a game in his first 5 games, 20.1 in the next 4 (17+ in all 4), and 6.4 in his last 3 (under 9 in all 3)."),
 ("8112", "down", "One of three receivers since 1999 with 950+ yards and 2 or fewer TDs through 12 games. Tied for 75th in end-zone targets (3)."),
 ("8144", "down", "950+ yards and 2 or fewer TDs through 12 games, one of three receivers to do it since 1999 (Drake London is another). Tied for 75th in end-zone targets (3)."),
 ("11632", "down", "95th among receivers in the team's EPA per dropback with him on the field vs. off (-0.354)."),
 ("12474", "down", "Between RB22 and RB35 in 10 straight games: 8.5 points on a 45% snap share and 8.5 on 99%. 3rd worst in rushing yards over expected per attempt (-0.81)."),
 ("12533", "down", "Last among backs with 100+ carries in rushing yards over expected per attempt (-0.97)."),
 ("12527", "down", "2nd worst in rushing yards over expected per attempt (-0.83)."),
 ("9224", "down", "Tied for 4th worst in rushing yards over expected per attempt (-0.70)."),
 ("12512", "down", "Tied with Chase Brown for 4th worst in rushing yards over expected per attempt (-0.70)."),
 ("8155", "down", "6th worst in rushing yards over expected per attempt (-0.68)."),
 ("5967", "up", "RB5 in points a game since Week 7 (21.0). His 37 carries on Sunday produced 11.7 PPR points, the fewest of the 35 games with 37 carries since 1999."),
 ("8132", "", "141 rushing yards and 113 after contact in Week 13 with a long of 12, the shortest long run in any 140-yard game since 2000."),
 ("9509", "down", "Over 16 half-PPR points twice since Week 5. Target share fell from 18% in 2025 to 13.8% before Week 13; Atlanta is 27th in EPA."),
 ("10219", "down", "Week 13: 36.8% of the backfield's carries, a 28.1% snap share, 9.5% route share, and 16.7% of red-zone snaps. Jacksonville also signed JK Dobbins."),
 ("2359", "up", "Week 13: 63.2% of the backfield's carries, a 23.8% route share, and 33.3% of red-zone snaps."),
]
T = [
 ("KC", "", "2nd in pass rate over expected over the last five weeks (+6.7%). The Chiefs have 200 more penalty yards than their opponents this season."),
 ("CIN", "", "1st in pass rate over expected over the last five weeks (+11.3%)."),
 ("HOU", "", "3rd in pass rate over expected over the last five weeks (+5.7%)."),
 ("CLE", "", "4th in pass rate over expected over the last five weeks (+5.4%)."),
 ("MIN", "up", "With Kirk Cousins (Weeks 10 to 13): 8th in EPA per play (0.02) and 7th in success rate (44.9%). Weeks 1 to 9: 31st (-0.21) and 30th (36.4%). 5th in pass rate over expected over the last five weeks (+5.2%)."),
 ("PIT", "up", "Mason Rudolph's two starts, both against above-average defenses: 9.13 adjusted net yards per attempt and 0.272 EPA per dropback (each would rank 2nd this season), and the lowest pressure-to-sack rate (6.3%)."),
 ("LAC", "down", "Blitzed on 24% of dropbacks, the least in the NFL, but sacked on 11.1%, the most."),
]
path = sys.argv[1] if len(sys.argv) > 1 else "notes.json"
n = json.load(open(path))
items = [x for x in n.get("items", []) if x.get("src") != "nl"]
teams = [x for x in n.get("teams", []) if x.get("src") != "nl"]
seen = set()
for p, tone, txt in P:
    assert txt not in seen; seen.add(txt)
    items.append({"pid": p, "wk": WK, "tone": tone, "text": txt, "src": "nl"})
teams += [{"team": k, "wk": WK, "tone": tone, "text": txt, "src": "nl"} for k, tone, txt in T]
n["items"], n["teams"] = items, teams
json.dump(n, open(path, "w"), ensure_ascii=False, indent=1)
print("nl items", len(P), "team lines", len(T))
