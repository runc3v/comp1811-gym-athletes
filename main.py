"""Demo run of the gym athlete management functions."""

from gym import (
    io_ld_athletes,
    heaviest_athlete,
    io_audit,
    find_athlete,
    fltr_athletes,
    athletes_by_trn_pln,
    io_dump_into_txt,
    io_draw_stack,
)

DATA_FILE = "data/athletes.csv"
REPORT_FILE = "report.txt"


def main():
    athletes = io_ld_athletes(DATA_FILE)
    print(f"Loaded {len(athletes)} athletes\n")

    print("== Fee audit ==")
    io_audit(athletes)

    print("\n== Heaviest athlete ==")
    print(heaviest_athlete(athletes))

    print("\n== Search: 'Dana Fox' ==")
    print(find_athlete(athletes, "Dana Fox"))

    print("\n== Elite athletes with at least 15 sessions ==")
    for a in fltr_athletes(athletes, "elite", 15):
        print(a)

    print("\n== Athletes per training plan ==")
    print(athletes_by_trn_pln(athletes))

    written, total = io_dump_into_txt(REPORT_FILE, athletes, 10)
    print(f"\n== Report: {written} of {total} athletes with >10 sessions saved to {REPORT_FILE} ==")

    print("\n== Star stack (N=7) ==")
    io_draw_stack(7)


if __name__ == "__main__":
    main()
