"""Central configuration for the Market Overview Dashboard.

Everything you might want to fine-tune lives here:
refresh interval, port, and the instrument universe per asset class.

Instrument fields:
    name     display name
    ccy      currency label shown in the table
    type     "price" -> changes shown in %
             "yield" -> changes shown in basis points
    source      "yahoo" (default), "cbrate", "fred", "westmetall"
                or "investing"
    ticker      Yahoo Finance symbol            (source "yahoo")
    bank        central-bank code on investing.com/central-banks/ (source "cbrate")
    series      FRED series id, e.g. "EFFR"     (source "fred")
    field       westmetall table field, e.g. "LME_Ni_cash" (source "westmetall")
    pair_id     investing.com numeric pair id   (source "investing")
    scale       optional multiplier applied to the raw quote (default 1)
    decimals    optional number of decimals for the Last column
    chg_1d      optional "points": show the 1d change as an absolute move
                (e.g. vol points for VIX) instead of a percentage
    note        small-print remark shown under the instrument name

Swap rates come from investing.com's IRS instruments (source "investing"),
which carry full daily history so last / 1d / YTD all come from one place.
Quotes are 15-min-cached in investing.py. investing.com also serves the
(12h-cached) central-bank policy rates.
"""

REFRESH_MINUTES = 1         # background data refresh interval
PORT = 8050                 # dashboard served at http://localhost:8050
PAGE_RELOAD_SECONDS = 60    # how often the browser re-renders the cached data
STALE_AFTER_DAYS = 3        # show "as of <date>" when data is older than this
WALLPAPER_MONITOR = "left"  # wallpaper mode: "left", "right" or "all" monitors
WALLPAPER_OTHERS = "black"  # non-target monitors: "black" or "keep" their wallpaper
# wallpaper mode: {card: card it must sit directly below} - otherwise cards
# are packed into whichever column is currently shortest
WALLPAPER_STACK = {"Equity Single": "Equity Index", "Credit HY": "Credit IG"}

# Scheduled policy decisions (the last day of each meeting), from the official
# calendars at federalreserve.gov, ecb.europa.eu and snb.ch. investing.com is
# slow to roll its "next meeting" over once a meeting has happened (a week
# after the 28 Oct FOMC it still listed Oct 28), so the row shows the first
# date from here or from the scrape that is not yet past. Extend once a year.
CB_MEETINGS = {
    "FED": ["2026-12-09", "2027-01-27", "2027-03-17", "2027-04-28", "2027-06-09",
            "2027-07-28", "2027-09-15", "2027-10-27", "2027-12-08"],
    "ECB": ["2026-12-17", "2027-02-04", "2027-03-18", "2027-04-29", "2027-06-10",
            "2027-07-22", "2027-09-09", "2027-10-28", "2027-12-16"],
    "SNB": ["2026-12-10", "2027-03-18", "2027-06-24", "2027-09-23", "2027-12-16"],
}

ASSET_CLASSES = {
    "Equity Index": [
        {"name": "World (VT)",    "ticker": "VT",        "ccy": "USD", "type": "price",
         "note": "Vanguard Total World ETF"},
        {"name": "S&P 500",       "ticker": "^GSPC",     "ccy": "USD", "type": "price"},
        {"name": "Euro Stoxx 50", "ticker": "^STOXX50E", "ccy": "EUR", "type": "price"},
        {"name": "SMI",           "ticker": "^SSMI",     "ccy": "CHF", "type": "price"},
        {"name": "Nikkei 225",    "ticker": "^N225",     "ccy": "JPY", "type": "price"},
        {"name": "Nasdaq 100",    "ticker": "^NDX",      "ccy": "USD", "type": "price"},
        {"name": "DAX",           "ticker": "^GDAXI",    "ccy": "EUR", "type": "price"},
        {"name": "FTSE 100",      "ticker": "^FTSE",     "ccy": "GBP", "type": "price"},
        {"name": "Hang Seng",     "ticker": "^HSI",      "ccy": "HKD", "type": "price"},
        {"name": "VIX",           "ticker": "^VIX",      "ccy": "USD", "type": "price",
         "note": "CBOE S&P 500 Volatility Index", "chg_1d": "points"},
    ],
    "Equity Single": [
        {"name": "Leonteq",       "ticker": "LEON.SW",   "ccy": "CHF", "type": "price",
         "note": "Leonteq Securities AG (SIX)"},
        {"name": "SpaceX",        "ticker": "SPCX",      "ccy": "USD", "type": "price",
         "note": "Space Exploration Technologies (Nasdaq)"},
        {"name": "NVIDIA",        "ticker": "NVDA",      "ccy": "USD", "type": "price"},
        {"name": "Rheinmetall",   "ticker": "RHM.DE",    "ccy": "EUR", "type": "price"},
        {"name": "Take-Two Interactive", "ticker": "TTWO", "ccy": "USD", "type": "price"},
        {"name": "Anthropic",     "ticker": "ANT",       "ccy": "USD", "type": "price",
         "note": "Anthropic, PBC (Nasdaq)"},
        # LU1190417599; the Paris listing, because Yahoo has no price history for
        # the Stuttgart one (LU1190417599.SG), so no 1d/YTD change either
        {"name": "Lyxor Smart Overnight", "ticker": "CSH2.PA", "ccy": "EUR", "type": "price",
         "note": "Overnight Return UCITS ETF, now Amundi (Paris)"},
    ],
    # Central-bank policy rates (investing.com/central-banks/, 12h cache)
    # plus interest rate swaps from investing.com's IRS instruments.
    "Rates (policy + swaps)": [
        {"name": "Effective Federal Funds Rate", "series": "EFFR", "ccy": "USD",
         "type": "yield", "source": "fred", "bank": "FED",
         "note": "NY Fed via FRED, published T+2"},
        {"name": "USD 1Y",  "pair_id": 1118148, "ccy": "USD", "type": "yield", "source": "investing"},
        {"name": "USD 3Y",  "pair_id": 1122447, "ccy": "USD", "type": "yield", "source": "investing"},
        {"name": "USD 5Y",  "pair_id": 1122449, "ccy": "USD", "type": "yield", "source": "investing"},
        {"name": "USD 10Y", "pair_id": 1122453, "ccy": "USD", "type": "yield", "source": "investing"},
        {"name": "USD 30Y", "pair_id": 1122454, "ccy": "USD", "type": "yield", "source": "investing"},
        {"name": "ECB (main refi)", "bank": "ECB", "ccy": "EUR", "type": "yield", "source": "cbrate"},
        {"name": "EUR 1Y",  "pair_id": 1156452, "ccy": "EUR", "type": "yield", "source": "investing"},
        {"name": "EUR 3Y",  "pair_id": 1156454, "ccy": "EUR", "type": "yield", "source": "investing"},
        {"name": "EUR 5Y",  "pair_id": 1156456, "ccy": "EUR", "type": "yield", "source": "investing"},
        {"name": "EUR 10Y", "pair_id": 1156461, "ccy": "EUR", "type": "yield", "source": "investing"},
        {"name": "EUR 30Y", "pair_id": 1156469, "ccy": "EUR", "type": "yield", "source": "investing"},
        {"name": "SNB policy rate", "bank": "SNB", "ccy": "CHF", "type": "yield", "source": "cbrate"},
        {"name": "CHF 1Y",  "pair_id": 1156470, "ccy": "CHF", "type": "yield", "source": "investing"},
        {"name": "CHF 3Y",  "pair_id": 1156472, "ccy": "CHF", "type": "yield", "source": "investing"},
        {"name": "CHF 5Y",  "pair_id": 1156474, "ccy": "CHF", "type": "yield", "source": "investing"},
        {"name": "CHF 10Y", "pair_id": 1156479, "ccy": "CHF", "type": "yield", "source": "investing"},
        {"name": "CHF 30Y", "pair_id": 1156487, "ccy": "CHF", "type": "yield", "source": "investing"},
    ],
    "Precious Metals": [
        {"name": "Gold",      "ticker": "GC=F", "ccy": "USD", "type": "price"},
        {"name": "Silver",    "ticker": "SI=F", "ccy": "USD", "type": "price"},
        {"name": "Palladium", "ticker": "PA=F", "ccy": "USD", "type": "price"},
        {"name": "Platinum",  "ticker": "PL=F", "ccy": "USD", "type": "price"},
    ],
    "Energy": [
        {"name": "WTI Crude",   "ticker": "CL=F", "ccy": "USD", "type": "price"},
        {"name": "Brent Crude", "ticker": "BZ=F", "ccy": "USD", "type": "price"},
        {"name": "Nat Gas (Henry Hub)", "ticker": "NG=F", "ccy": "USD", "type": "price"},
    ],
    # Official LME cash settlements (USD/t) from westmetall.com - Yahoo has
    # no LME quotes. Settled once per day (T-1), hence EOD values.
    "Industrial Metals (LME, USD/t)": [
        {"name": "Copper",    "field": "LME_Cu_cash", "ccy": "USD", "type": "price", "source": "westmetall"},
        {"name": "Aluminium", "field": "LME_Al_cash", "ccy": "USD", "type": "price", "source": "westmetall"},
        {"name": "Nickel",    "field": "LME_Ni_cash", "ccy": "USD", "type": "price", "source": "westmetall"},
        {"name": "Zinc",      "field": "LME_Zn_cash", "ccy": "USD", "type": "price", "source": "westmetall"},
        {"name": "Lead",      "field": "LME_Pb_cash", "ccy": "USD", "type": "price", "source": "westmetall"},
    ],
    "Crypto": [
        {"name": "Bitcoin",       "ticker": "BTC-USD", "ccy": "USD", "type": "price"},
        {"name": "Ether",         "ticker": "ETH-USD", "ccy": "USD", "type": "price"},
        {"name": "Solana",        "ticker": "SOL-USD", "ccy": "USD", "type": "price"},
        {"name": "XRP",           "ticker": "XRP-USD", "ccy": "USD", "type": "price", "decimals": 4},
        {"name": "LEO",           "ticker": "LEO-USD", "ccy": "USD", "type": "price"},
    ],
    "FX": [
        {"name": "USD/CHF", "ticker": "CHF=X",    "ccy": "CHF", "type": "price", "decimals": 4},
        {"name": "EUR/CHF", "ticker": "EURCHF=X", "ccy": "CHF", "type": "price", "decimals": 4},
        {"name": "EUR/USD", "ticker": "EURUSD=X", "ccy": "USD", "type": "price", "decimals": 4},
    ],
    "Credit IG": [
        {"name": "LQD", "ticker": "LQD", "ccy": "USD", "type": "price",
         "note": "iShares USD IG Corp Bond ETF"},
        {"name": "IEAC", "ticker": "IEAC.L", "ccy": "EUR", "type": "price",
         "note": "iShares EUR IG Corp Bond ETF"},
    ],
    "Credit HY": [
        {"name": "HYG", "ticker": "HYG", "ccy": "USD", "type": "price",
         "note": "iShares USD High Yield Corp Bond ETF"},
        {"name": "IHYG", "ticker": "IHYG.L", "ccy": "EUR", "type": "price",
         "note": "iShares EUR High Yield Corp Bond ETF"},
    ],
}
