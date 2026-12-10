# Your Mom's Most Repeated Line

[![make.fun](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/tenma325/moms-most-repeated-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/tenma325/moms-most-repeated-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

This repository holds my entry for the make.fun bounty [Your Mom's Most Repeated Line](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7).

The bounty asks for one line, at most 200 characters: the sentence a mom has repeated ten thousand times, specific enough that the whole family hears her voice. My line keeps her two-part doorstep ritual in a single breath — the jacket order with its catch-your-death forecast, and the arrival text demanded in capital letters, THE SECOND, with an escalation to a sister and the police if that second slips by.

## How the program works

```bash
python3 main.py
```

The script scores the refrain's doorstep signals — the jacket, the forecast, the capital-letter deadline, the rejected one-hour delay and the double escalation — and confirms the line stays within 200 characters on a single line. Only then does it write the line, plus a trailing newline, to `/output/entry.txt` and print it.

## License

MIT — see `LICENSE`.
