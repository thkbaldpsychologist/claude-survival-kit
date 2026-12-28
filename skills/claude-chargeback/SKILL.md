---
name: claude-chargeback
description: Use a connected browser to collect private evidence, request a refund through Claude Support and draft an issuer review for documented loss of paid Claude access after suspension.
disable-model-invocation: true
---

# Browser-first refund workflow

**Use the connected browser yourself.** When the user requests help with their own case, collect accessible evidence and prepare the request before asking them to gather files manually. **Always contact Anthropic Support / Fin first and save the written response before starting a card dispute.** Do not skip merchant contact or select "no proof" when support is reachable. For draft-only work, stay read-only. A request to install or edit this skill never authorizes a live case.

1. **Check access.** Use the agent’s browser integration with the intended profile. Verify the affected account and billing channel. If ambiguous, ask which account. Pause for user sign-in, verification or CAPTCHA. Never collect passwords, cookies or codes. If browser control is unavailable, offer the checklist below and identify what remains missing.
2. **Collect only relevant records.** Search the authorized mailbox around the billing and access dates for Claude or Anthropic receipts, plan changes, renewal notices, cancellations, suspension, appeal and support replies. Open full threads and match the account, invoice, dates and currency. Check Sent and prior support conversations before contacting anyone. Use an accessible billing page or supplied redacted transaction record to reconcile charges. Never open banking sites by default.
3. **Save privately as you go.** Create a user-only case folder outside the repository and cloud sync, such as a fresh directory under `~/.local/share/refund-cases/` with mode 700. Save relevant originals or cropped captures, dated notes and an evidence index with source, timestamp, time zone and filename. Exclude unrelated tabs, inbox rows and notifications. Keep separate redacted copies for sharing. If capture fails, mark the gap and record a dated transcription. Never invent a screenshot or commit case data.
4. **Use [the official refund flow](https://support.claude.com/en/articles/12386328-request-a-refund-for-a-paid-claude-plan).** For direct billing, open Claude Help or Support, then the messenger. Look for “Send us a message” and “Claude Refund Request”. Follow the current labels. If Fin or another support agent appears, request a genuine review using the verified facts below. If locked out, use [Claude Support](https://support.claude.com/en/articles/9015913-how-to-get-support) and its inaccessible-account instructions. For store purchases follow the official billing-channel guidance.
5. **Before sending**, verify the destination and refund amount. Only send if the user explicitly authorized contacting support for this case. Otherwise show the proposed message and ask once. Answer routine factual follow-ups from verified records within that authorization. Pause for new disclosures, attachment sharing, cancellation, settlement or other commitments unless specifically authorized. Never submit a card dispute.
6. **Capture the actual outcome.** Save the complete sent request, replies, ticket reference and any promised follow-up. Distinguish refund offered, approved, credited, partially refunded, explicitly declined, pending, and unable to contact. Record a bot eligibility result as such. Silence, a login error and a handoff are not refusals. Never seek a denial or repeat requests to obtain one. If pending, record when to check again. On resumption reopen the same thread first.
7. **Return a private handoff.** Give the user the folder path, timeline, evidence index, missing items, current response and next action. Confirm which files were actually saved. Stop for a fully resolved refund. For unresolved amounts, prepare a review draft only if requested, accounting for all prior credits.

## Get the facts on one page

Codex or another agent can run this review without Claude access. Work from redacted notes. Leave missing fields in brackets. Never ask for logins, full card numbers, security codes or unredacted statements. Keep originals private. Follow the authorization rules above.

1. Record each payment separately. Match the posted amount and currency to the invoice and service dates. Reconcile any upgrades, unused-plan credits, refunds and reversals.
2. List when service worked, when it stopped, the stated reason, any restoration and any confirmed access end date. Distinguish cancellation of renewal from immediate loss of access.
3. Collect a dated suspension notice, appeal result, merchant correspondence and any cancellation confirmation. Label unanswered requests as pending.
4. State what went undelivered and show how the amount requested was calculated. Check earlier payments for overlapping service dates or their own documented shortfalls. A later suspension alone does not justify disputing past months. Exclude delivered periods and amounts already refunded. If facts conflict, flag the gap before drafting.
5. Return the timeline, evidence index and editable drafts below. Let the user review every statement. Check the issuer’s actual deadlines and follow-up messages. Use its secure channel for evidence.

## Merchant request

I paid [amount and currency] for [plan] covering [dates]. I used the service through [date]. Access stopped on [date] with the following notice: [short quote]. I believe this needs review because [documented facts]. Please review the suspension and refund [amount] for [specific unavailable service and calculation], accounting for [credits].

## Issuer review if unresolved

Quote the matching card network reason code from the card brand on your receipt:
- **Visa:** `Visa 13.3` (Not as Described or Defective Merchandise/Services, Interruption of Ongoing Services)
- **Mastercard:** `Mastercard 4853` (Not as Described / Defective, Interruption of Ongoing Services)

Only draft an issuer review after contacting the merchant and saving the actual reply (ticket/conversation ID and screenshot). Check the full invoice series for chained upgrades/proration credits so every affected payment in the chain is accounted for accurately.

I authorized [transaction(s) and invoice/receipt IDs]. Requested network reason code: [Visa 13.3 / Mastercard 4853]. My concern is [specific paid service unavailable]. I received [service actually delivered]. I contacted the merchant on [date, channel, conversation/ticket ID] and [actual written outcome]. I request review of [amount] based on [calculation], accounting for [prior credits/refunds]. Enclosed are [receipt/invoice PDFs, suspension notice, merchant contact proof].

Never call an authorized payment fraud. Report later refunds or restoration to the issuer. Do not claim the same loss twice.
