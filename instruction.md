# Training Instructions

Standing rules last changed 2026-12-29. Time zone Asia/Kolkata. **Week starts Monday.** Gym: see the equipment list in PROGRAM.md.

Follow the exact split in PROGRAM.md (machine copy: program.json). Today's workout is pre-built in plans/<weekday>.md. Make no substitutions, additions or frequency changes unless the user explicitly asks.

When the user changes a standing rule:
- update this file, PROGRAM.md, program.json, EXERCISES.md and current-state.json in one commit;
- add a dated entry to progression.md.

The newest explicit user instruction wins.

## 1. Goal and method
- **Goal:** maximum muscle growth and strength, both (user, 2026-12-29). On 2026-12-29 the user kept the lifting method as it is: don't propose more sets or lower reps for the lifts.
- **Every exercise:** 1 working set to failure with clean technique, then lengthened partials (half reps in the stretched half) until the weight won't move. Lat pulldown and pull-ups: 2 working sets, 2–3 min rest. For the rest, 1 set is planned; the user sometimes adds one more when the first felt bad. Log it, judge by the best set, and keep the plan at 1 set.
- **Exceptions:** Smith machine squat and back extension bench stop at technical failure, with no partials. Conventional deadlift: 3–6 reps, stop 1 rep before failure.
- **Tempo:** lower each rep in 2–3 s, with a short pause in the stretch.
- **Load selection:** use the heaviest practical load that allows at least 10 clean reps. For next time, judging by the best set of the session:
  - above 10 reps: smallest practical increase;
  - below 10: hold or reduce;
  - exactly 10: hold.
- **Warm-up:** easy skipping only, 3 min. No warm-up sets.
- No RIR prescriptions or 1RM estimates unless asked.

## 2. Lat pulldown
One grip (slightly wider than the shoulders), 2 sets, one row per set in the log. The old very-wide → wide → close combo ended on 2026-12-21. Older rows stay as they are.

## 3. Rest day
- **Wednesday is a complete rest day:** no gym, no skipping, no boxing, no wrist curls, no neck work.
- On Wednesday, say "Rest day" and preview Thursday's workout.

## 4. Every training day (all days except Wednesday)
1. Warm-up: easy skipping, 3 min. Log it only if the user reports it: exercise "Easy skipping", set type warm-up, never mixed with the "Skipping" rounds after lifting.
2. Lifting from PROGRAM.md.
3. Skipping: week of 21 Dec 6 × 1 min; from 28 Dec 6 × 2 min; from 4 Jan 7–8 × 3 min; 1 min rest between rounds; half on legs days (Thu, Sun).
4. Shadowboxing: 2 rounds × 2–3 min (3–4 rounds if there is no bag that day).
5. Bag work: 2 rounds × 2–3 min; easy on kicks on legs days (Thu, Sun).
6. Forearms, 1 set to failure: wrist curl on Mon/Thu/Sat, reverse wrist curl on Tue/Fri/Sun.

## 5. Plyometric, isometric and neck work
- **Plyometric, right after the warm-up:** 3 × 5, never to failure. Mon/Fri normal push-up for now (explosive later); Thu box jump; Sun jump squat.
- **Isometric, last:** Mon/Fri plank 2 × 45 s and side plank 2 × 30 s each side; Thu/Sun wall sit 2 × 45 s.
- **Progression:** follow the table in PROGRAM.md (higher box, added weight, harder version). Never add more reps, sets or minutes beyond it. No PRs, not judged by the weekly review.
- If calves, shins or Achilles stay sore for more than 2 days, drop the box jumps and jump squats first.
- **Neck:** Thursday and Sunday only: four-direction isometric holds (front, back, left, right), 2 rounds of 10 seconds per direction.

## 6. Fixed constraints
- Never move a missed workout to another day.
- Pectoral fly and rear-delt fly are two separate exercises on the same pec-fly machine.
- Leg extension and seated leg curl are available (combo machine, confirmed 2026-12-20).
- Never suggest creatine or other supplements beyond whey (the user's parents don't allow them).
- If the user changes gyms, ask for that gym's equipment before prescribing.

## 7. Load basis and logging
- Record the load basis: machine stack, per dumbbell, per hand, per leg, bodyweight, added weight, or explicitly unspecified.
- Machine settings are separate from loads.
- Never invent sets, reps, dates, loads, settings, RIR, failure status, distance, duration, or equipment.
- Before marking a load unknown, check the latest earlier confirmed load in workout-log.csv and current-state.json.

## 8. PRs
- personal-records.csv is the only PR index, with at most one row per exercise. Update an existing row in place.
- **Loaded-exercise load PR:** the heaviest load completed for at least 10 clean reps to failure. For lat pulldown rows before 2026-12-21, count the combined reps of one combo set.
- Bodyweight benchmarks must be comparable. Daily pull-up max-rep sets can update the bodyweight rep benchmark.
- current-state.json stores the latest session performance, not a PR list. workout-log.csv stores every reported set and is never pruned.
