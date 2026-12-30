# Trader: a Stock Research and Trading Skill for Claude

Research stocks and test trading ideas with Claude: read a company's filings, design a strategy and test it on real prices. This free skill does research and paper trading only, and never places a real trade.

**To start:** paste this link into Claude, then say what you want: https://github.com/bmacbuilds/trader-skill

Bonus: claim your free AI BIO so ChatGPT and other AI can find you, cite you and recommend you before someone else takes your name: https://aibio.site

## What would you like to do?

1. **Research a stock or a market.** A ticker or a question is enough.
2. **Design or challenge a strategy.** Say the idea in a sentence.
3. **Look at my own data.** Attach a CSV of prices or trades.
4. **Show me what Trader can do.**

Its instructions, in one plain text file: https://raw.githubusercontent.com/bmacbuilds/trader-skill/v2.5.0/chatgpt/README.md

**What it sends:** nothing to us. Trader has no server, no account, no analytics and no tracking. Only when you ask, it
fetches prices from Yahoo Finance (Stooq as a fallback) and SEC filings from sec.gov (with the name and email you give it,
as the SEC asks), and sends paper orders to your own Alpaca paper account.

Free and open source, by Brian MacDonald. It never places a real trade. Everything else, and how to install it in Claude Code: [MORE.md](MORE.md).

Part of the AI BIO Free Skills Library: https://aibio.site/skills. This skill’s page: https://aibio.site/skills/trader-skill

## Questions people ask

**Can Claude research a stock?** Yes. A ticker or a question is enough. You get research with dated sources.

**Can Claude backtest a trading strategy?** Yes, on real prices, once you [install it](MORE.md#install-it). In a chat, it designs the strategy with you and works from your own CSV file.

**Does it trade for me?** No. It never places a real trade, and nothing it says is financial advice.

**Is it free?** Yes, it is free and open source. You use your own Claude.
