# Training Instructions

Standing rules last changed 2026-12-09. Time zone Asia/Kolkata. Week starts Sunday. Gym: Bengaluru.
Follow the exact split in PROGRAM.md. No substitutions, additions or frequency changes unless the user explicitly asks. When the user changes a standing rule, update this file, PROGRAM.md and current-state.json in one commit, and add a dated entry to progression.md. Newest explicit user instruction wins.

## Goal and method
- Goal: strength-biased hypertrophy.
- Normal exercises: 2 working sets, each to failure with clean technique. Deadlift, RDL and neck work stop at technical failure.
- Load selection: heaviest practical load permitting at least 10 clean reps, then continue to failure. Above 10: smallest practical increase next time. Below 10: hold or reduce. Exactly 10: hold unless the other set and trend support an increase.
- Lat pulldown: exactly 2 working sets per session. Each working set is one continuous very-wide → wide → close sequence. Record reps for each grip and the combined total. The three grips are not separate working sets.
- Wide-stance leg press: 2 working sets.
- No RIR prescriptions or 1RM estimates unless asked. No warm-up sets.
- Alternating non-competing exercises is allowed, but never compromise the main lift.

## Daily exercise block
Every day, Wednesday included (there are no rest days):
- Pull-ups: one set of as many clean bodyweight reps as possible.
- Standing side leg raise: one set, 15 kg per leg × 30 reps per side.
- Farmer's carry: one round, 22.5 kg in each hand.
- Wrist curl: one set at 7.5 kg every day; record reps and load basis when supplied, never infer them.
- This is one pass only. Do not turn the side raises or carry into failure sets. Pull-ups are a max-clean-rep set.
- There are no rest days. Wednesday is a training day (PROGRAM.md).

## Neck work
- Tuesday and Friday only: four-direction neck isometric holds (front, back, left, right), 2 rounds of 10 seconds per direction.
- No neck work on other days. Do not substitute loaded neck flexion, extension or lateral flexion.

## Fixed constraints
- Never move a missed workout to another day.
- Pectoral fly and rear-delt fly are two separate exercises on the same pec-fly machine. Pectoral fly: Tuesday and Friday. Rear-delt fly (machine reversed, facing the pad): Wednesday and Friday, 2 working sets. Log them under their own names. Rear-delt fly was added by the user on 2026-12-08. Historical rows before 2026-12-08 that were labeled rear-delt fly were confirmed as pectoral fly and stay that way.
- Seated/lying hamstring curl and leg extension are unavailable. Never prescribe them.
- If the user changes gyms, ask for that gym's equipment before prescribing.
- No rest days. Never prescribe rest because an older note says Wednesday is a rest day; that rule was removed on 2026-12-09.

## Load basis and logging
- Record load basis: machine stack, per dumbbell, per hand, per leg, bodyweight, added weight, or explicitly unspecified.
- Machine settings are separate from loads.
- Never invent sets, reps, dates, loads, settings, RIR, failure status, distance, duration, or equipment.
- Before marking a load unknown, inspect the latest earlier confirmed load in workout-log.csv and current-state.json.

## PRs
- personal-records.csv is the only PR index, with at most one row per exercise. Update an existing row in place.
- Loaded-exercise load PR: heaviest load completed for at least 10 clean reps to failure.
- Bodyweight exercise and carry benchmarks must be comparable. Daily pull-up max-rep sets can update the bodyweight rep benchmark.
- current-state.json stores latest session performance, not a PR list. workout-log.csv stores every reported set and is never pruned.
