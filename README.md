# Gambling Baptist

Sleeper export tool for the Gambling Baptist league app.

Open https://bperret.github.io/Gambling-Baptist-/ on any phone or computer, tap **Export league**, and save `league-export.json`.
The page reads only Sleeper's public league data and keeps nothing.

This repo holds only the Sleeper export tool. The Gambling Baptist app itself is a Claude artifact: https://claude.ai/artifact/6s6aBtqinFDfWT6L7iUyi2. Its README, with how the export feeds the app, is at https://claude.ai/artifact/68YmbbJbHetu265PT3Kric.

Keep the shape of `league-export.json` stable. The app reads it, so a change here must change the app in the same step.
