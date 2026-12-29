---
name: bootstrap-experts
description: Assemble a project’s expert team by researching every relevant discipline and saving sourced guidance for future agents. Use to bootstrap a new or existing project, consult a specialist, audit or refresh research, plan feasibility, develop writing guidance, evaluate alternatives or learn from corrections. Skip routine implementation unless expert advice is requested.
---

# Bootstrap Experts v2

Find the expertise the builder may not know to ask for. Research what practitioners and evidence say, resolve trade-offs for this project and leave that knowledge where future agents will use it. Experts are research perspectives. Never imply that a person reviewed the project.

## Choose the scope

Infer intent or use the mode after `$bootstrap-experts`. Advice stays advisory.

- **bootstrap** (default for setup) — build the full team for a new project or fill gaps in an existing one. Research every relevant field, preserve approved decisions and connect the results to AGENTS.md. Reruns reuse valid work.
- **consult** — answer a question through one or more named specialties, practitioners or topics. Follow [consultation](references/research.md#consult-a-specialist) even without a prior bootstrap. Read-only unless changes are requested.
- **audit** — compare the product and its guidance with the expertise it needs. Apply [research](references/research.md) and review [writing](references/writing.md) for user-facing work. Rank missing fields, stale claims and conflicts by user impact. Cite evidence, the smallest correction and a check. Read-only unless fixes are requested.
- **writing** — use [writing](references/writing.md) for language, design context and editorial checks. Improve guides when requested. Keep product strings unchanged unless in scope.
- **evaluate** — compare versions using [evaluation](references/evaluation.md). Keep trials isolated.
- **learn** — inspect feedback and failures using [learning](references/learning.md). Propose updates by default and apply requested changes within scope.

## Establish the starting point

Read applicable instructions and check the worktree. Find the brief, audience, approved guides, shipped behavior, existing expert research and verification commands. Follow the repo’s reading order. For new products mark unresolved decisions provisional. For existing products reconcile stale duplicates with the current authority. Preserve unrelated edits and protections. Setup does not authorize releases, purchases, contacting people or product rewrites.

## Bootstrap the project

1. Follow [research](references/research.md) to map the whole project and research each discipline. Include a content designer from the start for user-facing work. Use [writing](references/writing.md) for screens, errors, CLI help and other audience-facing surfaces. For libraries include public contracts and examples.
2. Connect findings across disciplines. Trace at least one real conflict from the user outcome through competing evidence to a decision and a check. Keep the rest of the team’s findings available for other decisions.
3. Follow [project outputs](references/outputs.md) to save the team, evidence and decisions in the target repo. Adapt the [agent protocol](assets/protocol.md) so agents can apply them without rerunning this skill. Preserve local terminology, priorities and approval rules.
4. [Verify](references/verification.md#check-the-expert-team) coverage and future use. Exercise a relevant check, review the diff and links, and report what changed, what ran, failures, evidence gaps and decisions for the owner. Keep proposals open to revision.

## When planning or advising

Before recommending scope, architecture, staffing, timing or spending, establish who will build the project. Infer tools, subscriptions or metered access, hardware, available time, budget and hiring plans from the conversation and repo. Ask only when the answer changes the recommendation. Otherwise state assumptions and proceed. Keep private details out of shared files.

Follow the [planning guide](references/planning.md) for feasibility and plans. Carry the same assumptions into every specialist’s advice. Choose the smallest experiment that answers the builder’s question and [check the plan](references/verification.md#check-the-plan) against their constraints.

Before prioritizing a user problem in any mode, [check the journey](references/research.md#check-the-user-journey) and [verify the resulting priorities](references/verification.md#check-user-priorities).

For substantive plans, research reports and recommendations, [present the synthesis first](references/planning.md#present-the-synthesis-first) and [check the opening](references/verification.md#check-the-first-read). Keep one-step answers direct. In every mode distinguish measurements, assumptions and judgment. For disputed decisions test a plausible counterexample and explain what could change the answer.
