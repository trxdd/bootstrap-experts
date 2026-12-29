# Bootstrap Experts

**Build an expert team for your project with Codex.** Start with an idea or an existing repo. Bootstrap Experts identifies the disciplines your project needs, researches each one, and saves what it learns so future agents can use it.

Say you’re building a sleep sounds app. You know how to build the player. Who checks the science behind your App Store copy? What happens when headphones disconnect at night? Where can you offer paid sounds without interrupting bedtime?

[Install](#install-for-codex) · [Bootstrap a project](#try-it-in-your-project) · [Consult an expert](#consult-an-expert)

## How it works

1. **Assemble the team.** Codex looks across the product, from science and engineering to design, marketing and monetization. The [mix of specialties](references/research.md) depends on the project.
2. **Research each field.** Codex reads studies, technical documentation and published work by practitioners. It checks assumptions against evidence of how people use the product, flags gaps and explains where specialists disagree.
3. **Keep the knowledge in your repo.** Codex creates or updates a [guide to the experts](references/outputs.md#keep-the-team-in-the-project), usually `docs/experts.md`. It connects the guide to `AGENTS.md` so future agents can find the relevant sources, decisions and checks.

Each expert represents a field of research. A citation doesn’t imply that the author reviewed your project.

## Examples

<details open>
<summary><strong>Sleep sounds app · Who belongs on the team?</strong></summary>

| Specialty | How it could shape the product |
| --- | --- |
| Sleep research and behavioral science | A [systematic review of continuous noise](https://pubmed.ncbi.nlm.nih.gov/33007706/) found that evidence for improved sleep was very weak. Describe what the listener controls and avoid promising a health outcome. |
| Sound design and audio engineering | Listen for seams and sudden changes as loops repeat. Follow [Apple’s audio guidance](https://developer.apple.com/documentation/avfaudio/responding-to-audio-route-changes) and test that playback pauses when headphones disconnect. |
| iOS design, accessibility and writing | Make the timer easy to set in the dark. Check the controls with VoiceOver, large text and Reduce Motion. |
| Marketing and monetization | [Test App Store screenshots](https://developer.apple.com/app-store/product-page-optimization/) showing the mixer or the timer. Try offering paid packs while browsing and keep playback free of sales prompts. |

**A decision for the team** — If marketing wants to lead with “Fall asleep faster,” ask what the research supports. For a mixer with a fade timer, the writer might suggest “Mix your rain sounds and choose when they fade.”

</details>

<details>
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

The full team might include engine programmers, technical artists, encounter designers, accessibility specialists, writers, publishers and economy designers. A single combat decision needs only some of them.

A boss casts a deadly spell. One player can stop it. The other’s interrupt is on cooldown.

The [Guild Wars 2 raid team](https://www.guildwars2.com/en/news/encounter-design-killing-players-in-fun-and-interesting-ways/) describes a timing bug that left players unsure why they died. [Final Fantasy XIV](https://eu.finalfantasyxiv.com/uiguide/battle/battle-target/ecast_interrupted.html) marks spells that can be silenced. [Xbox’s accessibility guidance](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103) recommends multiple ways to perceive important cues.

**Proposed rule** — Warn the whole raid with an icon and a sound. Show “Interrupt now” only to players who can act. Clear the warning as soon as the cast stops.

**Check** — Mute the game. Can both players spot the cast? Does only the first see the prompt? Once they interrupt, both warnings should disappear.

</details>

<details>
<summary><strong>Open-source project · What belongs at the top of this README?</strong></summary>

[Open Source Guides](https://opensource.guide/finding-users/) recommends showing the problem a project solves. [GitHub’s README guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) emphasizes how to get started. The challenge is showing enough detail without burying the first prompt.

**Proposed rule** — Show the team at work on a familiar product. Keep the examples [collapsible](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) and make the read-only option easy to find.

**Check** — Ask a new reader what the skill does and which prompt they’d try without changing files.

</details>

## Install for Codex

Run this once in your terminal for all your projects.

```sh
git clone https://github.com/trxdd/bootstrap-experts.git ~/.agents/skills/bootstrap-experts
```

If the skill doesn’t appear, restart Codex.

## Try it in your project

**Bootstrap a new or existing project**

```text
$bootstrap-experts bootstrap
```

Start with your brief or open a repo that already has code. Bootstrap once, then use the saved research as you work. Rerun when the project changes direction or a new field becomes relevant. Codex keeps current guidance and fills gaps.

**Audit without changing files**

```text
$bootstrap-experts audit
Which specialties are missing? Where is our evidence weak?
```

## Consult an expert

Ask a focused question with or without a prior bootstrap. Consultations are read-only by default.

```text
$bootstrap-experts consult
Ask the audio engineer and the accessibility specialist how our
fade timer should behave when a phone call interrupts playback.
```

After setup, you can also refer to the team by name in normal requests. Agents that follow the repo’s `AGENTS.md` can use the saved guidance without running the skill again.

Other modes include [`writing`](references/writing.md) for product copy, [`learn`](references/learning.md) for recurring feedback, and [`evaluate`](references/evaluation.md) for comparing guides.

See [SKILL.md](SKILL.md) for the full workflow.
