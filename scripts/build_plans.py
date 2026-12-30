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

PROGRAM = json.loads((ROOT / "program.json").read_text())
ALIASES = {k.lower(): v for k, v in PROGRAM.get("aliases", {}).items()}
ALIAS_PREFIXES = PROGRAM.get("alias_prefixes", {})
# Exercises the weekly review moved to 2 working sets (scripts/weekly_review.py).
SETS = PROGRAM.get("extra_sets", {})

# Smallest practical load step per load basis (kg).
STEP = {"machine stack": 3.75, "per dumbbell": 2.5, "per hand": 2.5, "per leg": 2.5, "total": 2.5}
BASIS_LABEL = {
    "machine stack": "kg",
    "per dumbbell": "kg per dumbbell",
    "per hand": "kg each hand",
    "per leg": "kg per leg",
}
BODYWEIGHT = {"Pull-ups", "Tibialis raise"}
FOREARM = {"Wrist curl", "Reverse wrist curl"}


def canonical(name: str) -> str:
    name = name.strip()
    low = name.lower()
    for prefix, target in ALIAS_PREFIXES.items():
        if low.startswith(prefix):
            return target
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


# Bodyweight first, then a plate held on the chest: (reps that earn a plate, step in kg).
PLATE = {"Back extension bench": (15, 2.5)}


def plate_target(ex: str, sets: list[dict]) -> str:
    goal, step = PLATE[ex]
    top = max((num(r["load_kg"]) or 0 for r in sets), default=0)
    reps = max((int(num(r["reps"]) or 0) for r in sets if (num(r["load_kg"]) or 0) == top), default=0)
    if reps >= goal:
        return f"**{kg(top + step)} kg plate on your chest** (you got {reps} reps)"
    held = f"{kg(top)} kg plate" if top else "bodyweight"
    return f"**{held}** (aim for {goal} clean reps, then add {kg(step)} kg)"


# Heavy lifts use a low rep range instead of 10+.
HEAVY = {"Conventional deadlift": (3, 6)}


def next_load(ex: str, sets: list[dict]) -> str:
    loaded = [(num(r["load_kg"]), int(num(r["reps"]) or 0), r["load_basis"]) for r in sets if num(r["load_kg"]) is not None and r["reps"]]
    if not loaded:
        return "Max clean reps"
    # The user sometimes repeats a set that went badly. Judge the heaviest set that
    # reached a good rep count, so a bad set never sets the next load.
    good = [l for l, r, _ in loaded if r >= (HEAVY[ex][0] if ex in HEAVY else 8)]
    top = max(good or [l for l, _, _ in loaded])
    basis = next(b for l, _, b in loaded if l == top)
    reps_at_top = max(r for l, r, _ in loaded if l == top)
    step = STEP.get(basis, 2.5)
    unit = BASIS_LABEL.get(basis, "kg")
    if ex in HEAVY:
        lo, hi = HEAVY[ex]
        if reps_at_top < lo:
            start = math.floor(top * 0.85 / 2.5) * 2.5
            return f"**{kg(start)} {unit}** (last time was heavy singles; this load is for {lo}–{hi} reps, stop 1 short of failure)"
        if reps_at_top >= hi:
            return f"**{kg(top + step)} {unit}** (+{kg(step)}: you got {reps_at_top} reps)"
        return f"**{kg(top)} {unit}** (same: aim for {hi} reps, stop 1 short of failure)"
    if reps_at_top < 5:
        start = math.floor(top * 0.7 / 2.5) * 2.5
        return f"**{kg(start)} {unit}** (last time was heavy singles; this load is for 10+ reps)"
    if reps_at_top > 10:
        return f"**{kg(top + step)} {unit}** (+{kg(step)}: you got {reps_at_top} reps)"
    if reps_at_top >= 8:
        return f"**{kg(top)} {unit}** (same: aim for 10+)"
    return f"**{kg(max(top - step, 0))} {unit}** (−{kg(step)}: only {reps_at_top} rep{'s' if reps_at_top != 1 else ''} last time)"


def load_without_reps(ex: str, rows: list[dict], sets: list[dict]) -> str:
    """The last session has loads but no reps: use the last session with reps, else repeat the load."""
    top = max((num(r["load_kg"]) or 0 for r in sets), default=0)
    if ex in HEAVY and top:
        lo, hi = HEAVY[ex]
        start = math.floor(top * 0.85 / 2.5) * 2.5
        return f"**{kg(start)} kg** (from your {kg(top)} kg best; this load is for {lo}–{hi} reps, stop 1 short of failure)"
    known = [r for r in rows if r["reps"] and num(r["load_kg"])]
    if known:
        return next_load(ex, last_session(known)[1])
    if top:
        return f"**{kg(top)} kg** (reps not reported last time: aim for 10+, go lighter next time if under 8)"
    return next_load(ex, sets)


def exercise_row(ex: str, log: dict[str, list[dict]], settings: dict[str, str], daily: bool = False) -> str:
    rows = log.get(ex, [])
    setting = settings.get(ex, "–")
    if not rows and ex in BODYWEIGHT:
        return f"| {ex} | {setting} | no log yet | max clean reps | {SETS.get(ex, 1)} |"
    if not rows and ex in PLATE:
        return f"| {ex} | {setting} | no log yet | {plate_target(ex, [])} | {SETS.get(ex, 1)} |"
    if not rows:
        return f"| {ex} | {setting} | no log yet | pick a load for 10+ reps, report what you used | {SETS.get(ex, 1)} |"
    date, sets = last_session(rows)
    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    last = f"{fmt_sets(sets, ex)}, {int(date[8:])} {months[int(date[5:7]) - 1]}"
    if ex in BODYWEIGHT:
        best = max(int(num(r["reps"]) or 0) for r in rows)
        target = f"**max clean reps** (best {best})"
    elif ex in PLATE:
        target = plate_target(ex, sets)
    elif ex in FOREARM:
        load = max(num(r["load_kg"]) or 0 for r in sets)
        target = f"**{kg(load)} kg, 1 set to failure**"
    else:
        target = next_load(ex, sets) if any(r["reps"] for r in sets) else load_without_reps(ex, rows, sets)
    return f"| {ex} | {setting} | {last} | {target} | {SETS.get(ex, 1)} |"


def review_note(day: str, program: dict) -> list[str]:
    """Show the latest weekly review summary on the first training day after it ran.

    The review runs Monday around noon (scripts/weekly_review.py), after Monday's
    8 AM message, so its summary goes into the next training day's plan (Tuesday).
    Reviews older than 7 days are not shown.
    """
    path = program.get("latest_review")
    if not path or not (ROOT / path).exists():
        return []
    from datetime import date, timedelta
    ran = date.fromisoformat(Path(path).stem)
    if (date.today() - ran).days > 7:
        return []
    names = list(program["days"])  # Monday first
    first = None
    for i in range(1, 8):
        name = names[(ran.weekday() + i) % 7]
        if program["days"][name]["exercises"]:
            first = name
            break
    if day != first:
        return []
    text = (ROOT / path).read_text()
    summary = text.split("## Summary", 1)[-1].split("\n## ", 1)[0].strip()
    return [f"**Weekly review, {ran:%a %d %b}** ([{path}]({path})):", "", summary, ""]


def exercise_block(title: str, row: str, form: str | None, mistakes: list[str] | None) -> list[str]:
    """One exercise as a phone-friendly block: sets and load, form, common mistakes."""
    _, setting, last, target, sets = [c.strip() for c in row.strip("|").split("|")]
    out = [f"### {title}", f"- **Sets:** {sets}", f"- **Weight:** {target}", f"- **Last time:** {last}"]
    if setting != "–":
        out.append(f"- **Machine setting:** {setting}")
    if form:
        out.append(f"- **Form:** {form}")
    if mistakes:
        out += ["- **Common mistakes:**"] + [f"  - {m}" for m in mistakes]
    return out


def simple_block(name: str, detail: dict, log: dict[str, list[dict]]) -> list[str]:
    """A plyometric or isometric exercise: dose, last time, and the rule for the next step."""
    d = detail[name]
    last = "no log yet"
    if log.get(name):
        date, sets = last_session(log[name])
        parts = []
        for r in sets:
            load = num(r["load_kg"])
            bits = [f"+{kg(load)} kg" if load else "", f"{r['reps']} reps" if r["reps"] else "", r["notes"].strip()]
            parts.append(", ".join(b for b in bits if b) or "done")
        last = f"{'; '.join(parts)} ({date})"
    out = [f"### {name}", f"- **Do:** {d['dose']}", f"- **Last time:** {last}", f"- **Progress:** {d['progress']}",
           f"- **Form:** {d['form']}", "- **Common mistakes:**"]
    return out + [f"  - {m}" for m in d["mistakes"]]


def build_day(day: str, plan: dict, program: dict, log: dict, week: list[str]) -> str:
    title = day.capitalize()
    if not plan["exercises"]:
        nxt = week[(week.index(day) + 1) % 7]
        return (
            f"# {title}: Rest day\n\n"
            "No gym, no skipping, no boxing, no wrist curls, no neck work. Walking is fine.\n"
            "Keep the food plan: 1 L milk (shake + oats), whey, 32 g peanut butter.\n\n"
            f"Tomorrow: **{program['days'][nxt]['name']}** (see plans/{nxt}.md).\n"
        )
    settings = program["machine_settings"]
    cues = program.get("exercise_cues", {})
    mistakes = program.get("exercise_mistakes", {})
    detail = program.get("daily_block_detail", {})
    lines = [f"# {title}: {plan['name']}", ""]
    lines += review_note(day, program)
    lines += [
        f"**1. Warm-up:** easy skipping. {detail.get('Easy skipping', '')}".rstrip(),
        "",
    ]
    if plan.get("plyometric"):
        heading = program["block_detail"][plan["plyometric"]].get("heading", "Plyometric.")
        lines += [f"**{heading}** Right after the warm-up and before lifting, while you're fresh.", "",
                  *simple_block(plan["plyometric"], program["block_detail"], log), ""]
    lines += [
        "**2. Lifting.** One set per exercise (a 2nd is optional), or 2 where it says 2 sets, with 2–3 min rest. Heaviest load you can do for 10+ clean reps, "
        "lower each rep in 2–3 s, go to failure, then keep doing half reps in the stretched half until you can't move it. "
        "Squat and back extension bench stop at technical failure and the conventional deadlift 1 rep before failure, no partials.",
    ]
    for i, e in enumerate(plan["exercises"], 1):
        lines += ["", *exercise_block(f"{i}. {e}", exercise_row(e, log, settings), cues.get(e), mistakes.get(e))]
    if plan["daily_block"]:
        forearm = plan.get("forearm", "Wrist curl")
        lines += [
            "",
            f"**3. Skipping.** {detail.get('Skipping', '')}".rstrip(),
            "",
            f"**4. Shadowboxing.** {detail.get('Shadowboxing', '')}".rstrip(),
            "",
            f"**5. Bag work.** {detail.get('Bag work', '')}".rstrip(),
            "",
            "**6. Forearms.**",
            "",
            *exercise_block(forearm, exercise_row(forearm, log, settings, daily=True), cues.get(forearm), mistakes.get(forearm)),
        ]
    if plan.get("isometric"):
        lines += ["", "**Isometric.** Last, after the forearms."]
        for name in plan["isometric"]:
            lines += ["", *simple_block(name, program["block_detail"], log)]
    if plan["neck"]:
        lines += ["", "**Neck isometrics:** front, back, left, right. 2 rounds of 10-second holds each. Stop if it hurts."]
    extra = ", jump and push-up reps (with box height or level) and hold times in seconds" if plan.get("plyometric") else ""
    lines += ["", f"When done, send ChatGPT every set as `exercise: load × reps`, plus skipping and boxing rounds{extra}."]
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
