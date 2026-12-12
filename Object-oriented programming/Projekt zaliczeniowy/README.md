# Football League Manager (Liga piłkarska)

A C# project created for an object-oriented programming course. It models a football league and comes with a WPF desktop app for managing it.

The library handles teams, players, coaches, referees and stadiums. It generates the season schedule, records match results with full validation, and keeps the league table and player rankings up to date. The whole league can be saved to and loaded from an XML file.

![League table in the desktop app](docs/screenshots/tabela.png)

## Features

- **Schedule generation**: a double round-robin (every team plays every other team home and away), one round per week, with main and assistant referees assigned automatically according to their availability
- **Match results**: starting line-ups, goals (open play or penalty), assists, yellow and red cards and substitutions. Every event is validated, e.g. a player must be on the pitch at the given minute, line-ups need 11 players with exactly one goalkeeper, and goals must match the score
- **League table**: points, then goal difference, then goals scored
- **Player rankings**: goals, assists, yellow cards, red cards and clean sheets (ties share a position)
- **Rescheduling**: moving a match to another date, with conflict checks for teams, stadiums and referees
- **New season**: relegation and promotion, with all statistics reset
- **Saving and loading**: the whole league as an XML file

## Screenshots

### Adding a match result

Pick the starting line-ups, then add goals, cards and substitutions. Everything is validated before the result is saved.

![Adding a match result](docs/screenshots/dodaj-wynik.png)

### Player rankings

![Top scorers ranking](docs/screenshots/klasyfikacja.png)

### Schedule

![Season schedule](docs/screenshots/terminarz.png)

## Project structure

| Project | Description |
|---------|-------------|
| `src/LigaPilkarska` | Class library with the domain model and league logic (no external dependencies) |
| `src/LigaPilkarska.Wpf` | WPF desktop app (Windows only) |
| `src/LigaPilkarska.Demo` | Console demo that builds a sample league, plays a few matches and saves it to XML |
| `tests/LigaPilkarska.Tests` | xUnit tests for the library |
| `dane/przykladowa-liga.xml` | Sample league data for the desktop app |

## Requirements

- [.NET 10 SDK](https://dotnet.microsoft.com/download)
- Windows to run the WPF app. The library, demo and tests also run on macOS and Linux.
- Optional: Visual Studio 2026 (open `LigaPilkarska.sln`)

## Getting started

Run the desktop app (Windows):

```bash
dotnet run --project src/LigaPilkarska.Wpf
```

Then click **Wczytaj** (Load) and open `dane/przykladowa-liga.xml`. From there you can browse the table, rankings, schedule and results, add new results (**Dodaj wynik**), reschedule matches (**Przełóż mecz**) and save the league (**Zapisz**).

Run the console demo (any OS). It also regenerates the sample data file:

```bash
dotnet run --project src/LigaPilkarska.Demo -- dane/przykladowa-liga.xml
```

Run the tests:

```bash
dotnet test
```

## Notes

- The desktop app uses the built-in Fluent theme of WPF in dark mode (available since .NET 9).
- The user interface and the code identifiers are in Polish.
- The sample data uses the names of real footballers and clubs for fun. All dates, results and statistics are made up.

## Author

Wiktor Wójcik
