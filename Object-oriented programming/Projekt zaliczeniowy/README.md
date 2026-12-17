![C#](../../.github/badges/csharp.svg) ![.NET](../../.github/badges/dotnet.svg) ![WPF](../../.github/badges/wpf.svg) ![Desktop Applications](../../.github/badges/desktop-applications.svg) ![Object-Oriented Programming](../../.github/badges/object-oriented-programming.svg) ![Unit Testing](../../.github/badges/unit-testing.svg) ![64 Tests Passed](../../.github/badges/64-tests-passed.svg) ![XML](../../.github/badges/xml.svg) [![CI](https://github.com/wwapp7/Undergraduate-projects/actions/workflows/football-league-manager.yml/badge.svg)](https://github.com/wwapp7/Undergraduate-projects/actions/workflows/football-league-manager.yml)

# Football League Manager (Liga piłkarska)

A C# project created for an object-oriented programming course. It models a football league and comes with a WPF desktop app for managing it.

The library handles teams, players, coaches, referees and stadiums. It generates the season schedule, records match results with full validation, and keeps the league table and player rankings up to date. The whole league can be saved to and loaded from an XML file.

<img width="929" height="553" alt="image" src="https://github.com/user-attachments/assets/45355265-df5c-443e-9363-b24d853fdea0" />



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

<img width="1130" height="685" alt="image" src="https://github.com/user-attachments/assets/ca082ab5-64b1-4556-b271-14287e9287e0" />


### Player rankings

<img width="1078" height="639" alt="image" src="https://github.com/user-attachments/assets/6fed6db3-524b-4876-bd1f-5d88b195fb75" />


### Schedule

<img width="1082" height="643" alt="image" src="https://github.com/user-attachments/assets/329d2d62-2c7e-4f08-996a-d78f4fca97b7" />


## Architecture

The application separates the domain model and business logic
from the user interface. The core library is shared by the WPF
desktop application, the console demonstration and the unit tests.

```mermaid
flowchart TD
    WPF["LigaPilkarska.Wpf<br/>Desktop Application"]
    DEMO["LigaPilkarska.Demo<br/>Console Application"]
    TEST["LigaPilkarska.Tests<br/>xUnit Unit Tests"]
    CORE["LigaPilkarska<br/>Domain Model and Business Logic"]
    XML[("XML Data<br/>Persistence")]

    WPF --> CORE
    DEMO --> CORE
    TEST --> CORE
    CORE <--> XML

    classDef ui fill:#172554,stroke:#60a5fa,color:#93c5fd
    classDef core fill:#052e16,stroke:#4ade80,color:#86efac
    classDef test fill:#2e1065,stroke:#a78bfa,color:#c4b5fd
    classDef data fill:#451a03,stroke:#f59e0b,color:#fcd34d

    class WPF,DEMO ui
    class CORE core
    class TEST test
    class XML data
```


## Project structure

| Project | Description |
|---------|-------------|
| `src/LigaPilkarska` | Class library with the domain model and league logic (no external dependencies) |
| `src/LigaPilkarska.Wpf` | WPF desktop app (Windows only) |
| `src/LigaPilkarska.Demo` | Console demo that builds a sample league, plays a few matches and saves it to XML |
| `tests/LigaPilkarska.Tests` | xUnit tests for the library |
| `dane/przykladowa-liga.xml` | Sample league data for the desktop app |

## Demonstration Data

The project includes a sample XML file
(`dane/przykladowa-liga.xml`) for demonstration and testing purposes.

The sample dataset is fictional. Although it uses the names
of real football clubs and players, all match results,
dates, schedules and performance statistics are generated
solely to demonstrate the application's functionality.

No official match database or external football statistics
dataset is used.

This project is not affiliated with or endorsed by any
football club, player, league or governing organisation.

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

## Unit Testing

The project includes 64 automated unit test cases implemented
using xUnit to verify the correctness of the domain model
and business logic.

| Metric | Result |
| :--- | ---: |
| Total tests | 64 |
| Passed | 64 |
| Failed | 0 |
| Skipped | 0 |
| Pass rate | 100% |

The test suite can be executed independently of the WPF
application on Windows, macOS and Linux.

To run all unit tests:

```bash
dotnet test tests/LigaPilkarska.Tests
```

## Continuous Integration

The project uses GitHub Actions to automate the build
and testing process.

The CI workflow runs on a Windows environment with .NET 10
and performs the following steps:

- NuGet dependency restoration.
- Compilation of the complete solution, including the WPF application.
- Execution of the xUnit test suite.

The workflow is automatically triggered by changes affecting
the project and can also be executed manually.

[View CI workflow and test results](https://github.com/wwapp7/Undergraduate-projects/actions/workflows/football-league-manager.yml)

## Notes

- The desktop app uses the built-in Fluent theme of WPF in dark mode (available since .NET 9).
- The user interface and the code identifiers are in Polish.

## Course

Object-oriented programming (Programowanie obiektowe), AGH University of Krakow, Faculty of Management, January 2024

## Author

Wiktor Wójcik
