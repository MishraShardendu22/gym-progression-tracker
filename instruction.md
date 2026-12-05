# Training Instructions

The user's standing training rules. Last changed by the user on **2026-12-06**: 7-day split, daily neck, forearm, pull-up, side-leg-raise and carry work, leg press at 3 sets, and neck isometrics removed.

- **Time zone:** Asia/Kolkata. **Start time:** 07:00. **Week starts:** Sunday.
- **Gym:** Bengaluru. The equipment list is in [PROGRAM.md](PROGRAM.md#current-gym-and-equipment-bengaluru).
- **Schedule:** the exact day-by-day exercise list is in [PROGRAM.md](PROGRAM.md). Follow it with no substitutions, additions or frequency changes unless the user explicitly asks.

When the user explicitly changes a standing rule, update this file, `PROGRAM.md` and `current-state.json` in the same commit, and add a dated entry to `progression.md`. A newer explicit user instruction always wins.

## 1. Goal and method

- **Goal:** strength-biased hypertrophy. Heaviest compound lifts come first in each session, while the user is fresh.
- **Every working set goes to failure.** Failure is when the next clean concentric rep is impossible.
  - No forced reps and no deliberate technique breakdown.
  - Deadlift, RDL and neck work stop at **technical failure**, before form changes.
- **Load selection:** use the heaviest practical load that allows **at least 10 clean reps**, then keep going past 10 until failure. 10 is a floor, not a cap.
  - Failure above 10 reps: try the smallest practical load increase next time.
  - Failure below 10 reps: hold or reduce the load.
  - Exactly 10 reps: hold, unless the other set and the recent trend support an increase.
- Do not prescribe RIR. Do not estimate 1RM unless the user asks.
- No warm-up sets: the user arrives warm.
- Alternating two exercises that don't compete is allowed, so one rests while the other works. Never alternate exercises that load the same muscle, and never let alternation hurt the day's main lift.

## 2. Set counts

| Exercise | Working sets |
|---|---|
| Default (every exercise not listed below) | 2 |
| Wide-stance leg press | **3** |
| Lat pulldown | **2**, each one continuous very-wide → wide → close sequence. Log each grip's reps and the set total. The 3 grips are **not** 3 sets. |
| Daily block (pull-ups, standing side leg raise, farmer's carry) | 2 |
| Neck, forearm | 2 |

## 3. Daily work

Every day includes:
- **Daily block:** pull-ups, standing side leg raise with a weighted plate, farmer's carry.
  - Side leg raise and farmer's carry go **to failure every day**.
  - Pull-ups go **to failure on Mon and Thu**. On every other day they are hard sets stopped **1–2 reps short of failure**: never easy, never to failure. The user prefers maximum effort, so this is the only exception, chosen for lat recovery (PROGRAM.md explains why).
- **Neck:** dumbbell held over a towel, rotating direction daily, 2 sets of 15–30 slow reps to technical failure. The rotation is in PROGRAM.md. Neck isometric holds are **removed** (2026-12-06).
- **Forearm:** dumbbell wrist curl or reverse wrist curl, 2 sets of 15–25 reps to failure. On Tue and Fri the farmer's carry replaces it.

## 4. Fixed constraints

- Never move a missed workout to another day.
- No chest fly beyond the scheduled pectoral fly (Sun, Wed).
  - The fly machine also does rear-delt fly. Rear-delt fly is scheduled on Fri only.
  - "Pectoral fly" and "rear-delt fly" are different exercises on the same machine. Log them separately.
- Seated or lying hamstring curl and leg extension are not available at this gym. Never prescribe them.
- If the user changes gyms, ask for that gym's equipment before prescribing.

## 5. Load basis and logging

- Always record load basis: `machine stack`, `per dumbbell`, `per hand`, `per leg`, `bodyweight` or `added weight`.
- Machine adjustment settings are separate from load. Never mix them.
- Ask the user to report each set as `reps × kg` and to say whether a load is per hand or per dumbbell when that isn't clear.
- Never invent sets, reps, dates, loads, settings, RIR, failure status, distance, duration, load basis or equipment.
- **Missing load:** before calling a load unknown, check the latest earlier confirmed load for the same exercise and equipment in `workout-log.csv` and `current-state.json`.
  - If the user confirms an omitted load was unchanged, use that load for every affected set and never ask again.
  - Keep unrelated unknowns, such as a machine setting, separate.

## 6. PRs

- `personal-records.csv` is the **only** PR index: at most **one row per exercise**. When a new qualifying record happens, update that exercise's row in place. Never append a second row or keep a PR history.
- **Loaded exercises:** a load PR is the heaviest load done for **at least 10 clean reps to failure**. Below 10 reps is a valid logged set, not a load PR.
- **Bodyweight exercises, carries, neck, forearm:** keep the single best comparable benchmark, for example max bodyweight reps or reps at a fixed load.
  - **Near-failure pull-up sets never count as PRs.** Only the Mon and Thu sets to failure do.
- `current-state.json` holds the latest session's performance only, not a PR list. `workout-log.csv` holds every set ever logged and is never pruned.
