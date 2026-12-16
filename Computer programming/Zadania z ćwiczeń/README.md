![C](../../.github/badges/c.svg) ![Visual Studio](../../.github/badges/visual-studio.svg) ![Programming Fundamentals](../../.github/badges/programming-fundamentals.svg) ![Arrays and Matrices](../../.github/badges/arrays-and-matrices.svg) ![Numerical Methods](../../.github/badges/numerical-methods.svg)

# C programming exercises

Solutions to the C programming lab exercises from first year of university. All tasks are gathered in a single console application with a menu: pick a lab, then pick a task to run it.

## Contents

| Lab | Topic | Tasks |
|-----|-------|-------|
| 1 | Basics and conditions | Hello World, date of birth, name and surname, three numbers, height, name check; homework: comparing two dates, quadratic equation |
| 2 | Arithmetic | Rectangle, simple calculator |
| 3 | Loops | Tasks 1–3; drawing random numbers (sum, average, minimum, maximum) |
| 4 | Math functions | Tasks 1–3, token game |
| 5 | Functions and macros | Sum of digits, tasks 2–4, approximating π |
| 6 | Arrays | Tasks 1–5 |
| 7 | Dynamic matrices | Trace, counting occurrences, swapping rows or columns, maximum in each row, transposition, matrix–vector multiplication; homework: zeroing the diagonals |
| 8 | Strings | Finding a character, numbers containing a digit, uppercase letters, words in a sentence |
| 10 | Numerical methods | Numerical integration, points |

## Project structure

```
Zadania z cwiczen.sln          Visual Studio solution
Zadania z cwiczen/
├── main.c                     menu for choosing a lab and a task
├── cwiczenia1.c / .h          lab 1
├── cwiczenia2.c / .h          lab 2
├── ...
└── cwiczenia10.c / .h         lab 10
```

Each lab has its own `.c` file with the solutions and a `.h` file with the function declarations used by the menu.

## Data Sources

No external datasets are required.

The exercises operate on user-provided inputs,
predefined examples or programmatically generated values
to demonstrate fundamental programming concepts.

## Building and running

The project uses Microsoft-specific functions (`scanf_s`, `gets_s`, `_getch`, `system("cls")`), so it builds on **Windows with Visual Studio** only.

1. Install Visual Studio with the **Desktop development with C++** workload.
2. Open `Zadania z cwiczen.sln`.
3. Choose the `Debug` configuration and your platform (`x64` or `ARM64`).
4. Run with **Ctrl + F5**.

## Usage

1. Type the number of a lab (for example `7`) and press Enter.
2. Type the number of a task from the list.
3. When the task finishes, press any key to go back to the menu.

Type `0` to go back from the task list, or to quit from the main menu.

The program's messages are in Polish.

## Course

Computer programming (Programowanie komputerów), AGH University of Krakow, Faculty of Management, June 2023

## Author

Wiktor Wójcik
