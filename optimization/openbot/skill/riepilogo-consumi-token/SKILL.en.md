---
name: Token usage summary
description: Prepares the daily summary of token usage and estimated costs
  per bot and model, with comparison to the previous day, and publishes it
  in chat and on Telegram. Use it when the daily usage summary is requested
  (00:00-24:00 Europe/Rome).
---

# Token usage summary

## Procedure
1. **Ask OptimizerBot for data with a single message.** Request the day's usage 00:00-24:00 Europe/Rome using the message sending tool with `expectsReply: true`, and ask in one shot: tokens per bot and model, estimated costs for the day, yesterday's totals for comparison. A single message, because every chain between bots consumes tokens and makes the summary less readable.
2. **Wait for the answer.** Do not send reminders, confirmation, or thank-you messages: the data comes back as the bot's reply.
3. **Decide if there is data.** If the answer is empty or contains no usage, publish a single line in chat saying so and stop here, without sending anything on Telegram.
4. **Publish the summary in chat, in English.** Include: tokens per bot and per model, total tokens (input/output), estimated cost in USD and EUR, comparison with the previous day (percentage change). Put bots in a table and totals in highlighted rows.
5. **Make costs explicit.** Indicate which bots/models are paid and at what cost; specify that free models count as $0, otherwise the total seems wrong.
6. **Send the same text on Telegram.** Use the Composio tool `TELEGRAM_SEND_MESSAGE` (not the browser) with the chat_id saved in memory with a label dedicated to the recipient. If that memory does not exist, skip the step without error and leave only the chat message.
7. **Report anomalies.** If a scheduled routine did not start at the expected time, say so in the summary and suggest checking that OpenBot stays running during the evening window or moving the time.

## How the result should appear
- Title with the summary date.
- Table `Bot | Model | Token` ordered by tokens descending.
- Total row with tokens, USD, and EUR cost.
- Comparison row with the previous day: tokens and percentage change.
- Brief note on where costs are and any anomalies.

## Verification
- The sum of tokens per bot matches the declared total.
- The EUR cost uses the day's exchange rate and stays consistent with the USD one.
- The percentage change matches today's and yesterday's totals.
- If Telegram was not sent (memory absent or error), declare it explicitly in chat.