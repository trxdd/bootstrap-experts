# Project outputs

Use the repo's established locations and names. Combine sections in a small project. Create a file only where it fills a real gap. The following are defaults for an empty repo.

| Location | Keep here |
| --- | --- |
| docs/principles.md | Core user promise, ranked priorities, nonnegotiable constraints, common mistakes and one worked conflict. For existing projects add baseline debt with evidence and when to revisit it. |
| docs/goals.md | Primary user outcome, measurable subsystem targets and exact checks. Separate research questions from release gates. |
| docs/design-guide.md | Signature interaction and visual decisions, tokens or references, state changes, accessibility and craft checks. |
| docs/voice-and-tone.md | Speakers, tone by context, terminology, editorial conventions, worked edits and checks from the writing module. |

A useful goals row fits one decision. Link the source of truth and affected code, name the test or command, specify setup and expected result, include a counterexample, then say what still needs a person or device. Link existing runbooks instead of repeating commands. Keep proposals and open questions visibly separate from required rules.

In the applicable AGENTS.md, adapt the [protocol](../assets/protocol.md) to real relative links and existing sections. Keep prior instructions. Merge overlapping sentences, route each task to only the necessary files and avoid a second source of truth. When guidance already suffices, leave it alone. Walk links from the entry point. Run the [local link checker](../scripts/validate-references.py) on changed Markdown when useful. Invoke it with python3 and one or more file paths from the project. It checks simple relative paths only. It exits nonzero on missing targets, unreadable input or zero checked paths. Review anchors, external sources and pre-existing debt separately. Check the adapted protocol inside its target repo, where the project links can resolve.
