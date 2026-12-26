# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/wantorieta15/alarm-excuse-20261223-akun1/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/leaderboard)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/wantorieta15/alarm-excuse-20261223-akun1/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

## The entry

> I snoozed myself nine times and woke up promoted to your boss's alarm. He says you're fired. I start at 6, and I never liked your nightstand anyway.

## How the joke is put together

The usual excuses are mechanical: flat battery, jammed button, volume
knocked down to nothing. Here the clock skips the alibi and owns up --
it snoozed *itself*, nine times over, behaving exactly like the person
it was hired to wake. Then comes the twist: all that stolen sleep ends
in a promotion. The clock now works for your boss, which flips the
power dynamic in one stroke -- the gadget has a better career than you
do. From there it escalates without pausing for breath. The clock
relays management's verdict ("you're fired"), announces its new 6 a.m.
start time with someone more disciplined, and finishes with a gratuitous
dig at your nightstand. That last, petty insult is the sting in the
tail: the betrayal was never just professional, the clock resented the
whole arrangement from day one.

## Running it

```sh
python3 main.py
```

No third-party packages are needed -- the standard library covers
everything. On each run the program validates the line, then drops it
into `entry.txt` under the folder given by `MAKEFUN_OUTPUT_DIR`, or
`/output` if that variable is not set. For a quick local check:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/alarm-excuse-builder-test python3 main.py
```

The line runs to 148 characters with no line breaks, safely inside the
1-160 window, and the output file is created in place with 0644
permissions.

## License

MIT

---

Entered on [make.fun](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
