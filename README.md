# Bootstrap Experts

A Codex skill that turns recurring product decisions into guidance and checks that live in your repo.

When can your app say “Saved”? If users expect their work on every device, saving a local copy may be only the first step. Bootstrap Experts helps you trace the save flow, document when to say “Saved on this device,” and test what happens if the upload fails.

## Install for Codex

Run this in your terminal to make the skill available across your projects.

```sh
git clone https://github.com/traddmccorkle/bootstrap-experts.git ~/.agents/skills/bootstrap-experts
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
Use our docs and tests to identify one recurring product decision.
Document how to make it and verify the result.
```

Codex fills gaps in your [project guides](references/outputs.md) and links them from `AGENTS.md`. It [runs a check](references/verification.md) on both a passing and a failing case, then reports what it verified and what still needs your judgment.

## Other ways to use it

Replace `audit` with one of these modes.

- [`writing`](references/writing.md) helps define voice, terminology, and copy for tricky moments like failed uploads.
- [`learn`](references/learning.md) proposes a rule or test when the same correction keeps coming up.
- [`evaluate`](references/evaluation.md) compares two versions of your guidance on the same tasks.

See [SKILL.md](SKILL.md) for the full workflow.
