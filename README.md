# Bootstrap Experts

Bootstrap Experts is a Codex skill that researches a design decision and turns what it finds into guidance and checks for your project.

## Which experts would an MMORPG need?

A raid boss starts casting *Ruin*. If nobody stops the spell, the whole group dies. Should every player see **Interrupt now**? What if their interrupt is still on cooldown?

Bootstrap Experts reads your brief and code, then usually [chooses three to five specialist perspectives](references/research.md). It looks for published work by practitioners, platform guidelines, and examples from similar products. The sources vary with the decision.

Here’s how that research could shape this raid.

| Specialty and source | Proposed guidance for your game |
| --- | --- |
| **Encounter design** · The [Guild Wars 2 raid team](https://www.guildwars2.com/en/news/encounter-design-killing-players-in-fun-and-interesting-ways/) describes an attack that fell out of sync and killed players without clear feedback. | Tie the warning to the live cast. Clear it as soon as anyone interrupts the boss. |
| **Combat UI** · [Final Fantasy XIV](https://eu.finalfantasyxiv.com/uiguide/battle/battle-target/ecast_interrupted.html) marks spells that can be silenced on the enemy’s cast bar. | Mark *Ruin* on the boss’s cast bar for everyone. Show each player separately whether their interrupt is ready. |
| **Accessibility** · [Xbox’s guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103) recommend multiple ways to perceive important cues. | Pair a distinct icon with a sound so players can spot the warning without relying on color or sound alone. |
| **UX writing** · [Apple writers Kaely Coon and Jennifer Bush](https://developer.apple.com/videos/play/wwdc2022/10037/) explain how to anticipate the reader’s next action. | Show “Interrupt now” to players who can act. For someone on cooldown, show the time remaining. |

**Proposed rule for `docs/principles.md`**

Warn the whole raid. Show “Interrupt now” only to players who can stop the spell.

**Playtest for `docs/goals.md`**

Mute the sound. Start the fight with one player’s interrupt ready and the other’s on cooldown. Can both spot the cast? Does only the first see “Interrupt now”? When they stop the spell, both warnings should disappear.

Codex links the guides from `AGENTS.md` so it can apply the same rule to the next boss.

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
Find published work by practitioners who approach it differently.
Cite each source and show how it changes the rule you propose.
Explain how to test that rule.
```

Codex builds on your [existing guides](references/outputs.md) and reports [what it verified](references/verification.md). It flags anything that needs human input, like the playtest above.

## Other ways to use it

Replace `audit` with one of these modes.

- [`writing`](references/writing.md) helps you set the tone for character dialogue and action prompts.
- [`learn`](references/learning.md) proposes a rule or test when the same correction keeps coming up.
- [`evaluate`](references/evaluation.md) compares two versions of your guidance on the same tasks.

See [SKILL.md](SKILL.md) for the full workflow.
