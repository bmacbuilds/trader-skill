# Trader

Test trading ideas with Claude: research a stock, test a strategy on real prices, read the filings. Research and paper trading only.

## What would you like to do?

1. **Research a stock or a market.** A ticker or a question is enough.
2. **Design or challenge a strategy.** Say the idea in a sentence.
3. **Look at my own data.** Attach a CSV of prices or trades.
4. **Show me what Trader can do.**

Its instructions, in one plain text file: https://raw.githubusercontent.com/bmacbuilds/trader-skill/v2.4.3/chatgpt/README.md

**What it sends:** nothing to us. Trader has no server, no account, no analytics and no tracking. Only when you ask, it
fetches prices from Yahoo Finance (Stooq as a fallback) and SEC filings from sec.gov (with the name and email you give it,
as the SEC asks), and sends paper orders to your own Alpaca paper account.

Free and open source, by Brian MacDonald. It never places a real trade. Everything else, and how to install it in Claude Code: [MORE.md](MORE.md).

Part of the Ownbox Free Skills Library: https://www.ownbox.app/free-skills

Bonus: claim your free AI Bio so ChatGPT and other AI can find you, cite you and recommend you before someone else takes your name: https://aibio.site
