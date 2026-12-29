# Bootstrap Experts

A Codex skill that turns your project brief into design principles, example copy, and checks for future changes.

Say you’re building a detective game. A train ticket and a coffee mug sit on a desk. How do you show players they can examine both without giving away which one solves the case?

Bootstrap Experts reads your code and design notes, then researches how other games handle clues. It brings together game design, UX writing, and playtesting in a few short guides. Here’s what might go in your repo.

| Project file | Example guidance |
| --- | --- |
| `docs/principles.md` | Show players what they can examine. Let them decide what matters. |
| `docs/design-guide.md` | Use the same focus outline for every object players can examine, including the mug and the ticket. |
| `docs/voice-and-tone.md` | Use “Examine ticket” instead of “Collect evidence.” |
| `docs/goals.md` | Watch a new player explore the room. Can they tell both objects are interactive? Does the interface give away the clue? |

Codex links the guides from `AGENTS.md` so it can follow the same rules when you build the next room.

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
Research how similar projects handle it, write a guide, and show
how to check that we’re following it.
```

Codex builds on your [existing guides](references/outputs.md) and reports [what it verified](references/verification.md). It flags anything that needs human input, like the playtest above.

## Other ways to use it

Replace `audit` with one of these modes.

- [`writing`](references/writing.md) helps you set the tone for character dialogue and action prompts.
- [`learn`](references/learning.md) proposes a rule or test when the same correction keeps coming up.
- [`evaluate`](references/evaluation.md) compares two versions of your guidance on the same tasks.

See [SKILL.md](SKILL.md) for the full workflow.
