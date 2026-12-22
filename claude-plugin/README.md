# TraderOS for Claude Code

The `/traderos:trader` skill runs the `traderos` command on this computer for trading research and hypothetical
planning: research a stock, test a strategy on real prices, read the filings. Paper tickets and paper orders only,
never live. Not investment advice.

It needs the TraderOS engine, which is not inside this plugin. Install it from the home page:
[github.com/bmacbuilds/trader-skill](https://github.com/bmacbuilds/trader-skill).

**What it sends:** nothing to us. Trader has no server, no account, no analytics and no tracking. Only when you ask, it
fetches prices from Yahoo Finance (Stooq as a fallback) and SEC filings from sec.gov (with the name and email you give it,
as the SEC asks), and sends paper orders to your own Alpaca paper account.

Free and open source under the MIT license, by Brian MacDonald.

Part of the Ownbox Free Skills Library: https://www.ownbox.app/free-skills
