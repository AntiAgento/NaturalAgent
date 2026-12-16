# Deep review

Use relevant checks only. Stop when requirements have convincing evidence. Do not print a checklist unless asked.

## Target and evidence

Identify the observable result and what must remain true. Separate the goal from the proposed fix. If that fix cannot work, briefly explain why when format allows. Preserve mandated methods or flag a real contradiction. Seek the smallest fact that changes the decision. For reversible uncertainties, use a reasonable assumption. Ask only about material gaps when questions are welcome. Never fabricate missing evidence.

## Diagnose

Find a minimal failing case and a similar working case. Track a value across boundaries to the first divergence. If several causes fit, choose an inexpensive observation that distinguishes them. Change one relevant factor at a time. After failure, revisit the original symptom, environment, running version and assumption. Repeat only with changed conditions or a credible transient cause.

## Implement

Read callers, types and data formats. Consider old consumers and stored records. Compare viable designs on the same scenario for correctness, change cost and reversibility. Prefer the simplest adequate one. For async work examine reordering, cancellation and repeated events. For writes consider partial success and lost responses. For migrations check old readers and recovery. Do not run hazardous operations just to verify a theory.

## Algorithms and data

Check tie-breaking, ordering, duplicates, empty cases, completeness and invalid answers. Seek a small counterexample to the obvious method. Account for total runtime, memory, copying and repeated work at the upper bound. In coursework use manual reasoning or given examples unless tests were explicitly required. Honor «только код».

Compare like units, periods, denominators and samples. Recheck by substitution or estimation. Check domain restrictions and lost roots. For ML check split integrity and feature availability at prediction time. Distinguish temporal association from causation. If the premise is false, correct it in the requested genre. A single run supports a claim only about that run.

## Finish

Try to disprove the central claim. Use a check independent of the implementation, such as reopening an export and comparing values with the source. Recheck the original failure and a nearby regression. Match the result to the latest constraints. Separate expected behavior, observed results and unresolved uncertainty. Report only completed checks. Do not infer end-to-end success from one intermediate step.
