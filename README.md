# Gym Athlete Manager (Python)

A small command-line program that manages gym athletes: it loads athletes from a CSV file, calculates training fees, searches and filters athletes, and writes a text report.

> Coursework for **COMP1811**, University of Greenwich (group project, 2026).

## Features

- Load athletes from a text/CSV file into `@dataclass` records
- Fee audit: a formatted table of each athlete's plan, fee per session and amount due, plus the total
- Find the heaviest athlete (maximum algorithm with a `while` loop)
- Search an athlete by name (linear search)
- Filter athletes by training plan and minimum number of sessions
- Count athletes per training plan using a dictionary
- Export athletes above a session threshold to a `.txt` report
- Draw a centered star "stack" in the console

## Project structure

```
gym.py              # core data types and functions
main.py             # demo that runs every feature
data/athletes.csv   # sample data (fictional athletes)
```

Data format (one athlete per line, no header):

```
name,weight,sessions,training_plan
```

`training_plan` is one of `beginner` (£25/session), `intermediate` (£30) or `elite` (£35).

## How to run

Requires Python 3.10+ and no external packages.

```bash
git clone https://github.com/<your-username>/comp1811-gym-athletes.git
cd comp1811-gym-athletes
python3 main.py
```

## What I learned

- Modelling records with `@dataclass` and lookup tables with dictionaries
- Reading and writing text files and parsing lines with string methods
- Classic algorithms with `while`/`for` loops: maximum, linear search, filtering, counting
- Formatted output with f-strings (alignment and column widths)
- Writing pre/post-conditions for functions and working on code in a team
