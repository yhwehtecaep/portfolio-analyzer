# portfolio.py

class Portfolio:

    def __init__(self, assets=None, deposit=100_000.00):
        self.assets = assets if assets is not None else PORTFOLIO.copy()  # Use a copy of the global PORTFOLIO dictionary
        self.deposit = deposit


# Stock market prices
STOCKS = {
    "AAPL": 10,
    "MSFT": 8,
    "NVDA": 6,
    "AMZN": 5,
    "GOOGL": 5,
    "META": 4,
    "TSLA": 7,
}

# Cryptocurrency prices
CRYPTO = {
    "BTC": 0.30,
    "ETH": 1.50,
}

# ETF prices
ETFS = {
    "SPY": 10,
    "QQQ": 6,
}

# Commodities
COMMODITIES = {
    "GOLD": 2,
}

# Forex
FOREX = {
    "USDJPY": 147.50,
    "USDCAD": 1.38,
}

#NIgeria Equity
NGX = {
    "DANGCEM": 100,
    "GTCO": 150,
    "ZENITHBANK": 200,
    "BUACEMENT": 100,
    "MTNN": 150
}

# Combine all portfolio assets into one dictionary
PORTFOLIO = {
    **STOCKS,
    **CRYPTO,
    **ETFS,
    **COMMODITIES,
    **FOREX,
    **NGX
}

