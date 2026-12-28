# Claude Survival Kit

Claude writes the quiz, sits the exam, and saves the answers. If Claude locks you out, the paperwork still works.

## 1. Distill Claude Model

In a fresh directory, open Claude Code and type

```text
/distill-claude-model
```

No seed file. No homework. Claude picks ten questions, saves them to `claude-questions.txt`, then answers each with a brief explanation in `claude-answers.jsonl`. A full batch uses eleven headless requests. Run again in the same directory to resume. A completed batch costs no further headless requests. Start in another empty directory for a new batch.

Already have questions? Use `/distill-claude-model questions.txt answers.jsonl` with one question per line. The old `/run-claude-engine` command still works.

This skill prepares examples for review. It does not train a model, extract weights or collect private reasoning. Questions go to Claude via `claude -p`. Leave secrets out. Usage may incur charges. Check your plan and [terms](https://www.anthropic.com/legal/consumer-terms) before automation or training.

## 2. Claude Chargeback

**Hit a usage limit?** Wait for the reset and resume. If sign-in failed, check your login.

**Confirmed suspension cut short a paid period?** Use `/claude-chargeback` to review the dates, document service received and request a refund for any substantiated shortfall. If unresolved, the skill can draft a request for issuer review. Nothing is filed automatically.

Locked out of Claude Code too? [Open the checklist and templates directly](skills/claude-chargeback/SKILL.md). Markdown has yet to suspend anyone.

## Install

Use Git, Python 3.9+ and Claude Code on macOS or Linux.

```sh
git clone https://github.com/thkbaldpsychologist/claude-survival-kit.git
cd claude-survival-kit
mkdir -p "$HOME/.claude/skills"
for skill in distill-claude-model claude-chargeback run-claude-engine; do
  target="$HOME/.claude/skills/$skill"
  if [ ! -e "$target" ]; then
    cp -R "skills/$skill" "$target"
  fi
done
```

Existing skills are skipped. If upgrading, back up your old `run-claude-engine` folder and replace it with the alias in this repo. Start a fresh Claude Code session.

For a headless run from a fresh working directory, use
`python3 ~/.claude/skills/distill-claude-model/engine.py`.

Keep receipts, statements, support emails and datasets out of GitHub. Use fictional examples in issues.

Unofficial and independent of Anthropic.
