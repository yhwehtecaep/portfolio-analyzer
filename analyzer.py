# analyzer.py

import portfolio
import market

class PortfolioAnalyzer:

    def __init__(self, assets = None, deposit=500_000.00):
        self.deposit = deposit
        self.assets = assets if assets is not None else portfolio.PORTFOLIO.copy()  # Use a copy of the global PORTFOLIO dictionary
        self.market = market.MARKET

    #asset qty
    def get_asset_qty(self, asset):
        """Return the quantity of a specific asset in the portfolio."""
        return self.assets.get(asset, 0)

    #all assets
    def get_assets(self):
        """Return all available assets."""
        return list(self.assets.keys())

    #asset value
    def asset_value(self, asset):
        """Calculate the value of a specific asset in the portfolio."""
        return self.market[asset] * self.get_asset_qty(asset)

    #portfolio value
    def portfolio_value(self):
        """Calculate the total value of the portfolio based on current market prices."""
        return sum(self.asset_value(asset) for asset in self.assets)

        #asset weight
    def asset_weight(self, asset):
        """Calculate the weight of a specific asset in the portfolio."""
        total_value = self.portfolio_value()
        return (self.asset_value(asset) / total_value) * 100

    def cash_balance(self,):
        """Calculate the cash balance in the portfolio."""
        return self.deposit - self.portfolio_value()

    def total_equity(self):
        """Calculate the total equity in the portfolio."""
        return self.deposit

    def search_asset(self):
        """Search for an asset in the portfolio."""
        asset = input("Enter the asset you wanna search for: ").upper()
        if asset in self.assets:
            return f"You have {self.assets[asset]} shares of {asset}"
        else:
            return f"{asset} Not Found In Portfolio."

    def add_asset(self):
        """Add asset to your Portfolio."""

        while True:
            asset = input("Enter the asset you want to add to your portfolio: ").upper()

            if asset not in self.market:
                print(f"{asset} is not available in the market.")
                continue

            qty = float(input("Enter the quantity you want to add: "))

            if asset in self.assets:
                self.assets[asset] += qty
            else:
                self.assets[asset] = qty

            return f"{qty} units of {asset} added to your portfolio."

    def remove_asset(self):
        """Remove asset from Portfolio."""
        while True:
            asset = input("Enter the asset you what to remove from your portfolio: ").upper()
            if asset not in self.assets:
                print(f"{asset} is not in your Portfolio")
                continue
            else:
                qty =float(input("How Many do you want to remove: "))
                if qty == self.assets[asset]:
                    del self.assets[asset]
                    return f"{asset} has been removed from your Portfolio."
                else:
                    self.assets[asset] -= qty
                    return f"YOu Now Have {self.assets[asset]:.2f} share(s) of {asset} your Portfolio."
            
    def largest_position(self):
        if not self.assets:
            return None

        largest_asset = max(
            self.assets,
            key=lambda asset: self.assets[asset] * self.market[asset]
        )

        largest_value = self.assets[largest_asset] * self.market[largest_asset]

        return f"{largest_asset}, ${largest_value}"

    #display smallest position
    def smallest_position(self):
        if not self.assets:
            return None
        
        smallest_asset = min(
            self.assets,
            key=lambda asset: self.assets[asset] * self.market[asset]
        )
        smallest_value = self.assets[smallest_asset] * self.market[smallest_asset]

        return f"{smallest_asset}, ${smallest_value}"

    #display highest quantity
    def highest_qty(self):
        if not self.assets:
            return None
        
        largest_holding = max(self.assets, key=self.assets.get)
        largest_qty = self.assets[largest_holding]

        return f"{largest_holding}, ${largest_qty}"

    #display portfolio status
    def check_portfolio(self):
        if not self.assets:
            print("Your portfolio is empty.")
        else:
            print("There are assets in your Portfolio.")
