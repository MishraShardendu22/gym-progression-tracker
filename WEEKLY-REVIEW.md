# Weekly Review

Runs every Monday at 12:00 Asia/Kolkata as a scheduled Claude task on the owner's laptop (task `gym-weekly-review`; the laptop is reliably awake from about 11:00). It reviews the Monday–Sunday week that just ended. If the laptop was off, the run happens the next time the Claude app opens.

## Steps
1. Clone this repo and `MishraShardendu22/food-progression-nutrition-calculator` side by side.
2. Run `python3 -I scripts/weekly_review.py --food ../food-progression-nutrition-calculator --apply`. It:
   - writes `reviews/<today>.md`;
   - sets `extra_sets` and `latest_review` in `program.json`;
   - may change `targets.kcal` in the nutrition repo's `current-state.json`.
3. Run `python3 -I scripts/build_plans.py`. The plan for the next training day after the review (normally Tuesday) now starts with the review summary, so ChatGPT's 8 AM workout message tells the user without extra work. Reviews older than 7 days are not shown.
4. If the calorie target changed, also update the kcal number in the nutrition repo's `README.md` and `agent.md` (they must match `current-state.json`).
5. In this repo, add a dated `## Weekly review: YYYY-MM-DD` entry to `progression.md` that copies the summary.
6. Validate JSON, commit each repo with message `Weekly review YYYY-MM-DD`, push to `main`, and fetch back to confirm.

The script decides; the agent never adds its own changes. If a script rule looks wrong, write that in the review file instead of acting on it.

## Rules (in scripts/weekly_review.py)
- **Score per set:** load × (1 + reps / 30). Bodyweight exercises use reps.
- **Stalled lift:** logged in at least 2 of the last 3 weeks, and its best score in those 3 weeks is not above its best before them. The lift gets a 2nd working set. If it is already on 2 sets, the review only flags it.
- **New lift:** fewer than 3 logged weeks. No change.
- **New program:** stalls are judged only on weeks since `program_start` in program.json (2026-12-21), because older weeks used other set counts, grips and order. First stall decisions in the review of 11 Jan 2027.
- **Not logged in the reviewed week:** no change for that lift.
- **Weight:** weekly average needs 3+ weigh-ins.
  - Gain above 0.5 kg/week two weeks in a row: kcal target −200.
  - Gain below 0.25 kg/week two weeks in a row: +200, but only if logged calories averaged within 10% of the target. Otherwise the review says to eat to target first.
