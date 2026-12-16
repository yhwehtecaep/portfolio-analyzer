# market.py

# Stock market prices
STOCKS = {
    "AAPL": 210.50,
    "NVDA": 182.75,
    "MSFT": 522.50,
    "AMZN": 229.90,
    "GOOGL": 192.20,
    "META": 781.05,
    "TSLA": 315.10,
    "NFLX": 1_170.00,
    "AVGO": 298.50,
    "AMD": 169.80,
    "INTC": 21.35,
    "ORCL": 252.40,
    "CRM": 306.75,
    "ADBE": 340.25,
    "QCOM": 160.50,
}

# Cryptocurrency prices
CRYPTO = {
    "BTC": 118_450.00,
    "ETH": 4_320.00,
    "SOL": 185.50,
    "BNB": 810.25,
    "XRP": 3.05,
    "ADA": 0.91,
    "DOGE": 0.22,
    "AVAX": 24.80,
    "LINK": 22.40,
    "DOT": 4.10,
}

# ETF prices
ETFS = {
    "SPY": 640.50,
    "QQQ": 575.20,
    "IWM": 228.40,
    "DIA": 445.30,
    "VTI": 315.60,
    "VOO": 585.10,
}

# Commodities
COMMODITIES = {
    "GOLD": 3_350.00,
    "SILVER": 37.80,
    "OIL": 65.40,
}

# Forex
FOREX = {
    "EURUSD": 1.17,
    "GBPUSD": 1.35,
    "USDJPY": 147.50,
    "AUDUSD": 0.65,
    "USDCAD": 1.38,
}

# Nigerian equities - NGX

NGX = {
    "DANGCEM": 650.00,
    "MTNN": 550.00,
    "AIRTELAFRI": 2_800.00,
    "BUACEMENT": 120.00,
    "BUAFOODS": 500.00,
    "SEPLAT": 5_800.00,
    "GTCO": 100.00,
    "ZENITHBANK": 75.00,
    "ACCESSCORP": 25.00,
    "UBA": 35.00,
    "FBNH": 35.00,
    "STANBIC": 100.00,
    "FIDELITYBK": 25.00,
    "FCMB": 15.00,
    "WEMABANK": 12.00,
    "STERLINGNG": 8.00,
    "ETI": 30.00,
    "NB": 300.00,
    "INTBREW": 10.00,
    "GUINNESS": 100.00,
    "PRESCO": 800.00,
    "OKOMUOIL": 1_500.00,
    "JBERGER": 150.00,
    "TRANSCORP": 30.00,
    "TRANSEXPR": 50.00,
    "OANDO": 30.00,
    "DANGSUGAR": 100.00,
    "NASCON": 100.00,
    "PZ": 50.00,
}

# Combine all markets into one dictionary
MARKET = {
    **STOCKS,
    **CRYPTO,
    **ETFS,
    **COMMODITIES,
    **FOREX,
    **NGX
}

class Market:
    def __init__(self, assets):
        self.assets = assets
        
    def get_price(asset):
        """Return the current price of an asset."""

        if asset in MARKET:
            return MARKET[asset]

        return None


    def asset_exists(asset):
        """Check whether an asset exists in the market."""

        return asset in MARKET


    def get_assets():
        """Return all available assets."""

        return list(MARKET.keys())
    get_assets()

    def get_assets_by_category(category):
        """Return assets belonging to a specific market category."""

        categories = {
            "stocks": STOCKS,
            "crypto": CRYPTO,
            "etfs": ETFS,
            "commodities": COMMODITIES,
            "forex": FOREX,
            "ngx": NGX,
        }

        return categories.get(category.lower(), {})