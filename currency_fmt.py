#!/usr/bin/env python3
"""Currency formatter — locale-aware number formatting."""
import sys

CURRENCIES = {
    "USD": {"symbol": "$", "decimal": ".", "thousands": ",", "prefix": True},
    "EUR": {"symbol": "\u20ac", "decimal": ",", "thousands": ".", "prefix": False},
    "GBP": {"symbol": "\u00a3", "decimal": ".", "thousands": ",", "prefix": True},
    "JPY": {"symbol": "\u00a5", "decimal": ".", "thousands": ",", "prefix": True, "decimals": 0},
    "INR": {"symbol": "\u20b9", "decimal": ".", "thousands": ",", "prefix": True},
}

def format_number(n, decimals=2, dec_sep=".", thou_sep=","):
    neg = n < 0
    n = abs(n)
    int_part = int(n)
    frac = round(n - int_part, decimals)
    int_str = str(int_part)
    if thou_sep:
        groups = []
        while int_str:
            groups.append(int_str[-3:])
            int_str = int_str[:-3]
        int_str = thou_sep.join(reversed(groups))
    if decimals > 0:
        frac_str = f"{frac:.{decimals}f}"[2:]
        result = f"{int_str}{dec_sep}{frac_str}"
    else:
        result = int_str
    return f"-{result}" if neg else result

def format_currency(amount, currency="USD"):
    c = CURRENCIES.get(currency, CURRENCIES["USD"])
    decimals = c.get("decimals", 2)
    num = format_number(amount, decimals, c["decimal"], c["thousands"])
    if c["prefix"]:
        return f"{c['symbol']}{num}"
    return f"{num} {c['symbol']}"

def test():
    assert format_currency(1234.56, "USD") == "$1,234.56"
    assert format_currency(1234.56, "EUR") == "1.234,56 \u20ac"
    assert format_currency(1000000, "JPY") == "\u00a51,000,000"
    assert format_number(1234567.89) == "1,234,567.89"
    assert format_number(-42.5) == "-42.50"
    assert format_number(0) == "0.00"
    assert format_currency(0, "GBP") == "\u00a30.00"
    print("  currency_fmt: ALL TESTS PASSED")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test": test()
    else:
        amt = float(sys.argv[2]) if len(sys.argv) > 2 else 1234.56
        cur = sys.argv[3] if len(sys.argv) > 3 else "USD"
        print(format_currency(amt, cur))
