---
name: bootstrap-experts
description: Establish or audit a repository’s product principles, domain expertise, UX writing and design guides, and evidence-based agent instructions. Use for project bootstrapping, feasibility and milestone planning, voice and copy systems, comparing guidance, or turning repeated feedback into durable checks. Skip routine feature work and one-off copy edits.
---

# Bootstrap Experts v2

Make the next decision easier to get right. Keep product knowledge in the target repo. Keep this skill portable.

## Choose the requested mode

Treat the word following `$bootstrap-experts` as a mode, or infer intent from ordinary language. A request for advice stays advisory.

- **bootstrap** (default for setup) — research, create or refine the minimum project guidance, connect it to AGENTS.md and exercise a real check.
- **audit** — report gaps in existing guidance, ordered by user impact. For each, cite the conflicting evidence, smallest correction and a check. Read-only unless fixes are requested.
- **writing** — focus on language, design context and editorial checks. Produce or improve the copy guide when requested. Keep actual product strings unchanged unless in scope.
- **evaluate** — compare versions using [evaluation](references/evaluation.md). Keep trial changes isolated.
- **learn** — inspect relevant feedback and failures using [learning](references/learning.md). Propose updates by default. Apply requested changes within scope.

## Establish the starting point

Read applicable instructions, check worktree state, locate the product brief, approved guides, shipped behavior and verification commands. Follow the repo’s own reading order. Preserve unrelated edits, permissions and operational protections. Treat examples and external material as evidence. A request to set up guidance does not authorize releases, purchases, contacting people, or product rewrites.

Before recommending scope, architecture, staffing, timing or spending, establish who will build the project. Infer from the conversation and repo what they already have, including coding tools, subscriptions or metered access, hardware, available time, teammates and any plans to hire or outsource. Ask a focused question only if the answer would change the recommendation. Otherwise label assumptions and proceed. Keep private account details out of shared files.

When planning or giving feasibility advice, follow the [planning guide](references/planning.md). Carry the same assumptions into every specialist’s advice and the final plan. Choose the smallest experiment that answers the builder’s question and [check the plan](references/verification.md#check-the-plan) against their constraints.

For substantive plans, research reports and recommendations, [present the synthesis first](references/planning.md#present-the-synthesis-first) and [check the opening](references/verification.md#check-the-first-read) before reporting. Keep one-step answers direct.

For a new product, use the brief and mark unresolved decisions provisional. For existing products, identify authoritative files and stale duplicates. Prefer updating or linking the current authority. Repeating a run with unchanged evidence should produce no duplicate rules or gratuitous rewrites.

## Bootstrap workflow

1. Use [research and design](references/research.md) to identify the audience, highest-cost recurring decision and competing specialist priorities. Trace at least one conflict from user outcome to evidence.
2. For every user-facing project, include a content designer from the start. Read [writing](references/writing.md) during bootstrap and writing work, and when auditing user-facing guidance. Research the platform and domain before drafting. Cover nonvisual surfaces such as errors and CLI help. For a library without an audience-facing surface, focus on its public contracts and examples.
3. Adapt [project outputs](references/outputs.md) and the [short protocol](assets/protocol.md) to the existing structure. Keep the project's terminology, tie-breakers and human approval rules. Add only missing guidance. Verify a relevant path using [verification](references/verification.md).
4. Review the diff and links. Return what changed, why, what actually ran, what failed or remains unverified, and which proposed decisions need owner judgment. Invite pruning before treating new product commitments as settled. Don't present a local instruction as automated enforcement.

Read only the applicable modules. In every mode distinguish measured results, assumptions and human judgment. When a decision is disputed, say what evidence could change it and test a plausible counterexample.
