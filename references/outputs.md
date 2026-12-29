# Project outputs

Use the repo’s established locations and names. Combine sections in a small project. Create a file only where it fills a real gap. The following are defaults for an empty repo.

| Location | Keep here |
| --- | --- |
| docs/experts.md | Which experts to consult for each decision, their research and links to the relevant project guidance. |
| docs/principles.md | Core user promise, ranked priorities, nonnegotiable constraints, common mistakes and one worked conflict. For existing projects add baseline debt with evidence and when to revisit it. |
| docs/goals.md | Primary user outcome, measurable subsystem targets and exact checks. Separate research questions from release gates. |
| docs/design-guide.md | Signature interaction and visual decisions, tokens or references, state changes, accessibility and craft checks. |
| docs/voice-and-tone.md | Speakers, tone by context, terminology, editorial conventions, worked edits and checks from the writing module. |

## Keep the team in the project

Create or update a compact expert guide. Use an existing index if it already serves this purpose. Make each specialty easy to reference by name or task. Include the following for each specialty.

- **When to consult** — decisions, affected features and related specialties.
- **Research** — specific findings with direct sources, limits and review dates or versions. Distinguish observed results from proposed applications. Mark gaps and explain what would close them.
- **Application** — the implication for this project, relevant trade-offs and a check. Link to the authoritative rule, implementation or test wherever it already lives.

Keep the index short by linking to deeper notes when needed. Store each finding once. Reuse current work on reruns. Refresh affected entries when evidence, dependencies, audience or business model changes. Preserve approved decisions and flag conflicts for review. Omit personal account details, confidential examples and raw research dumps.

## Connect decisions to checks

A useful goals row fits one decision. Link the source of truth and affected code, name the test or command, specify setup and expected result, include a counterexample, then say what still needs a person or device. Link existing runbooks instead of repeating commands. Keep proposals and open questions visibly separate from required rules.

In the applicable AGENTS.md, adapt the [protocol](../assets/protocol.md) to real relative links and existing sections. Keep prior instructions. Make the obligation to consult applicable research explicit for every decision, including routine work without a skill invocation. Merge overlapping sentences, route each task to only the necessary files and avoid a second source of truth. When guidance already suffices, leave it alone. Walk links from the entry point. Run the [local link checker](../scripts/validate-references.py) on changed Markdown when useful. Invoke it with python3 and one or more file paths from the project. It checks simple relative paths only. It exits nonzero on missing targets, unreadable input or zero checked paths. Review anchors, external sources and pre-existing debt separately. Check the adapted protocol inside its target repo, where the project links can resolve.
