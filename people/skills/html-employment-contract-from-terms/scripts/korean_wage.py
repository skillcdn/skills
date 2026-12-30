#!/usr/bin/env python3
"""Splits a Korean monthly wage into base pay and an agreed overtime allowance, and holds it against the minimum wage.

Usage:  python korean_wage.py (--annual <won> | --month <won>) --minimum <won an hour, from the notice of that year>
                              [--weekly 40] [--overtime <hours a month>] [--premium 1.5] [--probation <percent>]

- --minimum has no default: read the year's notice (references/korea.md says where), since it changes every January.
- Paid hours a month: the weekly hours and the paid weekly holiday, times 365/7/12, rounded up. 40 hours a week give 209.
  Under 15 hours a week there is no paid weekly holiday.
- --overtime is the hours a month the allowance pays for, --premium what an hour of it is paid at: 1.5 where article 56 of the
  Labor Standards Act applies to the workplace, 1 where it does not and the parties agreed on nothing more.
  At 1 the limit of 12 hours a week (article 53) does not bind either, and more is a note and no refusal.
- The base is set so that the hourly ordinary wage is a whole won, and the rest is the allowance, so the allowance is
  never less than the agreed hours come to.
- --probation 90 also shows the wage of a probation paid at 90 percent, which may be under the minimum only on the
  conditions of article 5 of the Minimum Wage Act, and never under 90 percent of it.
Exit: 0 at or over the minimum; 1 under it, or over 52 hours of overtime at a premium over 1 (a note where article 53
does not bind: the figures are printed either way); 2 a wrong command line. Needs Python 3 alone.
"""
import argparse
import math
import sys


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    pay = ap.add_mutually_exclusive_group(required=True)
    pay.add_argument("--annual", type=int)
    pay.add_argument("--month", type=int)
    ap.add_argument("--minimum", type=int, required=True)
    ap.add_argument("--weekly", type=float, default=40)
    ap.add_argument("--overtime", type=float, default=0)
    ap.add_argument("--premium", type=float, default=1.5)
    ap.add_argument("--probation", type=float)
    a = ap.parse_args(argv)
    if not 0 < a.weekly <= 40 or a.overtime < 0 or a.premium < 1 or a.minimum <= 0 or (a.month or a.annual or 0) <= 0:
        print("the pay and the minimum are over 0; weekly hours are over 0 and at most 40; overtime is 0 or more; the premium is 1 or more")
        return 1
    holiday = 8 * a.weekly / 40 if a.weekly >= 15 else 0
    hours = math.ceil((a.weekly + holiday) * 365 / 7 / 12)
    month = a.month if a.month else -(-a.annual // 12)
    hourly = int(month // (hours + a.overtime * a.premium))
    base = hourly * hours if a.overtime else month
    allowance = month - base
    print(f"month {month:,} = base {base:,} ({hours} hours) + overtime allowance {allowance:,} ({a.overtime:g} hours at {a.premium:g})")
    if a.annual:
        print(f"twelve months {month * 12:,}; the year as said {a.annual:,}" + ("" if month * 12 == a.annual else ": rounded up to the won each month"))
    print(f"ordinary hourly wage {hourly:,}; minimum {a.minimum:,}: {hourly / a.minimum * 100:.1f} percent")
    over, low = a.overtime > 52, a.probation is not None and hourly * a.probation / a.minimum < 90
    if over:
        print("over 52 hours of overtime a month is over 12 hours a week, the limit wherever article 53 binds")
    if a.probation is not None:
        print(f"probation at {a.probation:g} percent: hourly {hourly * a.probation / 100:,.0f}, {hourly * a.probation / a.minimum:.1f} percent of the minimum"
              + (": under 90 percent, the least on any condition" if low else ""))
    if hourly < a.minimum:
        print("under the minimum wage: raise the pay or cut the agreed overtime hours")
    return 1 if hourly < a.minimum or low or over and a.premium > 1 else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
