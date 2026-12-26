# Gym Progression Tracker

The source of truth for the user's training: the program, every logged set, current PRs, and progression decisions. An AI coach reads and updates it daily, and the portfolio website draws progress charts from it.

| File | What it holds |
|---|---|
| [`instruction.md`](instruction.md) | Standing training rules: 1 set to failure + lengthened partials, load rule, PR rule, logging rules |
| [`PROGRAM.md`](PROGRAM.md) | The 6-day split (week starts Monday, Wednesday rest), daily warm-up, skipping, boxing and bag work, forearms, neck work, equipment, and the evidence behind each exercise |
| [`plans/`](plans) | **Ready-to-send workout for each weekday.** Generated; never edit by hand |
| [`program.json`](program.json) | The split in machine-readable form, used to build `plans/` |
| [`agent.md`](agent.md) | Workflow for any AI agent: read, coach, log, validate, commit |
| [`EXERCISES.md`](EXERCISES.md) | Canonical exercise names, machine settings, load basis |
| [`current-state.json`](current-state.json) | Latest session and latest performance per exercise |
| [`personal-records.csv`](personal-records.csv) | Current PR per exercise, one row each |
| [`workout-log.csv`](workout-log.csv) | Every set since 2026-10-30, one row per set, never pruned |
| [`WEEKLY-REVIEW.md`](WEEKLY-REVIEW.md), [`reviews/`](reviews) | Monday review: stalled lifts get a 2nd set, calorie target adjusts to the weight trend |
| [`progression.md`](progression.md) | Dated progression decisions and rule changes |
| [`sessions/`](sessions) | One readable note per workout |
| [`archive/`](archive) | Superseded program phases, kept for history |
