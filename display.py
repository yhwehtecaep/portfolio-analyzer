# display.py

class PortfolioDisplay:
    def __init__(self, analyzer):
        self.analyzer = analyzer

    #display menu options
    def option(self):
        print("PORTFOLIO ANALYZER")
        print(
            "1. Display Portfolio"
            "\n2. Portfolio Balances"
            "\n3. Number of Holdings"
            "\n4. Largest Position"
            "\n5. Smallest Position"
            "\n6. Highest Quantity"
            "\n7. Portfolio Status"
            "\n8. Watchlist"
            "\n9. Search Asset"
            "\n10. Add Asset"
            "\n11. Remove Asset"
            "\n0. Exit"
            )

    def display_portfolio(self):
        print(
        "="*19 + "PORTFOLIO ANALYZER" + "="*19,
        (f"\n{'Assets':<10} {'Qty':<7} {'Price':<10} {'Value':<10} {'Asset Weight'}"),
        "\n--------------------------------------------------------",
        )
        for asset, qty in self.analyzer.assets.items():

            price = self.analyzer.market[asset]
            value = qty * price
            weight = self.analyzer.asset_weight(asset)

            print(
                f"{asset:<10} "
                f"{qty:<7,.2f} "
                f"${price:<10,.2f} "
                f"${value:<10,.2f} "
                f"{weight:.2f}%"
            )
        print()
        print("-"*56)
        print(f"Portfolio Value : ${self.analyzer.portfolio_value():.2f}")
        print("-"*56)
        print()

    #display portfolio balances
    def display_portfolio_balances(self):
        print("="*19 + "PORTFOLIO BALANCES" + "="*19)
        print(f"Portfolio Value : ${self.analyzer.portfolio_value():.2f}")
        print(f"Cash Balance: ${self.analyzer.cash_balance():.2f}")
        print(f"Total equity: ${self.analyzer.total_equity():.2f}")
        print("="*19 + "CHECK AND BALANCES" + "="*19)

    def display_number_of_assets(self):
        print("="*19 + "NUMBER OF ASSETS" + "="*19)
        print(f"You have {len(self.analyzer.get_assets())} assets in your Portfolio.")
        print("="*19 + "CHECK AND BALANCES" + "="*19)

    def display_largest_position(self):
        print("="*19 + "LARGEST ASSET" + "="*19)
        print(F"Largest Asset: {self.analyzer.largest_position()}")
        print("="*19 + "CHECK AND BALANCES" + "="*19)

    def display_smallest_position(self):
        print("="*19 + "SMALLEST ASSET" + "="*19)
        print(F"Smallest Asset: {self.analyzer.smallest_position()}")
        print("="*19 + "CHECK AND BALANCES" + "="*19)

    def display_highest_qty(self):
        print("="*19 + "HIGHEST QTY" + "="*19)
        print(F"Highest Qty: {self.analyzer.highest_qty()}")
        print("="*19 + "CHECK AND BALANCES" + "="*19)

    def display_portfolio_status(self):
            print("="*19 + "PORTFOLIO STATUS" + "="*19)
            self.analyzer.check_portfolio()
            print("="*19 + "PORTFOLIO STATUS" + "="*19)



    #display watchlist
    def watchlist(self, *args):
        print("-" * 25)
        print(f"{'Asset':<10}{'Price':>12}")
        print("-" * 25)

        for asset in args:
            if asset in self.analyzer.market:
                print(f"{asset:<10}${self.analyzer.market[asset]:>11,.2f}")
            else:
                print(f"{asset:<10}Not Found")

        print("-" * 25)
