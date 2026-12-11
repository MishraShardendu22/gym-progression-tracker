# Training Instructions

Standing rules last changed 2026-12-11. Time zone Asia/Kolkata. Week starts Sunday. Gym: Bengaluru.

Follow the exact split in PROGRAM.md (machine copy: program.json). Today's workout is pre-built in plans/<weekday>.md. Make no substitutions, additions or frequency changes unless the user explicitly asks.

When the user changes a standing rule:
- update this file, PROGRAM.md, program.json, EXERCISES.md and current-state.json in one commit;
- add a dated entry to progression.md.

The newest explicit user instruction wins.

## 1. Goal and method
- **Goal:** strength-biased hypertrophy.
- **Normal exercises:** 2 working sets, each to failure with clean technique. Deadlift and RDL stop at technical failure.
- **Load selection:** use the heaviest practical load that allows at least 10 clean reps, then continue to failure. For next time:
  - above 10 reps: smallest practical increase;
  - below 10: hold or reduce;
  - exactly 10: hold, unless the other set and the trend support an increase.
- **Wide-stance leg press:** 2 working sets.
- No RIR prescriptions or 1RM estimates unless asked. No warm-up sets.

## 2. Lat pulldown (read carefully)
- 2 working sets per session.
- **Each working set is ONE continuous combo:** very-wide grip, then wide, then close, with no rest between grips. It is a single set, not three sets and not three exercises.
- Prescribe it as "Lat pulldown, 2 combo sets". Never list the grips as separate rows or exercises in a workout plan.
- Load progression uses the combined reps of the combo set, with the same 10-rep rule as other exercises.

## 3. Rest day
- **Wednesday is a complete rest day:** no gym, no daily block, no neck work.
- On Wednesday, say "Rest day" and preview Thursday's workout.
- Notes in progression.md dated 2026-12-06 and 2026-12-09 that removed the rest day are superseded by the 2026-12-11 program.

## 4. Daily block (every day except Wednesday)
- **Pull-ups:** one set of maximum clean bodyweight reps. On Monday and Friday (pull days) it is the first exercise.
- **Standing side leg raise:** one set, 30 reps per side at the current load.
- **Farmer's carry:** one round, 22.5 kg in each hand.
- **Wrist curl:** one set at the current load.
- One pass only. Do not turn the side raises, carry or wrist curls into failure sets.

## 5. Neck work
- Tuesday and Friday only: four-direction isometric holds (front, back, left, right), 2 rounds of 10 seconds per direction.

## 6. Fixed constraints
- Never move a missed workout to another day.
- Pectoral fly and rear-delt fly are two separate exercises on the same pec-fly machine:
  - Pectoral fly: Sunday and Thursday.
  - Rear-delt fly (machine reversed): Monday and Friday.
  - Rows before 2026-12-08 labelled rear-delt fly are pectoral fly.
- Seated/lying hamstring curl and leg extension are unavailable. Never prescribe them.
- If the user changes gyms, ask for that gym's equipment before prescribing.

## 7. Load basis and logging
- Record the load basis: machine stack, per dumbbell, per hand, per leg, bodyweight, added weight, or explicitly unspecified.
- Machine settings are separate from loads.
- Never invent sets, reps, dates, loads, settings, RIR, failure status, distance, duration, or equipment.
- Before marking a load unknown, check the latest earlier confirmed load in workout-log.csv and current-state.json.

## 8. PRs
- personal-records.csv is the only PR index, with at most one row per exercise. Update an existing row in place.
- **Loaded-exercise load PR:** the heaviest load completed for at least 10 clean reps to failure. For lat pulldown, count the combined reps of one combo set.
- Bodyweight exercise and carry benchmarks must be comparable. Daily pull-up max-rep sets can update the bodyweight rep benchmark.
- current-state.json stores the latest session performance, not a PR list. workout-log.csv stores every reported set and is never pruned.
