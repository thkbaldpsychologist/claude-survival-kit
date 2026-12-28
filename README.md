# Banned by Claude? Refund, chargeback and account appeal guide

**Did you know you can ask your card issuer about a chargeback if Claude bans you mid-subscription?** If you paid for access you didn’t receive and Anthropic hasn’t resolved your refund request, your issuer can review the payment. A ban alone doesn’t guarantee a refund.

**[Open the Claude refund and chargeback templates](skills/claude-chargeback/SKILL.md)** · [Appeal a Claude ban](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals) · [Request a Claude subscription refund](https://support.claude.com/en/articles/12386328-request-a-refund-for-a-paid-claude-plan)

Claude Survival Kit works with **Codex or another coding agent**. No need to ask the bouncer to help write your appeal.

## What to do if you get banned by Claude

1. **Save the evidence.** Keep the suspension notice, invoices, promised access dates and support replies. Record when access actually stopped and any service you received.
2. **Appeal or request a refund.** An account appeal asks Anthropic to restore access. A refund request asks for money back. Use the official links above for the outcome you want.
3. **If billing remains unresolved, contact your card issuer.** Ask which deadline applies and what evidence it needs. Describe the authorized purchase accurately. See [Visa’s UK purchase dispute guide](https://www.visa.co.uk/how-you-pay-matters/chargeback-purchase-disputes.html) for an example. Your issuer’s process may differ.

### Can I get a refund for a previous Claude subscription payment?

**Possibly. Check the service dates on each invoice.** A payment made last month might cover access through this month. For example, if you paid on May 20 for access through June 19 and lost access on June 5, document the missing June access against the May payment. Deduct any credits or refunds.

A later suspension alone doesn’t undo a fully delivered month. If an earlier subscription had its own documented shortfall, ask for a separate review and check the deadline for that payment.

## 1. Distill Claude Model

> [!WARNING]
> **Running Distill Claude Model may get your Claude account suspended or banned.** Codex still sends requests through your Claude account. Check [Anthropic’s terms](https://www.anthropic.com/legal/consumer-terms) before automating requests or using outputs to train a model. If you rely on this account, consider skipping this skill. The refund checklist works independently.

**Recommended: run the engine from Codex or another terminal-enabled agent.** Clone the repo using the [install instructions](#install), open it in your agent and paste this prompt.

> Read `skills/distill-claude-model/SKILL.md`. Resolve `skills/distill-claude-model/engine.py` to an absolute path, then run it once with Python 3 in a fresh working directory outside the repo. Use no arguments. Report the output paths and stop on any error.

The agent manages the local files. The engine still needs an active Claude login and the Claude CLI. It cannot restore suspended access.

If you prefer Claude Code, run `/distill-claude-model` in a fresh directory.

No seed file. No homework. Claude picks ten questions, saves them to `claude-questions.txt`, then answers each with a brief explanation in `claude-answers.jsonl`. A full batch uses eleven headless requests. Run again in the same directory to resume. A completed batch costs no further headless requests. Start in another empty directory for a new batch.

Already have questions? Use `/distill-claude-model questions.txt answers.jsonl` with one question per line. The old `/run-claude-engine` command still works.

This skill prepares examples for review. It does not train a model, extract weights or collect private reasoning. Questions go to Claude via `claude -p`. Leave secrets out. Usage may incur charges. Check your plan and [terms](https://www.anthropic.com/legal/consumer-terms) before automation or training.

## 2. Claude Chargeback

**Locked out of Claude Code?** Give [the checklist](skills/claude-chargeback/SKILL.md) to Codex or another agent. This part works without a Claude login. Paste this prompt with redacted notes.

> Read `skills/claude-chargeback/SKILL.md`. Build a dated timeline and match each payment to the access I received. Flag missing evidence and credits. Draft a refund request for the documented shortfall. If I already tried that and the issue remains unresolved, prepare a draft for my card issuer. Leave unknowns blank. Don’t submit anything.

If Claude Code is still available, use `/claude-chargeback`. A temporary usage limit or failed login alone doesn’t establish a suspension. Check the reset time or your login before starting a billing dispute.

## Install

For the checklist alone, open the link above. No install required.

For Codex or another agent, run the first two commands and open the cloned directory. The engine requires Python 3.9+ and Claude Code on macOS or Linux. Continue through the copy step for Claude Code slash commands.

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

## License

[MIT + No Capture License (MITNC-1.1)](LICENSE). This is a [source-available license](https://github.com/the-shop/mitnc/tree/v1.1) with exclusions. Review the terms before reuse.
