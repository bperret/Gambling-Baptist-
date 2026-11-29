# Builds hurt.json for the Book of Numbers: every player-week the NFL listed a player as hurt.
# Sources (nflverse, public): the weekly NFL injury report and the weekly roster status file.
#   hurt = on a reserve-injury list that week (R01 IR, R48 IR designated to return, R04 PUP, R05 non-football injury),
#          or Out / Doubtful / Questionable on that week's game report with an injury listed.
# The app uses these flags only to confirm a mid-game exit. Missed games come from Sleeper's usage data.
# Usage: python3 -I tools/absences.py 2026 hurt.json   (downloads into a fresh folder under /tmp)
import csv, json, os, subprocess, sys, tempfile
season, out = sys.argv[1], sys.argv[2]
base = "https://github.com/nflverse/nflverse-data/releases/download"
tmp = tempfile.mkdtemp(prefix="nflv-")
files = {"inj": f"{base}/injuries/injuries_{season}.csv", "wr": f"{base}/weekly_rosters/roster_weekly_{season}.csv"}
for k, u in files.items():
    subprocess.run(["curl", "-sSLf", "--max-time", "180", "-o", os.path.join(tmp, k + ".csv"), u], check=True)
INJ_RES = {"R01", "R48", "R04", "R05"}
wr = list(csv.DictReader(open(os.path.join(tmp, "wr.csv"))))
gs2sl = {x["gsis_id"]: x["sleeper_id"] for x in wr if x.get("sleeper_id")}
hurt = {}
for x in wr:
    if x["status"] == "RES" and x["status_description_abbr"] in INJ_RES and x.get("sleeper_id"):
        hurt.setdefault(x["week"], set()).add(x["sleeper_id"])
for x in csv.DictReader(open(os.path.join(tmp, "inj.csv"))):
    sl = gs2sl.get(x["gsis_id"])
    if sl and x["report_status"] in ("Out", "Doubtful", "Questionable") and x["report_primary_injury"] and "Not injury" not in x["report_primary_injury"]:
        hurt.setdefault(x["week"], set()).add(sl)
weeks = sorted(hurt, key=int)
json.dump({"season": season, "through": int(weeks[-1]) if weeks else 0, "weeks": {w: sorted(hurt[w]) for w in weeks}}, open(out, "w"), separators=(",", ":"))
print("hurt.json", season, "weeks", weeks[0] if weeks else "-", "to", weeks[-1] if weeks else "-", "player-weeks", sum(len(v) for v in hurt.values()))
