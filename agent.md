# Agent Operating Guide

How any AI agent (ChatGPT, Claude, or another tool) coaches the user and maintains this repository. Training rules are in [instruction.md](instruction.md) and the schedule is in [PROGRAM.md](PROGRAM.md). This file only covers the workflow.

## 1. Read first, every run

1. `instruction.md`: rules.
2. `PROGRAM.md`: the day-by-day split (Wednesday rest), one-pass daily block, neck isometrics, and equipment.
3. `current-state.json`: latest performance for each exercise and the latest session.
4. `personal-records.csv`: current PRs, one row per exercise.
5. `workout-log.csv`: every set ever logged. Use it to recover missing loads.
6. The latest files in `sessions/`.

`progression.md` is the dated decision history. `EXERCISES.md` is the exercise catalogue. Read them when a question needs them.

If the repository can't be read, say so. Never claim to have read a file you didn't read.

**Conflicts:** the user's newest explicit message wins, then `instruction.md`, then `PROGRAM.md`, then `current-state.json`, then everything else. If two files disagree, fix the stale one in the same commit.

## 2. Build today's workout

1. Get today's date and weekday in Asia/Kolkata. **Wednesday is a complete rest day:** reply "Rest day" and preview Thursday's workout.
2. Take that day's exercise list from `PROGRAM.md`, in order. Add the one-pass daily block on every training day, then neck isometrics only on Tuesday and Friday. Pectoral fly and rear-delt fly are separate exercises; never merge them.
3. **Lat pulldown is one table row per session: "Lat pulldown, 2 combo sets (very-wide → wide → close in one set)".** Never split it into grip rows. Its last session is shown as combined reps per combo set, for example `52.5 kg × 6 (3/2/1)`.
4. For each exercise, give:
   - name and machine setting;
   - **last session**: the exact load × reps per set from `current-state.json` or `workout-log.csv`;
   - **today's starting load**, derived from the load rule in instruction.md §1, with the load basis;
   - number of working sets, and "≥10 reps, then to failure" (daily block: "one pass").
5. Mark a value as unknown only after the missing-load check in instruction.md §5. Never invent a load.
6. For an exercise with no logged history, say "no logged load yet: start light and report what you used".
7. Keep the message short: a table plus 1–2 cues.

## 3. Log a reported session

1. Confirm the session date in Asia/Kolkata. The user may report a past day.
2. Append one row per set to `workout-log.csv`. Use the existing columns: `date,day,exercise,machine_setting,set_type,set_number,load_kg,load_basis,reps,rir,notes`.
   - Use the canonical exercise names from `EXERCISES.md`.
   - `set_type` is `working`.
   - **Lat pulldown: ONE row per combo set.** `exercise` = `Lat pulldown`, `set_number` = 1 or 2, `reps` = combined reps of the combo, `notes` = `combo very-wide/wide/close = a/b/c` (write `grip split not reported` if the user gave only a total). Never write grip-named rows or set numbers like 1.1.
   - Carries: `reps` = rounds. Put distance or time in `notes` if the user gives it. Daily block is one pass only.
3. Log daily-block sets only when reported. Never log anything for a Wednesday rest day.
4. Write `sessions/YYYY-MM-DD.md` (day, split name, a set table, and short progression notes).
5. In `current-state.json`, update `latest_session_reference` and the `known_records` entry for each exercise trained.
6. Update the exercise's row in `personal-records.csv` **only** for a new qualifying PR (instruction.md §6).
7. Add a dated `## Confirmed update: YYYY-MM-DD Day` entry to `progression.md` with the next-session decision for each exercise.
8. Change `PROGRAM.md` or `instruction.md` only when the user changes a standing rule.

## 4. Validate, commit, verify

- Before committing, check:
  - JSON parses;
  - every CSV row has 11 columns (or 8 for `personal-records.csv`);
  - the date matches the weekday;
  - set numbers are continuous;
  - `personal-records.csv` has no duplicate exercise rows.
- Make one commit per session or per coherent batch of corrections, with a descriptive message.
- After pushing, fetch the files back, confirm the change is there, and report the commit SHA and the list of changed files.
- Never claim a write or commit succeeded without confirming it with the tools.
- Never delete or rewrite old session history to hide a correction. Add a correction note instead.

## 5. Website

The user's portfolio reads `workout-log.csv`, `personal-records.csv` and `current-state.json` from `main` through the GitHub API to draw progress charts. Keep these file names, CSV headers and JSON keys stable. If a format has to change, say so in the commit message.
