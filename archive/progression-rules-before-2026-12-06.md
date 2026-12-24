# Superseded progression rules (before 2026-12-06)

Moved out of progression.md on 2026-12-06. These were the standing rules and open ambiguities at the time; current rules are in instruction.md.

## Current user-specific progression rules

The canonical rules are in [instruction.md](instruction.md). In brief:

- Strength-biased hypertrophy. Prioritize main/heaviest compound movements while fresh, after the user's established warm-up.
- Every working set normally goes to failure. Select the heaviest practical load that permits at least 10 clean reps, then continue past 10 until failure. Ten is not a cap.
- Above 10 reps at failure: assess the smallest practical load increase next session. Below 10: hold or reduce. Do not prescribe RIR by default.
- RDL and other technically sensitive movements stop at technical failure before form deteriorates. No forced reps.
- Normally 2 working sets per exercise. If the user opts for 3, use 3 across every exercise in that workout.
- Warm-up is seated knee raises (75 reps on training days except Wednesday), Farmer's carries (20 kg each hand, 3 rounds on normal training days), and side-lying leg raises (20 kg per leg × 30 per leg daily). Do not add generic warm-up routines.
- Pull-ups are daily max-rep bodyweight work; latest report: 4 reps.
- Carry each new confirmed load and rep target forward. Maintain one current PR/best benchmark row per exercise in `personal-records.csv`, updating that row in place. Do not infer estimated 1RM. `workout-log.csv` retains every historical set.

## Confirmed current-gym equipment

The current-gym inventory is confirmed in [PROGRAM.md](PROGRAM.md) and [instruction.md](instruction.md): combined chest/incline/shoulder press (settings 3/4/5); combined leg press/calf raise (setting 5); combined lat pulldown/seated row; abdominal machine (setting 7); back extension (setting 1); combined biceps/triceps (setting 5); Pectoral fly (setting 5); cable machine used for lateral raises and pulls; dumbbells for RDL; pull-up station. Seated/lying hamstring curl is unavailable. Do not classify the confirmed machines as previous-gym-only.

## Automatic carry-forward

- Farmer's carries: 20 kg in each hand, 3 rounds on normal training days, walking to and fro.
- Seated knee raises: 75 bodyweight reps on training days except Wednesday.
- Side-lying leg raises: 20 kg per leg × 30 reps per leg, daily.
- Pull-ups: daily max clean bodyweight reps, latest 4.
- RDL: 15 kg per dumbbell, 30 kg total.
- Cable lateral raise: 5 kg per hand.
- Use the latest dated set records for every other exercise.

## Historical ambiguities to resolve
1. Earlier dumbbell RDL entries do not always distinguish per-dumbbell from combined load. Latest 2026-11-24 entry remains unspecified.
2. Lateral raise equipment/load convention remains unspecified.
3. Side-lying leg-raise reps on 2026-11-24 may be per leg or total; not confirmed.
4. Farmer's carry distance/time per round was not supplied on 2026-11-24.
5. Historical machine availability from previous gyms is not confirmed for the current gym.

## Older reconstructed ambiguities from previous gyms
1. Chest press: user clarified the same weight/reps as incline press, currently represented as 10 kg × 10, but older entries differ.
2. Incline press: both 10 kg × 10 and 10 kg × 12 appear in historical notes; set type is unclear.
3. Dumbbell RDL: 7.5 kg × 10 recorded, but it is unknown whether this is per dumbbell or total.
4. Several machine records lack clear warm-up/working-set labels.
5. Lat pulldown and seated row machine adjustment settings are unknown.

## Update policy
- New confirmed workout data takes precedence over inferred/reconstructed reference values.
- Do not delete old session records to hide corrections. Amend current-state files and append a clear note in the relevant session or progression log.
- Use a separate commit for a workout session or a coherent batch of corrections, with a descriptive commit message.
- If GitHub is unavailable, tell the user and avoid claiming that a commit was made.

## Daily coaching protocol

Read `instruction.md`, `agent.md`, `PROGRAM.md`, `EXERCISES.md`, `current-state.json`, `workout-log.csv`, and relevant session notes before coaching. Follow the tool-agnostic workflow in `agent.md`. Determine local date/day in Asia/Kolkata. Apply only dated active-phase exceptions. Never shift the weekly split after a missed day.

Use the complete confirmed current-gym equipment inventory in `instruction.md` and `PROGRAM.md`. The only explicitly unavailable listed machine is seated/lying hamstring curl. Warm-up is exactly seated knee raises, Farmer's carries, and side-lying leg raises. Pull-ups are also performed daily as separate max-rep bodyweight work.

Follow the user's strength-biased hypertrophy style, failure-based minimum-10-rep method, and 2-or-3-sets-for-all rule. Recommend exact starting loads from latest results. Track load PR and rep PR separately and carry every new confirmed load/rep target forward. Log each set individually and preserve ambiguity. After reported sessions, update the CSV, current state, exercise references, progression notes, and dated session file. Verify GitHub writes before reporting a commit.
