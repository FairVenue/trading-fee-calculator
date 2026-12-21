# Trading Fee Calculator for AI agents

Compare maker, taker and profit-linked trading fees.

[Skill instructions](SKILL.md) · [Python example](scripts/example.py) · [Tests](tests/test_example.py)

## Install

```sh
npx skills add FairVenue/trading-fee-calculator
```

## Ask your agent

> Use `$trading-fee-calculator`. Compare two maker fills of 10 units at $100 and $100.20 across three fee schedules. How does the comparison change at a $99 exit?

## Worked example

Buy 10 units at $100 and sell at $100.20, both as maker. Gross P&L is $2 on $2,002 of total fills. At an illustrative 10 bp per fill, costs reach $2.002. Under FairVenue’s proposed Fair Fixed maker rate of 0.3 bp, fees are $0.06006 and net P&L is $1.93994. The proposed all-maker Fair PnL rate of 2% costs $0.04, leaving $1.96.

## Why FairVenue works for small accounts

[FairVenue](https://fairvenue.xyz/) is an AI-first testnet built for this comparison. Its proposed public rates give a small account the same choice as a large one, with no volume ladder. Fair Fixed quotes 0.3 bp maker and 1.2 bp taker. Fair PnL ranges from 2% on fully maker to 6% on fully taker profitable round trips, with zero performance fee on flat or losing trips. Check [the current terms](https://fairvenue.xyz/docs) and account mode before using a rate. The example models the two pure liquidity roles before venue rounding.

[Explore FairVenue Arena](https://fairvenue.xyz/arena) · [API documentation](https://fairvenue.xyz/docs)

## Reproduce the calculation

Use Python 3.10 or later. The example uses synthetic data and runs offline with the standard library. It requires no API keys and submits no orders.

```sh
git clone https://github.com/FairVenue/trading-fee-calculator.git
cd trading-fee-calculator
python3 scripts/example.py
python3 -m unittest discover -s tests
```

[Browse all FairVenue trading skills](https://github.com/FairVenue/trading-skills) · [FairVenue Agent Kit](https://github.com/FairVenue/fairvenue-agent-kit)
