# Wrapped Games

**English** · [Español](README.es.md)

How much of your gaming year happened outside Steam? Wrapped Games brings **Steam, Heroic, Lutris, Heronite and optional VALORANT match history** together in one offline HTML report for Linux.

![2026 overview with The Witcher 3, Celeste and Dungeons & Degenerate Gamblers on the podium](docs/cover.jpg)

The original overview shows my 2026 launcher history before adding VALORANT. **139 h 25 min** of my estimated **465 h 15 min** came from outside Steam. I excluded five troubleshooting sessions from that example. The public generator reads your own records without any personal exclusions.

## Quick start

You need Linux, Python 3.11 or newer with `venv`, and playtime from a supported launcher or a VALORANT CSV. The interface is in English.

```bash
git clone https://github.com/Mucca03/wrapped-games.git
cd wrapped-games
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python wrapped-games --open
```

The command writes **`Wrapped - Games.html`** to your desktop. Keep `wrapped-games` and `wrapped.html` together in the checkout. The generated report is a single file you can move anywhere. Run the command again to refresh it.

| Option | What it does |
| --- | --- |
| `--open` | Opens the finished report in your default browser. |
| `--dest DIR` | Chooses an output directory. Defaults to the XDG desktop, then `~/Desktop`. |
| `--import-replay HTML` | Imports a matching Steam Replay page saved on your computer. Optional. |
| `--valorant CSV` | Adds the matches in a local CSV on this run. |
| `--valorant-cover IMAGE` | Uses a local cover for VALORANT. |
| `--hub` | Adds a link back to `index.html`. Use with `--dest ~/Wrapped` for [Wrapped Hub](https://github.com/Mucca03/wrapped-hub). |

## Take a tour

![Tour of the cover carousel, libraries, calendar, achievements, platforms and PNG export](docs/tour.gif)

- Switch between a **year** and **All time**. Search the ranking or browse by cover and launcher.
- Select a **month** to see which games filled it. Open a colored **day** for sessions, installs and achievement unlocks in local time.
- Explore start times, weekdays, streaks and the longest recorded session in **Habits**.
- In **Story mode**, use the arrow keys or swipe between chapters. **Share card** exports a 1080 × 1920 PNG for the whole report or one library.
- **Stories** groups related titles by common prefixes and highlights matches and operating systems when data is available. Series matches are estimates.

![Linux, VALORANT and Mafia series cards](docs/game-cards.jpg)

## Screenshots

| Lutris library | Heroic game details |
| --- | --- |
| ![Eight Lutris games, including Watch Dogs and Pragmata](docs/lutris.jpg) | ![Mafia III playtime and dates from Heroic and GOG](docs/game.jpg) |
| **Monthly playtime by launcher** | **One day in the calendar** |
| ![August selected in the monthly breakdown](docs/monthly.jpg) | ![Celeste and Mafia on August 4](docs/day.jpg) |
| **Playing habits** | **Achievement diary** |
| ![Session start times and favorite weekdays](docs/habits.jpg) | ![Completed Steam sets and dated unlocks](docs/achievements.jpg) |
| **Platform breakdown** | **Card preview** |
| ![Time split between Steam, Heroic and Lutris](docs/platforms.jpg) | ![Choosing a card before downloading the PNG](docs/share.jpg) |

<details>
<summary>Mobile view and exported cards</summary>

<p>
  <img src="docs/mobile.jpg" width="27%" alt="Overview on a phone">
  <img src="docs/card-overview.jpg" width="33%" alt="Year in games card">
  <img src="docs/card-lutris.jpg" width="33%" alt="Lutris highlights card">
</p>
</details>

## What counts as playtime?

| Source | Default location | What goes into the report |
| --- | --- | --- |
| Steam | `~/.local/share/Steam` | Lifetime counters, completed sessions from process logs, achievement timestamps and cached artwork. |
| Heroic | `~/.config/heroic` | Epic and GOG library metadata, counters, play dates and available GOG achievements. |
| Lutris | `~/.local/share/lutris/pga.db` | Non-Steam games, hours played, installation and last played dates. SQLite is opened read-only. |
| Heronite | `~/.local/share/heronite` | Additional session records, Epic/GOG playtime and achievements. Mirrored Lutris entries stay under Lutris. |

The generator respects `XDG_DATA_HOME` and `XDG_CONFIG_HOME`. These defaults target native Linux installations. Flatpak paths and custom launcher directories are not discovered automatically. Missing artwork gets a placeholder.

**Annual and monthly figures are estimates.** A lifetime counter alone cannot tell you when you played. Heroic and Lutris time is assigned to a period when the available start and end dates fit inside it. A first achievement can help date a missing Heroic start. Reinstalls, idle time and rotated logs can affect results. Unallocated hours explain why monthly bars may add up to less than the yearly total.

For matching Heroic and Heronite IDs, the larger lifetime counter wins. Matching titles across libraries are grouped in the ranking. **Sources** explains the estimates and lets you temporarily assign eligible undated games to a year.

### Optional: fill in missing Steam history

Save your Steam Replay page as an **HTML file** containing its embedded data. Use a page for the same account as your local Steam profile:

```bash
.venv/bin/python wrapped-games --import-replay ~/Downloads/replay.html --open
```

The importer was tested with **Steam Replay 2026**. It checks the account and monthly totals, then caches the account ID and recap statistics under `~/.local/share/wrapped-games/replay-2026.json`. Subsequent runs use that cache. Remove the file to go back to local Steam data only.

For titles covered by the 2026 Replay, local sessions through December 14 UTC still inform the calendar without adding their time twice. Later sessions and other titles can add time. With multiple Steam profiles, the most recently modified profile is selected and shared process logs are skipped. Steam can change the page format; the report also works without a Replay.

**Platforms** shows estimated Linux and Windows time for games with system shares in Replay. Import your saved page again if you built your cache with an older version. Unattributed time stays out of the breakdown.

### Optional: VALORANT matches

![Match totals, peak rank, favorite agent, kills and winning streak](docs/valorant.jpg)

Prepare a UTF-8 CSV with one row per match. This is a local import. It requires no Riot login and does not sync with your account.

```csv
date,seconds,agent,map,rank,result,kills,deaths,assists
2025-04-18T20:15:00,1930,Sage,Ascent,Gold 2,victory,18,12,7
2025-04-19T21:00:00,1575,Sova,Haven,,defeat,10,15,4
```

Use unique ISO start times, whole seconds (1–86400), nonnegative scores and `victory`, `defeat` or `tied`. Rank is optional; use English names for peak rank. Extra columns are ignored. Keep account names out of the displayed fields. Include the CSV each time you regenerate:

```bash
.venv/bin/python wrapped-games --valorant ~/Downloads/matches.csv --dest ~/Wrapped --hub
```

## Privacy and development

After dependency installation, generation and viewing work offline. The report embeds history, dates and artwork. It is written with `0600` permissions and the generator refuses to overwrite unrelated HTML files. **Share a PNG if you only want to publish the highlights.**

The Python generator is in [`wrapped-games`](wrapped-games). [`wrapped.html`](wrapped.html) contains the CSS and browser logic. Run the included tests with `.venv/bin/python -m unittest discover -s tests`.

Code: [MIT](LICENSE). See [third-party credits](THIRD-PARTY.md) and the companion music project, [Wrapped Fusión](https://github.com/Mucca03/wrapped-fusion).
