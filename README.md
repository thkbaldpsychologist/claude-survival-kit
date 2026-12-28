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

## Claude Chargeback

**Let Codex or another browser-enabled agent do the paperwork.** Connect the browser profile with your relevant mailbox and Claude Support session. An open tab alone does not grant browser control. If you’re locked out, the agent can still collect email records and check the alternative support route.

Open the cloned repo in your agent and paste this prompt.

> Use `skills/claude-chargeback/SKILL.md` for my case. Drive the connected browser, collect the relevant receipts, suspension notice and support history into a private folder outside this repo. Check for an existing request first. Open the official refund flow and show me the request before sending. After approval, talk to Fin or the available support agent, save the full reply and report the outcome and missing evidence. Do not cancel anything or file a dispute.

A pending ticket stays pending. If the refund is granted, keep the confirmation and check for the credit. [Open the manual checklist](skills/claude-chargeback/SKILL.md) if you prefer to handle the conversation yourself.

If Claude Code is still available, use `/claude-chargeback`. A temporary usage limit or failed login alone doesn’t establish a suspension. Check the reset time or your login before starting a billing dispute.

## Install

For the checklist alone, open the link above. No install required.

For Codex or another agent, open the cloned directory after the first two commands. To install the optional Claude Code command, run the remaining lines and start a fresh session. An existing installation is left untouched.

```sh
git clone https://github.com/thkbaldpsychologist/claude-survival-kit.git
cd claude-survival-kit
mkdir -p "$HOME/.claude/skills"
if [ ! -e "$HOME/.claude/skills/claude-chargeback" ]; then
  cp -R skills/claude-chargeback "$HOME/.claude/skills/"
fi
```

Keep receipts, statements, support emails and account details out of GitHub. Use fictional examples in issues.

Unofficial and independent of Anthropic.

## License

[MIT + No Capture License (MITNC-1.1)](LICENSE). This is a [source-available license](https://github.com/the-shop/mitnc/tree/v1.1) with exclusions. Review the terms before reuse.
