# fuck-claude

**Claude can write a sonnet in six seconds. Ask for a refund and suddenly it’s a fucking haiku.**

> Your access has ceased.<br>
> Your subscription still renews.<br>
> Please rate our support.

Two independent Claude Code skills. One keeps the good answers. The other helps you explain to a human why you’re paying for a login screen.

## 🧠 Keep the good bits

Put one question per line in a UTF-8 text file. Try these first.

```text
Why does my sourdough starter smell like a dive bar?
How do I explain a race condition using two drunk chefs and one pizza?
```

Run `/run-claude-engine questions.txt answers.jsonl` in Claude Code. Each line of the output contains a prompt, an answer and a short explanation. It saves each success immediately. Run the same command again to skip completed prompts.

This sends the questions to Claude through `claude -p`. Keep secrets and financial documents out. It uses your configured Claude account and may incur charges. Check your plan and [terms](https://www.anthropic.com/legal/consumer-terms) before running or reusing outputs. No private thoughts, model weights or magic mind-reading.

## 🧾 Banned mid-subscription?

Use `/claude-chargeback` to prepare a timeline, a refund request and, if needed, a draft for your card issuer. If you’re locked out of Claude Code too, [open the checklist directly](skills/claude-chargeback/SKILL.md). Markdown has yet to suspend anyone.

Be honest about what you used. A suspension alone doesn’t establish a refund entitlement. Nothing gets filed automatically.

## Install

With Git, Python 3.9+ and Claude Code on macOS or Linux, run these in a terminal. The copy skips existing skill folders.

```sh
git clone https://github.com/thkbaldpsychologist/fuck-claude.git
cd fuck-claude
mkdir -p "$HOME/.claude/skills"
for skill in claude-chargeback run-claude-engine; do
  target="$HOME/.claude/skills/$skill"
  if [ ! -e "$target" ]; then
    cp -R "skills/$skill" "$target"
  fi
done
```

Start a fresh Claude Code session. For headless use from your terminal, run
`python3 ~/.claude/skills/run-claude-engine/engine.py questions.txt answers.jsonl`.

**Please keep your receipts out of GitHub.** Never post statements, support emails, account identifiers or generated datasets in issues. Use made-up examples.

Unofficial. No affiliation with Anthropic. Probably obvious from the name.
