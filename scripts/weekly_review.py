#!/usr/bin/env python3
"""Weekly review: find stalled lifts and check body-weight gain, then adjust.

Reviews the last full Monday–Sunday week before --date (default: today, Asia/Kolkata).

Rules (also in WEEKLY-REVIEW.md):
- Lifts: score each set as load × (1 + reps / 30) (bodyweight exercises: reps).
  An exercise is STALLED when it was logged in at least 2 of the last 3 weeks and
  its best score in those 3 weeks is not above its best score before them.
  Action: give it a 2nd working set (program.json "extra_sets").
  An exercise with an extra set that hits a new best keeps it.
- Body weight: weekly average of the weigh-ins (needs 3+ in a week).
  Gain above 0.5 kg/week two weeks in a row: kcal target −200.
  Gain below 0.25 kg/week two weeks in a row: kcal target +200, but only if the
  logged average was within 10% of the target (otherwise: eat to target first).

Run:
  python3 scripts/weekly_review.py --food ../food-progression-nutrition-calculator          # report only
  python3 scripts/weekly_review.py --food ../food-progression-nutrition-calculator --apply  # also edit files
No dependencies.
"""

from __future__ import annotations

import argparse
import csv
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IST = timezone(timedelta(hours=5, minutes=30))
BODYWEIGHT_EX = {"Pull-ups", "Tibialis raise"}
# Bodyweight exercises done with a plate later: rough body weight lifted (kg), so
# sets with and without a plate can be compared.
BODY_LOAD = {"Back extension bench": 30}
NOT_LIFTS = {"Easy skipping", "Skipping", "Shadowboxing", "Bag work"}
STEP_KCAL = 200


def load_program() -> dict:
    return json.loads((ROOT / "program.json").read_text())


def canonical(name: str, program: dict) -> str:
    low = name.strip().lower()
    for prefix, target in program.get("alias_prefixes", {}).items():
        if low.startswith(prefix):
            return target
    aliases = {k.lower(): v for k, v in program.get("aliases", {}).items()}
    return aliases.get(low, name.strip())


def num(text: str) -> float | None:
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def week_start(d: date) -> date:
    return d - timedelta(days=d.weekday())


def scores(program: dict) -> dict[str, dict[date, float]]:
    """Best score per exercise per week (keyed by the week's Monday)."""
    out: dict[str, dict[date, float]] = {}
    with open(ROOT / "workout-log.csv", newline="") as f:
        for row in csv.DictReader(f):
            ex = canonical(row["exercise"], program)
            reps = num(row["reps"])
            if not reps or row.get("set_type", "working") not in ("working", ""):
                continue
            load = num(row["load_kg"])
            if ex in BODY_LOAD:
                score = (BODY_LOAD[ex] + (load or 0)) * (1 + reps / 30)
            elif ex in BODYWEIGHT_EX or row["load_basis"] == "bodyweight":
                if row["load_basis"] == "added weight":
                    continue
                score = reps
            elif load is None:
                continue
            else:
                score = load * (1 + reps / 30)
            wk = week_start(date.fromisoformat(row["date"]))
            weeks = out.setdefault(ex, {})
            weeks[wk] = max(weeks.get(wk, 0), score)
    return out


def review_lifts(program: dict, this_week: date) -> tuple[list[dict], list[str]]:
    scheduled = sorted({e for d in program["days"].values() for e in d["exercises"]} - NOT_LIFTS)
    extra = program.get("extra_sets", {})
    data = scores(program)
    recent = [this_week - timedelta(weeks=i) for i in range(3)]
    # Only judge stalls on weeks of the current program: older weeks used other
    # set counts, grips and exercise order, so their scores are not comparable.
    start = week_start(date.fromisoformat(program.get("program_start", "2000-01-01")))
    first_judged = start + timedelta(weeks=3)
    results, missed = [], []
    for ex in scheduled:
        weeks = data.get(ex, {})
        if weeks and this_week not in weeks:
            missed.append(ex)
        in_recent = [weeks[w] for w in recent if w in weeks]
        before = [s for w, s in weeks.items() if w < recent[-1]]
        if recent[-1] < start:
            status = "new program"
            action = f"too early: program started {start:%d %b}, first judged in the review of {first_judged:%d %b}"
        elif this_week not in weeks:
            status, action = "not logged", "not logged this week: no change"
        elif len(weeks) < 3 or not before:
            status, action = "new", "too early to judge (fewer than 3 logged weeks)"
        elif len(in_recent) < 2:
            status, action = "sparse", "logged in fewer than 2 of the last 3 weeks: no change"
        elif max(in_recent) > max(before):
            status = "progressing"
            action = "keep 2 sets" if extra.get(ex, 1) > 1 else "keep 1 set"
        else:
            status = "stalled"
            action = "add a 2nd set" if extra.get(ex, 1) < 2 else "already on 2 sets: check form, sleep and food"
        results.append({"exercise": ex, "status": status, "action": action,
                        "best_recent": round(max(in_recent), 1) if in_recent else None,
                        "best_before": round(max(before), 1) if before else None})
    return results, missed


def review_weight(food: Path, this_week: date) -> dict:
    weights: dict[date, list[float]] = {}
    with open(food / "body-weight.csv", newline="") as f:
        for row in csv.DictReader(f):
            w = num(row["weight_kg"])
            if w is not None:
                weights.setdefault(week_start(date.fromisoformat(row["date"])), []).append(w)
    kcal: dict[date, list[float]] = {}
    with open(food / "daily-totals.csv", newline="") as f:
        for row in csv.DictReader(f):
            k = num(row["kcal"])
            if k is not None:
                kcal.setdefault(week_start(date.fromisoformat(row["date"])), []).append(k)
    state = json.loads((food / "current-state.json").read_text())
    target = state["targets"]["kcal"]
    avg = {w: sum(v) / len(v) for w, v in weights.items() if len(v) >= 3}
    weeks = [this_week - timedelta(weeks=i) for i in range(3)]  # this, last, the one before
    gains = []
    for a, b in zip(weeks, weeks[1:]):
        gains.append(round(avg[a] - avg[b], 2) if a in avg and b in avg else None)
    kcal_avg = round(sum(kcal[this_week]) / len(kcal[this_week])) if this_week in kcal else None
    new_target, reason = target, "keep"
    if None not in gains:
        if all(g > 0.5 for g in gains):
            new_target, reason = target - STEP_KCAL, "gained more than 0.5 kg/week two weeks in a row"
        elif all(g < 0.25 for g in gains):
            if kcal_avg is not None and kcal_avg >= 0.9 * target:
                new_target, reason = target + STEP_KCAL, "gained less than 0.25 kg/week two weeks in a row"
            else:
                reason = "gain is slow, but logged calories were more than 10% under target: eat to target first"
    else:
        reason = "not enough weigh-ins (need 3+ per week for 3 weeks)"
    return {"week_avg": round(avg[this_week], 2) if this_week in avg else None,
            "gain_this_week": gains[0], "gain_last_week": gains[1],
            "kcal_avg": kcal_avg, "kcal_target": target, "new_kcal_target": new_target, "reason": reason}


def fmt(value: float | None) -> str:
    if value is None:
        return "–"
    return f"{value:+g}" if isinstance(value, float) and abs(value) < 5 else f"{value:g}"


def render(this_week: date, lifts: list[dict], missed: list[str], weight: dict | None) -> str:
    end = this_week + timedelta(days=6)
    stalled = [r for r in lifts if r["status"] == "stalled" and r["action"] == "add a 2nd set"]
    summary = []
    summary += [f"{r['exercise']}: stalled 3 weeks, now 2 sets." for r in stalled]
    if weight and weight["new_kcal_target"] != weight["kcal_target"]:
        summary.append(f"Calories: {weight['kcal_target']} → {weight['new_kcal_target']} kcal ({weight['reason']}).")
    if not summary:
        summary.append("No program changes this week: keep going.")
    if weight and weight["week_avg"] is not None:
        summary.append(f"Weight: {fmt(weight['week_avg'])} kg average, {fmt(weight['gain_this_week'])} kg vs last week "
                       "(target +0.25 to +0.5 kg/week).")
    lines = [f"# Weekly review: {this_week:%d %b} – {end:%d %b %Y}", "", "## Summary", ""]
    lines += [f"- {s}" for s in summary]
    if weight:
        lines += ["", "## Body weight and food", "",
                  f"- Weekly average weight: {fmt(weight['week_avg'])} kg",
                  f"- Change vs last week: {fmt(weight['gain_this_week'])} kg (the week before: {fmt(weight['gain_last_week'])} kg). Target +0.25 to +0.5 kg/week.",
                  f"- Average logged calories: {fmt(weight['kcal_avg'])} kcal (target {weight['kcal_target']}).",
                  f"- Decision: {weight['reason']}."]
    lines += ["", "## Lifts", "", "| Exercise | Status | Best last 3 weeks | Best before | Action |", "|---|---|---:|---:|---|"]
    lines += [f"| {r['exercise']} | {r['status']} | {r['best_recent'] or '–'} | {r['best_before'] or '–'} | {r['action']} |" for r in lifts]
    if missed:
        lines += ["", "**Not logged this week:** " + ", ".join(missed) + "."]
    lines += ["", "<sub>Score = load × (1 + reps/30); bodyweight exercises use reps. Built by scripts/weekly_review.py.</sub>", ""]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--food", type=Path, help="path to the nutrition repo checkout")
    ap.add_argument("--date", help="review the week before this date (YYYY-MM-DD)")
    ap.add_argument("--apply", action="store_true", help="write the review and apply the changes")
    args = ap.parse_args()
    today = date.fromisoformat(args.date) if args.date else datetime.now(IST).date()
    this_week = week_start(today) - timedelta(weeks=1)
    program = load_program()
    lifts, missed = review_lifts(program, this_week)
    weight = review_weight(args.food, this_week) if args.food else None
    text = render(this_week, lifts, missed, weight)
    print(text)
    if not args.apply:
        return
    path = ROOT / "reviews" / f"{today.isoformat()}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(text)
    extra = program.setdefault("extra_sets", {})
    for r in lifts:
        if r["status"] == "stalled" and r["action"] == "add a 2nd set":
            extra[r["exercise"]] = 2
    program["latest_review"] = f"reviews/{today.isoformat()}.md"
    (ROOT / "program.json").write_text(json.dumps(program, indent=2, ensure_ascii=False) + "\n")
    if weight and weight["new_kcal_target"] != weight["kcal_target"]:
        state_path = args.food / "current-state.json"
        state = json.loads(state_path.read_text())
        state["targets"]["kcal"] = weight["new_kcal_target"]
        state_path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")
    print(f"applied: wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
