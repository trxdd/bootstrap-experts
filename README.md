# Bootstrap Experts

Bootstrap Experts is a Codex skill that turns expert research into design rules, writing guides, and tests for your project.

## Which experts would a detective game need?

A train ticket and a coffee mug sit on a desk. How do you show players they can examine both without giving away which one solves the case?

Bootstrap Experts reads your brief and code, [identifies the relevant specialties](references/research.md), and looks for published work that can help resolve the trade-off. Here’s how three perspectives could shape this scene.

| What the research says | How it shapes this game |
| --- | --- |
| **Puzzle design** · [Andrejs Klavins](https://www.gamedeveloper.com/design/case-of-the-golden-idol) describes how a will in *The Case of the Golden Idol* gave away the answer to an inheritance puzzle. | `docs/principles.md` — Let players compare the departure time with the suspect’s alibi. Leave the contradiction for them to discover. |
| **Accessibility** · [Xbox’s accessibility guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103) recommend conveying important information through more than one sense. | `docs/design-guide.md` — Give both objects the same focus outline and audio cue. A special chime for the ticket would give it away. |
| **UX writing** · [Apple writers Kaely Coon and Jennifer Bush](https://developer.apple.com/videos/play/wwdc2022/10037/) explain how a label helps people predict what happens next. | `docs/voice-and-tone.md` — Use “Examine mug” and “Examine ticket.” “Collect evidence” would tell players what to think before they’ve looked. |

The three perspectives suggest one rule. **Show players what they can examine. Let them decide what matters.**

To test it, `docs/goals.md` could include a playtest. Can a new player find both objects? If they single out the ticket, ask what tipped them off. Was it the departure time or a hint from the interface?

Codex links these guides from `AGENTS.md` so it can apply the same rule in the next room.

## Install for Codex

Run this in your terminal to make the skill available across your projects.

```sh
git clone https://github.com/trxdd/bootstrap-experts.git ~/.agents/skills/bootstrap-experts
```

If the skill doesn’t appear, restart Codex.

## Try it without changing files

Open your project in Codex and send this prompt.

```text
$bootstrap-experts audit
Find one place where our guidance conflicts with what the product does.
Show the evidence, the smallest fix, and how to check it.
```

## Add guidance to your project

```text
$bootstrap-experts bootstrap
Read our brief and existing docs. Pick one decision we’ll face again.
Find relevant experts who approach it from different angles.
Use their published work to propose a rule and a way to test it.
```

Codex builds on your [existing guides](references/outputs.md) and reports [what it verified](references/verification.md). It flags anything that needs human input, like the playtest above.

## Other ways to use it

Replace `audit` with one of these modes.

- [`writing`](references/writing.md) helps you set the tone for character dialogue and action prompts.
- [`learn`](references/learning.md) proposes a rule or test when the same correction keeps coming up.
- [`evaluate`](references/evaluation.md) compares two versions of your guidance on the same tasks.

See [SKILL.md](SKILL.md) for the full workflow.
