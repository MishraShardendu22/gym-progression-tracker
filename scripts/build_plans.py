#!/usr/bin/env python3
"""Build plans/<weekday>.md from program.json and workout-log.csv.

Every plan file is a finished message: the daily coach only copies it.
Run: python3 scripts/build_plans.py   (no dependencies)
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ALIASES = {
    "chest press": "Flat chest press",
    "incline press": "Incline chest press",
    "seated row": "Seated cable row",
    "romanian deadlift": "Dumbbell Romanian deadlift",
    "abdominal machine": "Abdominal crunch",
    "lateral raise": "Cable lateral raise",
    "deadlift": "Conventional deadlift",
    "leg side raise": "Standing side leg raise",
    "leg side exercise": "Standing side leg raise",
}

# Smallest practical load step per load basis (kg).
STEP = {"machine stack": 3.75, "per dumbbell": 2.5, "per hand": 2.5, "per leg": 2.5}
BASIS_LABEL = {
    "machine stack": "kg",
    "per dumbbell": "kg per dumbbell",
    "per hand": "kg each hand",
    "per leg": "kg per leg",
}
BODYWEIGHT = {"Pull-ups", "Seated knee raises"}


def canonical(name: str) -> str:
    name = name.strip()
    low = name.lower()
    if low.startswith("lat pulldown"):
        return "Lat pulldown"
    return ALIASES.get(low, name)


def num(text: str) -> float | None:
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def kg(value: float) -> str:
    return f"{value:g}"


def load_log() -> dict[str, list[dict]]:
    by_ex: dict[str, list[dict]] = {}
    with open(ROOT / "workout-log.csv", newline="") as f:
        for row in csv.DictReader(f):
            ex = canonical(row["exercise"])
            # Weighted pull-ups are tracked apart from the bodyweight benchmark.
            if ex in ("Pull-ups", "Weighted pull-ups") and row["load_basis"] == "added weight":
                continue
            row["ex"] = ex
            by_ex.setdefault(ex, []).append(row)
    return by_ex


def last_session(rows: list[dict]) -> tuple[str, list[dict]]:
    date = max(r["date"] for r in rows)
    return date, [r for r in rows if r["date"] == date]


def fmt_sets(sets: list[dict], ex: str) -> str:
    parts = []
    for r in sets:
        reps = r["reps"] or "?"
        if ex == "Lat pulldown" and "=" in r["notes"]:
            split = r["notes"].split("=")[1].split(";")[0].strip()
            reps = f"{reps} ({split})"
        load = num(r["load_kg"])
        parts.append(f"{kg(load)} kg × {reps}" if load is not None else f"BW × {reps}")
    return ", ".join(parts)


def next_load(ex: str, sets: list[dict]) -> str:
    loaded = [(num(r["load_kg"]), int(num(r["reps"]) or 0), r["load_basis"]) for r in sets if num(r["load_kg"]) is not None]
    if not loaded:
        return "Max clean reps"
    top = max(l for l, _, _ in loaded)
    basis = next(b for l, _, b in loaded if l == top)
    reps_at_top = max(r for l, r, _ in loaded if l == top)
    step = STEP.get(basis, 2.5)
    unit = BASIS_LABEL.get(basis, "kg")
    if ex == "Conventional deadlift" and reps_at_top < 5:
        start = math.floor(top * 0.7 / 2.5) * 2.5
        return f"**{kg(start)} {unit}** (last time was heavy singles; this load is for 10+ reps)"
    if reps_at_top > 10:
        return f"**{kg(top + step)} {unit}** (+{kg(step)}: you got {reps_at_top} reps)"
    if reps_at_top >= 8:
        return f"**{kg(top)} {unit}** (same: aim for 10+)"
    return f"**{kg(max(top - step, 0))} {unit}** (−{kg(step)}: only {reps_at_top} reps last time)"


def exercise_row(ex: str, log: dict[str, list[dict]], settings: dict[str, str], daily: bool = False) -> str:
    rows = log.get(ex, [])
    setting = settings.get(ex, "–")
    if not rows:
        return f"| {ex} | {setting} | no log yet | start light, report what you used | {'1' if daily else '2'} |"
    date, sets = last_session(rows)
    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    last = f"{fmt_sets(sets, ex)}, {int(date[8:])} {months[int(date[5:7]) - 1]}"
    if ex in BODYWEIGHT:
        best = max(int(num(r["reps"]) or 0) for r in rows)
        target = f"**max clean reps** (best {best})"
    elif ex == "Standing side leg raise":
        load = max(num(r["load_kg"]) or 0 for r in sets)
        target = f"**{kg(load)} kg per leg × 30 per side**"
    elif ex == "Farmer's carry":
        load = max(num(r["load_kg"]) or 0 for r in sets)
        target = f"**{kg(load)} kg each hand, 1 round**"
    elif ex == "Wrist curl":
        load = max(num(r["load_kg"]) or 0 for r in sets)
        target = f"**{kg(load)} kg, 1 set**"
    else:
        target = next_load(ex, sets)
    n = "1" if daily else ("2 combo" if ex == "Lat pulldown" else "2")
    return f"| {ex} | {setting} | {last} | {target} | {n} |"


def build_day(day: str, plan: dict, program: dict, log: dict, week: list[str]) -> str:
    title = day.capitalize()
    if not plan["exercises"]:
        nxt = week[(week.index(day) + 1) % 7]
        return (
            f"# {title}: Rest day\n\n"
            "No gym, no daily block, no neck work. Walking is fine.\n"
            "Keep the food plan: 1 L milk (shake + oats), whey, 32 g peanut butter, creatine.\n\n"
            f"Tomorrow: **{program['days'][nxt]['name']}** (see plans/{nxt}.md).\n"
        )
    settings = program["machine_settings"]
    lines = [
        f"# {title}: {plan['name']}",
        "",
        "Every set: heaviest load you can do for 10+ clean reps, then keep going to failure. No warm-up sets.",
        "",
        "| Exercise | Setting | Last session | Today | Sets |",
        "|---|---|---|---|---|",
    ]
    main = [e for e in plan["exercises"] if not (e == "Pull-ups" and plan["daily_block"])]
    if "Pull-ups" in plan["exercises"]:
        lines.append(exercise_row("Pull-ups", log, settings, daily=True).replace("| Pull-ups |", "| Pull-ups (do first) |"))
    lines += [exercise_row(e, log, settings) for e in main]
    if plan["daily_block"]:
        lines += ["", "**Daily block** (one pass, not to failure except pull-ups)", "",
                  "| Exercise | Setting | Last session | Today | Sets |", "|---|---|---|---|---|"]
        for e in program["daily_block"]:
            if e == "Pull-ups" and "Pull-ups" in plan["exercises"]:
                continue
            lines.append(exercise_row(e, log, settings, daily=True))
    if plan["neck"]:
        lines += ["", "**Neck isometrics:** front, back, left, right. 2 rounds of 10-second holds each. Stop if it hurts."]
    if "Lat pulldown" in plan["exercises"]:
        lines += ["", "**Lat pulldown:** each set is ONE combo. Very-wide → wide → close, no rest between grips. Report it as `load × total (a/b/c)`."]
    lines += ["", "When done, send ChatGPT every set as `exercise: load × reps`."]
    return "\n".join(lines) + "\n"


def main() -> None:
    program = json.loads((ROOT / "program.json").read_text())
    log = load_log()
    week = list(program["days"])
    out = ROOT / "plans"
    out.mkdir(exist_ok=True)
    stamp = max(r["date"] for rows in log.values() for r in rows)
    for day, plan in program["days"].items():
        body = build_day(day, plan, program, log, week)
        (out / f"{day}.md").write_text(body + f"\n<sub>Built from workout-log.csv (last logged session {stamp}) by scripts/build_plans.py. Do not edit by hand.</sub>\n")
    print(f"wrote {len(week)} plans to {out}")


if __name__ == "__main__":
    main()
