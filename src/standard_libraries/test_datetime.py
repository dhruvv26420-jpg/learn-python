"""Dates and Times.

@see: https://docs.python.org/3/tutorial/stdlib.html#dates-and-times

The datetime module supplies classes for manipulating dates and times in both simple and complex
ways. While date and time arithmetic is supported, the focus of the implementation is on efficient
member extraction for output formatting and manipulation. The module also supports objects that
are timezone aware.
"""

import calendar
from datetime import date, timedelta
import random

MONTH_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def count_days(yr, mo, dy):
    """Count days from year 1 using a simple loop and leap-year check."""
    total = (yr - 1) * 365
    leaps = (yr - 1) // 4 - (yr - 1) // 100 + (yr - 1) // 400
    total = total + leaps

    idx = 0
    while idx < mo - 1:
        total = total + MONTH_DAYS[idx]
        idx = idx + 1

    if mo > 2:
        if calendar.isleap(yr):
            total = total + 1

    return total + dy


def random_day(rng):
    """Pick a valid (year, month, day) tuple using rng."""
    yr = rng.randint(1, 9999)
    mo = rng.randint(1, 12)
    _, last_day = calendar.monthrange(yr, mo)
    dy = rng.randint(1, last_day)
    return yr, mo, dy


def test_datetime():
    """Dates and Times"""

    real_now = date.today()
    assert real_now

    fake_now = date(2018, 8, 29)

    assert fake_now.day == 29
    assert fake_now.month == 8
    assert fake_now.year == 2018
    assert fake_now.ctime() == 'Wed Aug 29 00:00:00 2018'
    assert fake_now.strftime(
        '%m-%d-%y. %d %b %Y is a %A on the %d day of %B.'
    ) == '08-29-18. 29 Aug 2018 is a Wednesday on the 29 day of August.'

    # Dates support calendar arithmetic.
    birthday = date(1964, 7, 31)
    age = fake_now - birthday

    assert age.days == 19752


def test_date_checks():
    """Check date subtraction, leap boundaries, and repeated formatting."""
    bday = date(1964, 7, 31)
    d1 = date(2018, 8, 29)
    assert (d1 - bday).days == 19752
    assert count_days(2018, 8, 29) - count_days(1964, 7, 31) == 19752

    d_next = date(2018, 8, 30)
    assert d_next.year == 2018
    assert d_next.month == 8
    assert d_next.day == 30
    assert d_next.ctime() == 'Thu Aug 30 00:00:00 2018'
    assert (d_next - bday).days == 19753
    assert count_days(2018, 8, 30) - count_days(1964, 7, 31) == 19753

    # Small check and leap-day check where fixed-year math fails.
    assert (date(1, 1, 2) - date(1, 1, 1)).days == 1
    assert count_days(1, 1, 2) - count_days(1, 1, 1) == 1
    assert (date(2020, 3, 1) - date(2020, 2, 29)).days == 1
    assert count_days(2020, 3, 1) - count_days(2020, 2, 29) == 1

    rng = random.Random(30034)
    for _ in range(120):
        yr1, mo1, dy1 = random_day(rng)
        yr2, mo2, dy2 = random_day(rng)
        dt1 = date(yr1, mo1, dy1)
        dt1_copy = date(yr1, mo1, dy1)
        dt2 = date(yr2, mo2, dy2)

        ans = count_days(yr2, mo2, dy2) - count_days(yr1, mo1, dy1)
        got = (dt2 - dt1).days
        assert got == ans
        assert (dt1 - dt2).days == -ans
        assert dt1 + timedelta(days=got) == dt2
        assert dt1.ctime() == dt1_copy.ctime()
        assert dt1.strftime('%Y-%m-%d') == dt1_copy.strftime('%Y-%m-%d')
