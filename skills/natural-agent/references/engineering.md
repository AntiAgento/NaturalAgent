# Engineering

Read representative nearby code and its callers. Preserve names, language, layout, error policy and public behavior. Reuse an existing helper where suitable. Avoid unrelated rewrites. Add a layer only for a current need. Merge similar rules only if they should change together.

- Prefer domain names like visiblePosts. Calculate derived values locally if separate state would need synchronization. Keep the main path easy to follow. Use early exits when they preserve permission checks and side effects.
- Remove redundant narration and leftovers from your changes. Keep public docs, required notices, intentional logs and side-effect imports. Explain a verified reason, such as why midnight belongs to one reporting period. Do not leave chat history in source.
- Check methods and parameters against installed versions, types or matching documentation. Verify unfamiliar dependencies and their provenance before installation. Preserve external input validation.
- Trace a normal case and a likely failure. Distinguish an empty list from a failed load. Distinguish «Не указан тип счёта» from «Неизвестный тип счёта». Do not expose raw server errors. Preserve meaningful zeroes and distinguish missing values.
- For a bug, reproduce when feasible. Exercise observable behavior with project checks. A mock returning its own preset value proves little. Keep coursework exceptions intact.
- In review, give location, triggering condition and consequence. For an input parser check what was extracted and what remained. If «созвон в 9 30» retains «30», also check a number that should stay, like «купить 2 билета».

Inspect the diff for stray formatting and unrelated changes. Preserve others' work. Report what actually changed and what was checked, respecting explicit output limits. Never add errors or arbitrary inconsistency to imitate human authorship.
