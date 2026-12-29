# Bootstrap Experts

A Codex skill for product decisions you keep explaining. It researches how specialists approach the problem, writes guidance in your repo, and checks whether the product follows it.

Take a bread timer. Should the notification say **“Your dough is ready”** or **“Check the dough”**? The timer can tell you how much time has passed. Only the baker can tell if the dough has risen enough.

[Install for Codex](#install-for-codex) · [Try a read-only audit](#try-it-in-your-project)

## How it works

1. **Find the decision.** Codex reads your brief, code, and existing guides to find a recurring trade-off.
2. **Research it.** Codex usually [chooses three to five specialist perspectives](references/research.md) and compares published work, platform guidance, and similar products.
3. **Document and test it.** Codex updates your [project guides](references/outputs.md), links them from `AGENTS.md` for future sessions, and [checks the result](references/verification.md). It flags what still needs human judgment.

## Examples

<details open>
<summary><strong>iOS app · What happens when the bread timer ends?</strong></summary>

[King Arthur Baking’s experts](https://www.kingarthurbaking.com/blog/2022/08/22/how-to-tell-if-bread-dough-has-risen-enough) explain why rise time varies with kitchen temperature. That suggests a rule for `docs/principles.md`. **The timer prompts a check. The baker advances the recipe.**

Apple’s Human Interface Guidelines help turn that rule into a screen.

| Decision | Proposed guidance |
| --- | --- |
| [Writing](https://developer.apple.com/design/human-interface-guidelines/writing) | Use “Check the dough” in both the notification and the app. |
| [Controls and input](https://developer.apple.com/design/human-interface-guidelines/entering-data) | Offer “Start next step” and “Remind me in 10 min” so the baker can continue or wait without typing. |
| [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) | Support Dynamic Type. Stack the buttons when the labels no longer fit side by side. |
| [Motion](https://developer.apple.com/design/human-interface-guidelines/motion) | With Reduce Motion on, replace the pulsing timer with a steady “Check the dough” label. |

**Check** — Set the largest text size and enable Reduce Motion. Let the timer expire. Can you read both actions and set another reminder without advancing the recipe?

</details>

<details>
<summary><strong>MMORPG · Who should see “Interrupt now” during a raid?</strong></summary>

A boss casts a deadly spell. One player can stop it. The other’s interrupt is on cooldown.

The [Guild Wars 2 raid team](https://www.guildwars2.com/en/news/encounter-design-killing-players-in-fun-and-interesting-ways/) describes a timing bug that left players unsure why they died. [Final Fantasy XIV](https://eu.finalfantasyxiv.com/uiguide/battle/battle-target/ecast_interrupted.html) marks spells that can be silenced. [Xbox’s accessibility guidance](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103) recommends multiple ways to perceive important cues.

**Proposed rule** — Warn the whole raid with an icon and a sound. Show “Interrupt now” only to players who can act. Clear the warning as soon as the cast stops.

**Check** — Mute the game. Can both players spot the cast? Does only the first see the prompt? Once they interrupt, both warnings should disappear.

</details>

<details>
<summary><strong>Open-source project · What belongs at the top of this README?</strong></summary>

[Open Source Guides](https://opensource.guide/finding-users/) recommends showing the problem a project solves. [GitHub’s README guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) emphasizes how to get started. The challenge is showing enough detail without burying the first prompt.

**Proposed rule** — Lead with one concrete decision. Keep the examples [collapsible](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) and give readers a read-only first prompt.

**Check** — Ask a new reader what the skill does and which prompt they’d try without changing files.

</details>

## Install for Codex

Run this once in your terminal for all your projects.

```sh
git clone https://github.com/trxdd/bootstrap-experts.git ~/.agents/skills/bootstrap-experts
```

If the skill doesn’t appear, restart Codex.

## Try it in your project

**Audit without changing files**

```text
$bootstrap-experts audit
Find one place where our guidance conflicts with what the product does.
Show the evidence, the smallest fix, and how to check it.
```

**Create or update project guidance**

```text
$bootstrap-experts bootstrap
Find one decision we’ll face again. Research how specialists approach it.
Cite the sources, update our guides, and run a check.
```

Other modes include [`writing`](references/writing.md) for product copy, [`learn`](references/learning.md) for recurring feedback, and [`evaluate`](references/evaluation.md) for comparing guides.

See [SKILL.md](SKILL.md) for the full workflow.
